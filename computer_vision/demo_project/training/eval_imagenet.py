"""Evaluate the authors' pretrained RepViT-M0.9 on the ImageNet-1K validation set (no training).

Register at https://image-net.org, accept the terms, and put these two files in data/imagenet/:
ILSVRC2012_img_val.tar and ILSVRC2012_devkit_t12.tar.gz (they are unpacked there on the first run).

    uv run --with scipy python eval_imagenet.py                # all 50,000 images, 300-epoch weights
    uv run --with scipy python eval_imagenet.py --weights 450

If image-net.org cannot be reached, the same split is on Hugging Face (accept the terms on
https://huggingface.co/datasets/ILSVRC/imagenet-1k first, then log in with your own token):

    uvx --from huggingface_hub hf auth login
    uvx --from huggingface_hub hf download ILSVRC/imagenet-1k --repo-type dataset \
        --include "data/validation-*" --local-dir data/imagenet_hf
    uv run --with pyarrow python eval_imagenet.py --parquet data/imagenet_hf/data

Smoke test of this script on any folder whose sub-folders are ImageNet synset ids (such as
Imagenette). Its accuracy says nothing about the paper, so it is not saved:

    uv run python eval_imagenet.py --check-folder data/imagenette_dl/imagenette2-320/val --limit 100
"""
import argparse
import json
import platform
from pathlib import Path

import timm
import torch
import torchvision
from torch.utils.data import DataLoader, Subset
from torchvision.transforms import InterpolationMode, v2

from train import HERE, PRETRAIN, pick_device
from repvit import repvit_m0_9, replace_batchnorm


def unpack_parquet(folder):
    """Write the images of Hugging Face validation-*.parquet files to images/<label>/<n>.jpg."""
    files = sorted(Path(folder).glob("validation-*.parquet"))
    if not files:
        raise SystemExit(f"no validation-*.parquet files in {folder}")
    out = Path(folder) / "images"
    done = Path(folder) / "images.done"  # holds the names of the files already unpacked
    names = "\n".join(f.name for f in files)
    if done.exists() and done.read_text() == names:
        return out
    import pyarrow.parquet as parquet  # only needed here: uv run --with pyarrow
    for number, file in enumerate(files):
        print(f"unpacking {file.name}", flush=True)
        rows = 0
        for batch in parquet.ParquetFile(file).iter_batches(batch_size=256, columns=["image", "label"]):
            for image, label in zip(batch.column("image").to_pylist(), batch.column("label").to_pylist()):
                # labels 0-999 follow the sorted synset ids, like the model outputs
                target = out / f"{label:04d}" / f"{number:02d}_{rows:05d}.jpg"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(image["bytes"])
                rows += 1
    done.write_text(names)
    return out


def build_dataset(args):
    # the same evaluation preprocessing as the authors' data/datasets.py
    transform = v2.Compose([
        v2.Resize(256, interpolation=InterpolationMode.BICUBIC, antialias=True), v2.CenterCrop(224),
        v2.ToImage(), v2.ToDtype(torch.float32, scale=True),
        v2.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    ])
    if args.parquet:
        dataset = torchvision.datasets.ImageFolder(unpack_parquet(args.parquet), transform)
        index = [int(name) for name in dataset.classes]
        dataset.target_transform = index.__getitem__
        return dataset
    if not args.check_folder:
        return torchvision.datasets.ImageNet(args.data, split="val", transform=transform)
    dataset = torchvision.datasets.ImageFolder(args.check_folder, transform)
    synsets = (Path(timm.__file__).parent / "data" / "_info" / "imagenet_synsets.txt").read_text().split()
    index = [synsets.index(name) for name in dataset.classes]  # folder number -> ImageNet class
    dataset.target_transform = index.__getitem__
    return dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--data", default=HERE / "data" / "imagenet")
    parser.add_argument("--weights", choices=["300", "450"], default="300", help="training epochs of the checkpoint")
    parser.add_argument("--limit", type=int, help="evaluate a random sample of this many images")
    parser.add_argument("--batch-size", type=int, default=64)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--device", help="cpu, mps or cuda (default: the best available)")
    parser.add_argument("--parquet", help="folder with the Hugging Face validation-*.parquet files")
    parser.add_argument("--check-folder", help="smoke test on a folder of synset sub-folders")
    args = parser.parse_args()

    device = torch.device(args.device) if args.device else pick_device()
    dataset = build_dataset(args)
    if args.limit:
        picked = torch.randperm(len(dataset), generator=torch.Generator().manual_seed(42))[:args.limit]
        dataset = Subset(dataset, picked.tolist())
    loader = DataLoader(dataset, batch_size=args.batch_size, num_workers=args.workers)

    path = PRETRAIN / f"repvit_m0_9_distill_{args.weights}e.pth"
    model = repvit_m0_9(num_classes=1000, distillation=True)
    model.load_state_dict(torch.load(path, map_location="cpu", weights_only=True)["model"])
    model.eval()
    replace_batchnorm(model)  # the authors' reparameterization
    model.eval().to(device)

    top1 = top5 = total = 0
    with torch.inference_mode():
        for step, (x, y) in enumerate(loader, 1):
            best = model(x.to(device)).topk(5, dim=1).indices.cpu()
            hits = best == y[:, None]
            top1 += hits[:, 0].sum().item()
            top5 += hits.any(dim=1).sum().item()
            total += len(y)
            if step % 50 == 0:
                print(f"{total}/{len(dataset)}  top1={top1 / total:.4f}", flush=True)

    metrics = {
        "model": "repvit_m0_9", "weights": path.name, "images": total,
        "full_validation_set": not args.check_folder and total == 50000,
        "top1": top1 / total, "top5": top5 / total,
        "device": f"{device.type} {platform.machine()}", "torch": torch.__version__,
    }
    print(json.dumps(metrics, indent=2))
    if args.check_folder:
        print("Smoke test only: not saved.")
        return
    out = HERE / "runs" / "imagenet1k_eval"
    out.mkdir(parents=True, exist_ok=True)
    (out / f"metrics_{args.weights}e_{total}.json").write_text(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
