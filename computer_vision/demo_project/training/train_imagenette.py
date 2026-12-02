"""Train RepViT-M0.9 or MobileNetV3-L from scratch on Imagenette (10 classes taken from ImageNet).

This is a small subset of the paper's dataset, with no pretrained weights and no distillation.
It is not a reproduction of the paper's ImageNet-1K results.

Data: https://s3.amazonaws.com/fast-ai-imageclas/imagenette2-320.tgz, extracted into data/imagenette_dl/.

    uv run python train_imagenette.py --model repvit_m0_9
    uv run python train_imagenette.py --model mobilenet_v3_large
    uv run python train_imagenette.py --model repvit_m0_9 --fast   # quick check

Run the same command again to continue an interrupted run.
To train further after a finished run, start a new run from its weights (new learning-rate schedule):

    uv run python train_imagenette.py --model repvit_m0_9 --run-name imagenette_round2 \
        --init runs/imagenette/repvit_m0_9/last.pt
"""
import argparse
import copy
import csv
import json
import platform
import random
import time

import torch
import torch.nn.functional as F
import torchvision
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support
from torch.utils.data import DataLoader, Subset
from torchvision.transforms import v2

from train import HERE, latency_ms, pick_device
from repvit import repvit_m0_9, replace_batchnorm

DATA = HERE / "data" / "imagenette_dl" / "imagenette2-320"
NUM_CLASSES = 10
SIZE = 224
MEAN, STD = [0.485, 0.456, 0.406], [0.229, 0.224, 0.225]


def build_loaders(batch_size, workers, fast):
    to_tensor = [v2.ToImage(), v2.ToDtype(torch.float32, scale=True), v2.Normalize(MEAN, STD)]
    train_transform = v2.Compose([
        v2.RandomResizedCrop(SIZE, antialias=True), v2.RandomHorizontalFlip(), v2.RandAugment(),
        *to_tensor, v2.RandomErasing(p=0.25),
    ])
    val_transform = v2.Compose([v2.Resize(256, antialias=True), v2.CenterCrop(SIZE), *to_tensor])
    train = torchvision.datasets.ImageFolder(DATA / "train", train_transform)
    val = torchvision.datasets.ImageFolder(DATA / "val", val_transform)
    classes = train.classes
    if fast:
        train = Subset(train, random.sample(range(len(train)), 128))
        val = Subset(val, random.sample(range(len(val)), 64))
    options = {"batch_size": batch_size, "num_workers": workers, "persistent_workers": workers > 0}
    return (DataLoader(train, shuffle=True, drop_last=True, **options),
            DataLoader(val, **options), classes)


def build_model(name):
    """A model with random weights."""
    if name == "repvit_m0_9":
        return repvit_m0_9(num_classes=NUM_CLASSES, distillation=False)
    return torchvision.models.mobilenet_v3_large(num_classes=NUM_CLASSES)


@torch.inference_mode()
def evaluate(model, loader, device):
    model.eval()
    outputs, labels = [], []
    for x, y in loader:
        outputs.append(model(x.to(device)).cpu())
        labels.append(y)
    return torch.cat(outputs), torch.cat(labels)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", choices=["repvit_m0_9", "mobilenet_v3_large"], default="repvit_m0_9")
    parser.add_argument("--epochs", type=int, default=100)
    parser.add_argument("--warmup-epochs", type=int, default=5)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--lr", type=float, default=1e-3)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--device", help="cpu, mps or cuda (default: the best available)")
    parser.add_argument("--fast", action="store_true", help="tiny subset and 1 epoch")
    parser.add_argument("--run-name", default="imagenette", help="results go to runs/<run name>/<model>/")
    parser.add_argument("--init", help="last.pt of an earlier run to take the starting weights from")
    args = parser.parse_args()
    if args.fast:
        args.epochs = 1

    random.seed(args.seed)
    torch.manual_seed(args.seed)
    device = torch.device(args.device) if args.device else pick_device()
    out = HERE / ("runs_fast" if args.fast else "runs") / args.run_name / args.model
    out.mkdir(parents=True, exist_ok=True)
    train_loader, val_loader, classes = build_loaders(args.batch_size, args.workers, args.fast)
    print(f"device: {device}, output: {out}")
    print(f"train {len(train_loader.dataset)}, validation {len(val_loader.dataset)}, classes {len(classes)}")

    model = build_model(args.model).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.025)
    steps = len(train_loader)
    total, warmup = steps * args.epochs, max(1, steps * min(args.warmup_epochs, args.epochs - 1))
    scheduler = torch.optim.lr_scheduler.SequentialLR(optimizer, [
        torch.optim.lr_scheduler.LinearLR(optimizer, start_factor=0.01, total_iters=warmup),
        torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=max(1, total - warmup), eta_min=1e-5),
    ], milestones=[warmup])
    mix = v2.RandomChoice([v2.MixUp(alpha=0.8, num_classes=NUM_CLASSES),
                           v2.CutMix(alpha=1.0, num_classes=NUM_CLASSES)])

    history, first_epoch, previous_epochs = [], 1, 0
    checkpoint = out / "last.pt"
    if checkpoint.exists() and not args.fast:
        state = torch.load(checkpoint, map_location="cpu", weights_only=True)
        if state["epochs"] != args.epochs:
            raise SystemExit(f"{checkpoint} was trained with --epochs {state['epochs']}")
        model.load_state_dict(state["model"])
        optimizer.load_state_dict(state["optimizer"])
        scheduler.load_state_dict(state["scheduler"])
        history, first_epoch = state["history"], len(state["history"]) + 1
        previous_epochs = state.get("previous_epochs", 0)
        print(f"continuing from epoch {first_epoch}")
    elif args.init:
        state = torch.load(args.init, map_location="cpu", weights_only=True)
        if state["arch"] != args.model:
            raise SystemExit(f"{args.init} holds {state['arch']}, not {args.model}")
        model.load_state_dict(state["model"])
        previous_epochs = state.get("previous_epochs", 0) + len(state["history"])
        print(f"starting from {args.init}, already trained for {previous_epochs} epochs")

    for epoch in range(first_epoch, args.epochs + 1):
        model.train()
        total_loss, start = 0.0, time.time()
        for x, y in train_loader:
            x, y = mix(x, y)
            optimizer.zero_grad()
            loss = F.cross_entropy(model(x.to(device)), y.to(device), label_smoothing=0.1)
            loss.backward()
            optimizer.step()
            scheduler.step()
            total_loss += loss.item()
        logits, labels = evaluate(model, val_loader, device)
        row = {"epoch": epoch, "train_loss": total_loss / steps,
               "val_loss": F.cross_entropy(logits, labels).item(),
               "val_accuracy": (logits.argmax(1) == labels).float().mean().item(),
               "seconds": round(time.time() - start, 1)}
        history.append(row)
        print("  ".join(f"{k}={v:.4f}" if isinstance(v, float) else f"{k}={v}" for k, v in row.items()), flush=True)
        partial = out / "last.part"
        torch.save({"model": model.state_dict(), "optimizer": optimizer.state_dict(),
                    "scheduler": scheduler.state_dict(), "history": history, "epochs": args.epochs,
                    "classes": classes, "arch": args.model, "previous_epochs": previous_epochs}, partial)
        partial.replace(checkpoint)
        with open(out / "history.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=history[0])
            writer.writeheader()
            writer.writerows(history)

    # The last epoch is reported: there is no separate test set to choose an epoch with.
    logits, labels = evaluate(model, val_loader, device)
    predicted = logits.argmax(1)
    precision, recall, f1, _ = precision_recall_fscore_support(labels, predicted, average="macro", zero_division=0)
    metrics = {
        "model": args.model, "dataset": "imagenette2-320", "pretrained": False, "fast_run": args.fast,
        "epochs": args.epochs, "previous_epochs": previous_epochs, "input_size": SIZE, "batch_size": args.batch_size, "lr": args.lr,
        "validation_images": len(labels), "accuracy": accuracy_score(labels, predicted),
        "precision": precision, "recall": recall, "f1": f1,
        "confusion_matrix_rows_true_cols_predicted":
            confusion_matrix(labels, predicted, labels=list(range(NUM_CLASSES))).tolist(),
        "classes": classes,
        "parameters": sum(p.numel() for p in model.parameters()),
        "train_seconds": round(sum(row["seconds"] for row in history), 1),
        "latency_ms": latency_ms(model, device, SIZE),
        "device": f"{device.type} {platform.machine()}", "torch": torch.__version__,
    }
    if args.model == "repvit_m0_9":  # the paper's reparameterization, using the authors' function
        fused = copy.deepcopy(model).eval()
        replace_batchnorm(fused)
        fused.eval()
        fused_logits, _ = evaluate(fused, val_loader, device)
        metrics["fused_accuracy"] = accuracy_score(labels, fused_logits.argmax(1))
        metrics["fused_latency_ms"] = latency_ms(fused, device, SIZE)
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
