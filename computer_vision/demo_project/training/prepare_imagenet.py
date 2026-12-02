"""Download the ImageNet-1K training set from Hugging Face and unpack it to data/imagenet_hf/train/.

Accept the terms on https://huggingface.co/datasets/ILSVRC/imagenet-1k and log in first
(`uvx --from huggingface_hub hf auth login`). One parquet file (about 0.5 GB) is downloaded,
unpacked to train/<label>/*.jpg and deleted before the next one, so about 150 GB are needed.
Finished files are remembered: run the same command again to continue.

    uv run --with pyarrow python prepare_imagenet.py
"""
import os
import shutil
import time

os.environ.setdefault("HF_XET_CHUNK_CACHE_SIZE_BYTES", "0")  # no second copy of the data

import pyarrow.parquet as parquet
from huggingface_hub import hf_hub_download
from huggingface_hub.errors import GatedRepoError, LocalTokenNotFoundError

from train import HERE

ROOT = HERE / "data" / "imagenet_hf"
FILES = 294
MIN_FREE_GB = 20


def unpack(file, number, out):
    rows = 0
    for batch in parquet.ParquetFile(file).iter_batches(batch_size=256, columns=["image", "label"]):
        for image, label in zip(batch.column("image").to_pylist(), batch.column("label").to_pylist()):
            # labels 0-999 follow the sorted synset ids, like the model outputs
            folder = out / f"{label:04d}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / f"{number:03d}_{rows:05d}.jpg").write_bytes(image["bytes"])
            rows += 1
    return rows


def main():
    done = ROOT / "train_done"
    done.mkdir(parents=True, exist_ok=True)
    for number in range(FILES):
        marker = done / f"{number:03d}"
        if marker.exists():
            continue
        free = shutil.disk_usage(ROOT).free / 1e9
        if free < MIN_FREE_GB:
            raise SystemExit(f"only {free:.0f} GB free, stopping")
        name = f"data/train-{number:05d}-of-{FILES:05d}.parquet"
        for attempt in range(1, 11):
            try:
                file = hf_hub_download("ILSVRC/imagenet-1k", name, repo_type="dataset",
                                       local_dir=ROOT / "download")
                break
            except (GatedRepoError, LocalTokenNotFoundError):
                raise
            except Exception as error:  # network problems: wait and try again
                if attempt == 10:
                    raise
                print(f"{name}: {type(error).__name__}, retry {attempt}", flush=True)
                time.sleep(30 * attempt)
        rows = unpack(file, number, ROOT / "train")
        os.remove(file)  # downloaded above; it can be downloaded again
        marker.write_text(str(rows))
        total = sum(int(p.read_text()) for p in done.iterdir())
        print(f"{number + 1}/{FILES} files, {total} images, {free:.0f} GB free", flush=True)
    print("training set ready:", sum(int(p.read_text()) for p in done.iterdir()), "images")


if __name__ == "__main__":
    main()
