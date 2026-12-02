#!/bin/sh
# 1. log in to Hugging Face (once)  2. download the ImageNet-1K training set
# 3. wait until all Imagenette rounds are finished  4. train on ImageNet-1K until stopped.
# Run again to continue after a stop:   caffeinate -i sh run_imagenet1k.sh
set -e
cd "$(dirname "$0")"
if ! uvx --from huggingface_hub hf auth whoami >/dev/null 2>&1; then
    echo "Paste a Hugging Face token with Read access (it is not shown while you type)."
    uvx --from huggingface_hub hf auth login
fi
uv run --with pyarrow python -u prepare_imagenet.py
last=runs/imagenette_round3/mobilenet_v3_large/metrics.json
if [ ! -f "$last" ]; then
    echo "data ready, waiting for the Imagenette rounds to finish (tab training)..."
    while [ ! -f "$last" ]; do sleep 60; done
fi
sleep 60
uv run python -u -W ignore train_imagenet.py
