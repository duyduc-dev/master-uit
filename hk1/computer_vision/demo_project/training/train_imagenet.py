"""Train RepViT-M0.9 from scratch on ImageNet-1K for as long as there is time.

Follows the settings in the authors' main.py: 300-epoch cosine schedule, 5 warm-up epochs, AdamW
(weight decay 0.025), learning rate 1e-3 x batch / 512, adaptive gradient clipping 0.02,
RandAugment, random erasing, Mixup, CutMix and label smoothing.
Differences: no distillation, no repeated augmentation, one Apple GPU with a smaller batch, and
the warm-up rises every step instead of every epoch. Only the first epochs of the 300 can be run.

    uv run python train_imagenet.py               # run again to continue after a stop
    uv run python train_imagenet.py --eval-only   # accuracy of the current checkpoint

Results in runs/imagenet1k/: progress.csv (a 5,000-image validation sample at every checkpoint)
and log.txt (all 50,000 images after each finished epoch, same keys as the authors' logs).
"""
import argparse
import csv
import json
import math
import os
import time

import numpy as np
import torch
import torch.nn.functional as F
import torchvision
from timm.data import Mixup, auto_augment, create_transform
from timm.loss import SoftTargetCrossEntropy
from timm.models import model_parameters
from timm.optim import create_optimizer_v2
from timm.utils import dispatch_clip_grad
from PIL import Image, ImageFile, ImageOps
from torch.utils.data import DataLoader, Dataset, Subset
from torchvision.transforms import InterpolationMode, v2

from train import HERE, pick_device
from repvit import repvit_m0_9

DATA = HERE / "data" / "imagenet_hf"
AUTHORS_LOG = HERE.parent / "RepViT" / "logs" / "repvit_m0_9_distill_300e.txt"
ImageFile.LOAD_TRUNCATED_IMAGES = True  # one damaged file must not end a long run


def posterize(img, bits_to_keep, **_):
    """timm's posterize, also for 0 bits (RandAugment's strongest level), which this Pillow
    rejects. Keeping no bits gives a black image, as with the older Pillow the recipe was made for."""
    if bits_to_keep >= 8:
        return img
    if bits_to_keep <= 0:
        return Image.new(img.mode, img.size)
    return ImageOps.posterize(img, bits_to_keep)


# at module level, so the loader processes see the same function
for name in ("Posterize", "PosterizeIncreasing", "PosterizeOriginal"):
    auto_augment.NAME_TO_OP[name] = posterize


class Images(Dataset):
    """Like ImageFolder, with the file list in two arrays: 1.28 million Python objects would be
    copied into every loader process and fill the memory."""

    def __init__(self, root, transform):
        folder = torchvision.datasets.ImageFolder(root)
        start = len(os.path.join(str(root), ""))
        self.root, self.transform = str(root), transform
        self.paths = np.array([path[start:].encode() for path, _ in folder.samples])
        self.labels = np.array(folder.targets, dtype=np.int16)

    def __getitem__(self, i):
        with Image.open(os.path.join(self.root, self.paths[i].decode())) as image:
            return self.transform(image.convert("RGB")), int(self.labels[i])

    def __len__(self):
        return len(self.labels)


class EpochSampler:
    """A fixed shuffled order for each epoch, so a run can continue in the middle of one."""

    def __init__(self, size, seed):
        self.size, self.seed, self.epoch, self.skip = size, seed, 0, 0

    def __iter__(self):
        order = torch.randperm(self.size, generator=torch.Generator().manual_seed(self.seed + self.epoch))
        return iter(order[self.skip:].tolist())

    def __len__(self):
        return self.size - self.skip


def learning_rate(step, steps_per_epoch, peak, epochs, warmup_epochs):
    warmup = warmup_epochs * steps_per_epoch
    if step < warmup:
        return 1e-6 + (peak - 1e-6) * step / warmup
    progress = step / (epochs * steps_per_epoch)
    return 1e-5 + 0.5 * (peak - 1e-5) * (1 + math.cos(math.pi * progress))


@torch.inference_mode()
def evaluate(model, loader, device):
    model.eval()
    loss = top1 = top5 = total = 0
    for x, y in loader:
        logits = model(x.to(device)).cpu()
        loss += F.cross_entropy(logits, y, reduction="sum").item()
        hits = logits.topk(5, dim=1).indices == y[:, None]
        top1 += hits[:, 0].sum().item()
        top5 += hits.any(dim=1).sum().item()
        total += len(y)
    model.train()
    return {"test_loss": loss / total, "test_acc1": 100 * top1 / total, "test_acc5": 100 * top5 / total}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--train-dir", default=DATA / "train")
    parser.add_argument("--val-dir", default=DATA / "data" / "images")
    parser.add_argument("--out", default=HERE / "runs" / "imagenet1k")
    parser.add_argument("--epochs", type=int, default=300, help="length of the schedule")
    parser.add_argument("--warmup-epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--save-every", type=int, default=1000, help="steps between checkpoints")
    parser.add_argument("--sample", type=int, default=5000, help="validation images checked at each checkpoint")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--device", help="cpu, mps or cuda (default: the best available)")
    parser.add_argument("--max-steps", type=int, help="stop after this many steps (for tests)")
    parser.add_argument("--eval-only", action="store_true")
    args = parser.parse_args()

    torch.manual_seed(args.seed)
    device = torch.device(args.device) if args.device else pick_device()
    out = HERE / args.out
    out.mkdir(parents=True, exist_ok=True)
    checkpoint = out / "last.pt"
    # validation processes exit after each use, to leave the memory to training
    options = {"batch_size": args.batch_size, "num_workers": min(args.workers, 4)}

    val_transform = v2.Compose([
        v2.Resize(256, interpolation=InterpolationMode.BICUBIC, antialias=True), v2.CenterCrop(224),
        v2.ToImage(), v2.ToDtype(torch.float32, scale=True),
        v2.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
    val = Images(args.val_dir, val_transform)
    val_loader = DataLoader(val, **options)
    picked = torch.randperm(len(val), generator=torch.Generator().manual_seed(args.seed))[:args.sample]
    sample_loader = DataLoader(Subset(val, picked.tolist()), **options)

    model = repvit_m0_9(num_classes=1000, distillation=False).to(device)
    state = torch.load(checkpoint, map_location="cpu", weights_only=True) if checkpoint.exists() else None
    if args.eval_only:
        if state is None:
            raise SystemExit(f"no checkpoint at {checkpoint}")
        model.load_state_dict(state["model"])
        result = {**evaluate(model, val_loader, device), "epoch": state["epoch"], "step": state["step"],
                  "validation_images": len(val)}
        (out / "eval.json").write_text(json.dumps(result, indent=2))
        print(json.dumps(result, indent=2))
        return

    print("listing the training images...", flush=True)
    transform = create_transform(224, is_training=True, color_jitter=0.4, auto_augment="rand-m9-mstd0.5-inc1",
                                 interpolation="bicubic", re_prob=0.25, re_mode="pixel", re_count=1)
    train = Images(args.train_dir, transform)
    sampler = EpochSampler(len(train), args.seed)
    train_loader = DataLoader(train, batch_size=args.batch_size, sampler=sampler, drop_last=True,
                              num_workers=args.workers, persistent_workers=args.workers > 0)
    steps = len(train) // args.batch_size
    peak = 1e-3 * args.batch_size / 512

    optimizer = create_optimizer_v2(model, opt="adamw", lr=peak, weight_decay=0.025)
    mixup = Mixup(mixup_alpha=0.8, cutmix_alpha=1.0, prob=1.0, switch_prob=0.5, mode="batch",
                  label_smoothing=0.1, num_classes=1000)
    criterion = SoftTargetCrossEntropy()
    epoch, step, loss_sum = 0, 0, 0.0
    if state is not None:
        if state["steps_per_epoch"] != steps or state["batch_size"] != args.batch_size:
            raise SystemExit("the checkpoint was made with another batch size or training set")
        model.load_state_dict(state["model"])
        optimizer.load_state_dict(state["optimizer"])
        epoch, step, loss_sum = state["epoch"], state["step"], state["loss_sum"]
        print(f"continuing at epoch {epoch}, step {step}")
    print(f"device: {device}, train {len(train)}, validation {len(val)}, {steps} steps per epoch", flush=True)

    def save():
        partial = out / "last.part"
        torch.save({"model": model.state_dict(), "optimizer": optimizer.state_dict(), "epoch": epoch,
                    "step": step, "loss_sum": loss_sum, "steps_per_epoch": steps,
                    "batch_size": args.batch_size}, partial)
        partial.replace(checkpoint)

    def record_progress(lr):
        row = {"epoch": epoch, "step": step, "images_seen": (epoch * steps + step) * args.batch_size,
               "lr": lr, "train_loss": loss_sum / max(1, step),
               **evaluate(model, sample_loader, device), "sample_images": len(picked),
               "time": time.strftime("%Y-%m-%d %H:%M")}
        new = not (out / "progress.csv").exists()
        with open(out / "progress.csv", "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=row)
            if new:
                writer.writeheader()
            writer.writerow(row)
        print(f"checkpoint: sample top1={row['test_acc1']:.2f}%  top5={row['test_acc5']:.2f}%", flush=True)

    done_steps = 0
    while epoch < args.epochs:
        sampler.epoch, sampler.skip = epoch, step * args.batch_size
        model.train()
        start, started_at = time.time(), step
        for x, y in train_loader:
            lr = learning_rate(epoch * steps + step, steps, peak, args.epochs, args.warmup_epochs)
            for group in optimizer.param_groups:
                group["lr"] = lr
            x, target = mixup(x.to(device), y.to(device))
            optimizer.zero_grad()
            loss = criterion(model(x), target)
            loss.backward()
            dispatch_clip_grad(model_parameters(model, exclude_head=True), value=0.02, mode="agc")
            optimizer.step()
            loss_sum += loss.item()
            step += 1
            done_steps += 1
            if step % 50 == 0 or done_steps == 1:
                speed = (step - started_at) * args.batch_size / (time.time() - start)
                left = (steps - step) * args.batch_size / speed / 60
                print(f"epoch {epoch}  step {step}/{steps}  loss {loss_sum / step:.4f}  lr {lr:.2e}  "
                      f"{speed:.0f} images/s  {left:.0f} min left in epoch", flush=True)
            stop = args.max_steps is not None and done_steps >= args.max_steps
            if step % args.save_every == 0 or stop:
                save()
                record_progress(lr)
            if stop:
                return

        row = {"train_lr": lr, "train_loss": loss_sum / steps, **evaluate(model, val_loader, device),
               "epoch": epoch, "n_parameters": sum(p.numel() for p in model.parameters())}
        with open(out / "log.txt", "a") as f:
            f.write(json.dumps(row) + "\n")
        message = f"EPOCH {epoch} done: top1={row['test_acc1']:.2f}% on {len(val)} images"
        if AUTHORS_LOG.exists():
            authors = [json.loads(line) for line in AUTHORS_LOG.read_text().splitlines()]
            message += f"  (authors at epoch {epoch}, with distillation: {authors[epoch]['test_acc1']:.2f}%)"
        print(message, flush=True)
        epoch, step, loss_sum = epoch + 1, 0, 0.0
        save()


if __name__ == "__main__":
    main()
