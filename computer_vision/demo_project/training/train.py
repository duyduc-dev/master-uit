"""Fine-tune RepViT-M0.9 or MobileNetV3-L on the bird, cat and dog classes of CIFAR-10.

Runs on a NVIDIA GPU (CUDA), an Apple GPU (MPS) or the CPU.

    uv run python train.py --model repvit_m0_9
    uv run python train.py --model mobilenet_v3_large
    uv run python train.py --model repvit_m0_9 --fast   # quick check, not for the report
"""
import argparse
import copy
import csv
import json
import os
import platform
import time
from pathlib import Path
from urllib.request import urlretrieve

HERE = Path(__file__).resolve().parent
PRETRAIN = HERE.parent / "RepViT" / "pretrain"  # the authors' weights
os.environ.setdefault("TORCH_HOME", str(HERE / "weights"))  # keep downloads in this folder

import numpy as np
import torch
import torch.nn.functional as F
import torchvision
from sklearn.metrics import accuracy_score, confusion_matrix, precision_recall_fscore_support
from sklearn.model_selection import train_test_split

from repvit import repvit_m0_9, replace_batchnorm

CLASSES = ["bird", "cat", "dog"]
CIFAR_IDS = [2, 3, 5]
REPVIT_URL = ("https://github.com/THU-MIG/RepViT/releases/download/v1.0/"
              "repvit_m0_9_distill_300e.pth")


def pick_device():
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("mps" if torch.backends.mps.is_available() else "cpu")


def synchronize(device):
    if device.type == "cuda":
        torch.cuda.synchronize()
    elif device.type == "mps":
        torch.mps.synchronize()


def load_split(train):
    data = torchvision.datasets.CIFAR10(HERE / "data", train=train, download=True)
    labels = np.array(data.targets)
    mask = np.isin(labels, CIFAR_IDS)
    images = torch.from_numpy(data.data[mask]).permute(0, 3, 1, 2)  # N, 3, 32, 32 (uint8)
    return images, torch.from_numpy(np.searchsorted(CIFAR_IDS, labels[mask]))


def prepare(images, device, size, augment=False):
    """Move a batch to the device, scale to [0, 1], optionally flip, resize and normalize."""
    x = images.to(device).float() / 255
    if augment:
        flip = torch.rand(len(x), device=device) < 0.5
        x = torch.where(flip[:, None, None, None], x.flip(-1), x)
        # random shift of up to 4 pixels
        x = F.pad(x, (4, 4, 4, 4), mode="reflect")
        top, left = torch.randint(0, 9, (2,)).tolist()
        x = x[:, :, top:top + 32, left:left + 32]
    x = F.interpolate(x, size=(size, size), mode="bilinear", align_corners=False)
    mean = torch.tensor([0.485, 0.456, 0.406], device=device)[None, :, None, None]
    std = torch.tensor([0.229, 0.224, 0.225], device=device)[None, :, None, None]
    return (x - mean) / std


def build_model(name):
    """Return the model with ImageNet pretrained features and a new 3-class output layer."""
    if name == "repvit_m0_9":
        path = PRETRAIN / "repvit_m0_9_distill_300e.pth"
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            partial = path.with_suffix(".part")
            print(f"Downloading {REPVIT_URL}")
            urlretrieve(REPVIT_URL, partial)
            partial.rename(path)
        pretrained = torch.load(path, map_location="cpu", weights_only=True)["model"]
        model = repvit_m0_9(num_classes=len(CLASSES), distillation=False)
        features = {k: v for k, v in pretrained.items() if k.startswith("features.")}
        missing, unexpected = model.load_state_dict(features, strict=False)
        assert not unexpected and all(k.startswith("classifier.") for k in missing), (missing, unexpected)
        return model
    model = torchvision.models.mobilenet_v3_large(weights="IMAGENET1K_V2")
    model.classifier[3] = torch.nn.Linear(model.classifier[3].in_features, len(CLASSES))
    return model


@torch.inference_mode()
def predict(model, images, device, size, batch_size):
    model.eval()
    outputs = [model(prepare(batch, device, size)).cpu() for batch in images.split(batch_size)]
    return torch.cat(outputs)


@torch.inference_mode()
def latency_ms(model, device, size, runs=100):
    """Median time of one forward pass with a single image."""
    model.eval()
    x = torch.randn(1, 3, size, size, device=device)
    times = []
    for i in range(runs + 10):
        synchronize(device)
        start = time.perf_counter()
        model(x)
        synchronize(device)
        if i >= 10:  # the first runs are warm-up
            times.append((time.perf_counter() - start) * 1000)
    return float(np.median(times))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--model", choices=["repvit_m0_9", "mobilenet_v3_large"], default="repvit_m0_9")
    parser.add_argument("--epochs", type=int, default=10)
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--lr", type=float, default=2e-4)
    parser.add_argument("--input-size", type=int, default=224)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--fast", action="store_true", help="tiny subset and 1 epoch")
    args = parser.parse_args()

    torch.manual_seed(args.seed)
    device = pick_device()
    out = HERE / ("runs_fast" if args.fast else "runs") / args.model
    out.mkdir(parents=True, exist_ok=True)
    print(f"device: {device}, output: {out}")

    x_all, y_all = load_split(train=True)
    x_test, y_test = load_split(train=False)
    train_idx, val_idx = train_test_split(
        np.arange(len(y_all)), test_size=0.1, stratify=y_all.numpy(), random_state=args.seed)
    x_train, y_train, x_val, y_val = x_all[train_idx], y_all[train_idx], x_all[val_idx], y_all[val_idx]
    if args.fast:
        args.epochs = 1
        x_train, y_train = x_train[:192], y_train[:192]
        x_val, y_val = x_val[:96], y_val[:96]
        x_test, y_test = x_test[:192], y_test[:192]
    print(f"train {len(y_train)}, validation {len(y_val)}, test {len(y_test)}")

    model = build_model(args.model).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.025)
    steps = len(y_train) // args.batch_size  # the last incomplete batch is skipped
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=steps * args.epochs)
    use_amp = device.type == "cuda"
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

    history, best_accuracy, start = [], -1.0, time.time()
    for epoch in range(1, args.epochs + 1):
        model.train()
        order = torch.randperm(len(y_train))
        total_loss, epoch_start = 0.0, time.time()
        for step in range(steps):
            index = order[step * args.batch_size:(step + 1) * args.batch_size]
            x = prepare(x_train[index], device, args.input_size, augment=True)
            optimizer.zero_grad()
            with torch.autocast("cuda", enabled=use_amp):
                loss = F.cross_entropy(model(x), y_train[index].to(device))
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            scheduler.step()
            total_loss += loss.item()
        val_logits = predict(model, x_val, device, args.input_size, args.batch_size)
        row = {"epoch": epoch, "train_loss": total_loss / steps,
               "val_loss": F.cross_entropy(val_logits, y_val).item(),
               "val_accuracy": (val_logits.argmax(1) == y_val).float().mean().item(),
               "seconds": round(time.time() - epoch_start, 1)}
        history.append(row)
        print("  ".join(f"{k}={v:.4f}" if isinstance(v, float) else f"{k}={v}" for k, v in row.items()), flush=True)
        if row["val_accuracy"] > best_accuracy:
            best_accuracy = row["val_accuracy"]
            torch.save({"model": model.state_dict(), "classes": CLASSES, "arch": args.model}, out / "best.pt")
    train_seconds = time.time() - start

    with open(out / "history.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=history[0])
        writer.writeheader()
        writer.writerows(history)

    # Final evaluation of the best epoch on the test set
    model.load_state_dict(torch.load(out / "best.pt", map_location=device, weights_only=True)["model"])
    y_pred = predict(model, x_test, device, args.input_size, args.batch_size).argmax(1)
    precision, recall, f1, _ = precision_recall_fscore_support(y_test, y_pred, average="macro", zero_division=0)
    metrics = {
        "model": args.model, "fast_run": args.fast, "epochs": args.epochs,
        "input_size": args.input_size, "batch_size": args.batch_size, "lr": args.lr,
        "test_images": len(y_test), "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision, "recall": recall, "f1": f1,
        "confusion_matrix_rows_true_cols_predicted": confusion_matrix(y_test, y_pred, labels=[0, 1, 2]).tolist(),
        "parameters": sum(p.numel() for p in model.parameters()),
        "train_seconds": round(train_seconds, 1),
        "latency_ms": latency_ms(model, device, args.input_size),
        "device": torch.cuda.get_device_name() if device.type == "cuda" else f"{device.type} {platform.machine()}",
        "torch": torch.__version__,
    }
    if args.model == "repvit_m0_9":  # the paper's reparameterization, using the authors' function
        fused = copy.deepcopy(model).eval()
        replace_batchnorm(fused)
        fused.eval()
        fused_pred = predict(fused, x_test, device, args.input_size, args.batch_size).argmax(1)
        metrics["fused_accuracy"] = accuracy_score(y_test, fused_pred)
        metrics["fused_latency_ms"] = latency_ms(fused, device, args.input_size)
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
