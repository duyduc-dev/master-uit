#!/bin/sh
# Make assets/model/ for the app. Uses a temporary environment: the converter needs torch < 2.15,
# and a newer jax writes an operation (fma, from GELU) that litert-converter 0.5.0 rejects.
set -e
cd "$(dirname "$0")"
uv run --no-project --python 3.12 \
    --with "litert-torch==0.10.0" --with "torch<2.15" --with torchvision --with "jax==0.9.2" --with "jaxlib==0.9.2" --with ../../RepViT \
    python -u -W ignore "${1:-export_model.py}"
