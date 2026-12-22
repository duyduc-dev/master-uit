# Training (Mac or GPU server)

Fine-tunes **RepViT-M0.9** (authors' code and pretrained weights, `../RepViT`) and **MobileNetV3-L** on the bird, cat and dog classes of CIFAR-10.

## On this Mac

```sh
cd demo_project/training
uv sync
uv run python train.py --model repvit_m0_9 --fast     # quick check
uv run python train.py --model repvit_m0_9
uv run python train.py --model mobilenet_v3_large
```

## Imagenette (subset of the paper's dataset)

`train_imagenette.py` trains both models **from scratch** on 10 ImageNet classes (9,469 training, 3,925 validation images; no pretrained weights, no distillation, 100 epochs). Run the same command again to continue an interrupted run. Results go to `runs/imagenette/<model>/`; the reported accuracy is that of the last epoch. Do not present it as an ImageNet-1K result.

```sh
mkdir -p data/imagenette_dl
curl -L -o data/imagenette_dl/imagenette2-320.tgz https://s3.amazonaws.com/fast-ai-imageclas/imagenette2-320.tgz
tar -xzf data/imagenette_dl/imagenette2-320.tgz -C data/imagenette_dl
uv run python train_imagenette.py --model repvit_m0_9
uv run python train_imagenette.py --model mobilenet_v3_large
```

To keep training after round 1, `caffeinate -i sh continue_imagenette.sh` runs rounds 2 and 3 (100 epochs each, each starting from the weights of the round before with a new learning-rate schedule). Results are kept per round: `runs/imagenette/`, `runs/imagenette_round2/`, `runs/imagenette_round3/`. Compare the two models within the same round, and report it as "100 epochs per round with restarts", not as one 300-epoch run.

## ImageNet-1K (evaluation only)

`eval_imagenet.py` measures the authors' pretrained RepViT-M0.9 on the 50,000 validation images; it does not train. It needs `ILSVRC2012_img_val.tar` and `ILSVRC2012_devkit_t12.tar.gz` from https://image-net.org in `data/imagenet/`. Only the `--check-folder` smoke test has been run (the real data is not on this Mac).

```sh
uv run --with scipy python eval_imagenet.py
```

If image-net.org cannot be reached, accept the terms on https://huggingface.co/datasets/ILSVRC/imagenet-1k, then (about 6.7 GB):

```sh
uvx --from huggingface_hub hf auth login
uvx --from huggingface_hub hf download ILSVRC/imagenet-1k --repo-type dataset --include "data/validation-*" --local-dir data/imagenet_hf
uv run --with pyarrow python eval_imagenet.py --parquet data/imagenet_hf/data
```

## ImageNet-1K (training, as far as time allows)

`caffeinate -i sh run_imagenet1k.sh` logs in to Hugging Face, downloads and unpacks the training set (about 150 GB, `prepare_imagenet.py`), waits for the three Imagenette rounds, then trains RepViT-M0.9 from scratch with `train_imagenet.py` (300-epoch schedule, no distillation). It continues after a stop. A checkpoint and a 5,000-image validation check are made every 1,000 steps (`runs/imagenet1k/progress.csv`); `log.txt` there has the full validation result of each finished epoch, comparable by epoch number with `../RepViT/logs/repvit_m0_9_distill_300e.txt` (which used distillation). Only the first few epochs fit before the deadline; report them as such. One fix for newer libraries: at RandAugment's strongest level timm asks for a 0-bit posterize, which the installed Pillow rejects, so `train_imagenet.py` returns a black image there (what the same bit mask gives without that check).

## On a GPU server (SSH)

The server needs `uv` and an NVIDIA GPU. Copy `training/` and the RepViT code (the weights it needs are downloaded there); replace `user@server`.

```sh
# on the Mac, from the demo_project folder
rsync -avR --exclude .venv --exclude runs --exclude runs_fast --exclude __pycache__ \
  --exclude .git --exclude pretrain --exclude weights RepViT training user@server:cv/

# on the server
ssh user@server
cd cv/training
tmux new -s train            # keeps running after you close the laptop
uv sync
uv run python train.py --model repvit_m0_9
uv run python train.py --model mobilenet_v3_large
# detach: Ctrl+b then d        come back: tmux attach -t train

# back on the Mac, from the demo_project folder
rsync -av user@server:cv/training/runs training/
```

Stop or delete a rented server after downloading the results.

On Kaggle there is no SSH: upload `RepViT/` and `training/` side by side, copy them to `/kaggle/working`, then run the same Python commands in notebook cells (`pip install ./RepViT` first). This has not been tried.

## Results

`runs/<model>/` contains `best.pt`, `history.csv` and `metrics.json` (accuracy, precision, recall, F1, confusion matrix, parameters, training time, latency; for RepViT also accuracy and latency after reparameterization).

Use the trained model in the demo:

```sh
mkdir -p ../backend/models
cp runs/repvit_m0_9/best.pt ../backend/models/repvit_m0_9_3class.pt
```

## For the report

CIFAR-10 images are 32×32 and are enlarged to 224×224, and there are only 3 classes. Do not compare these numbers with the paper's ImageNet results. Latency measured here is not iPhone latency. Distillation and the paper's 8 design steps (Figure 2, after the MobileNetV3-L baseline) are not implemented.
