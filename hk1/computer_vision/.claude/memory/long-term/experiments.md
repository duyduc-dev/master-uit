# Project experiments (RepViT)

Finished results only. Source files are under `demo_project/training/runs/`. Measured on the M3 Pro (MPS), torch 2.15.0.

## ImageNet-1K validation (evaluation of the authors' model, no training), 2026-11-27

RepViT-M0.9, distilled 300-epoch weights, reparameterized, all 50,000 images: top-1 78.73% (authors' README 78.7%), top-5 94.00%. `runs/imagenet1k_eval/`. Data: Hugging Face `ILSVRC/imagenet-1k` validation parquet (image-net.org timed out).

## CIFAR-10 bird, cat, dog (fine-tuned from pretrained weights, 10 epochs, one seed), 2026-11-27

| | RepViT-M0.9 | MobileNetV3-L |
|---|---|---|
| Accuracy / macro F1 (3,000 test) | 96.27% / 96.27% | 94.60% / 94.61% |
| Parameters | 4.72 M | 4.21 M |
| Training time | 18.6 min | 12.0 min |
| Latency | 14.30 ms, fused 5.74 ms | 6.63 ms |

Confusion matrices (rows true bird, cat, dog): RepViT [[980,12,8],[11,958,31],[3,47,950]]; MobileNet [[972,21,7],[14,940,46],[8,66,926]]. Limits: different pretraining recipes (RepViT weights are distilled), one run, latency on the Mac, not a phone.

## Imagenette round 1 (10 classes, from scratch, 100 epochs, batch 64, one seed), 2026-11-27

| Last epoch, 3,925 validation images | RepViT-M0.9 | MobileNetV3-L |
|---|---|---|
| Accuracy / macro F1 | 90.88% / 90.83% | **92.05%** / 91.99% |
| Parameters | 4.72 M | 4.21 M |
| Training time | 139 min | 90 min |
| Latency | 13.28 ms, fused 5.54 ms (same acc) | 6.62 ms |

MobileNetV3-L is more accurate here, unlike the paper's ImageNet result and the CIFAR-10 fine-tune. The cause has not been tested (do not state one as fact). `runs/imagenette/`.

## Imagenette round 2 (another 100 epochs from the round 1 weights, new schedule), 2026-11-27

RepViT-M0.9 93.35% acc / 93.31% F1 (136 min, 13.18 ms, fused 5.66 ms, same acc); MobileNetV3-L 93.32% / 93.25% (89 min, 6.63 ms). A tie (about 1 image of 3,925): do not call either more accurate. `runs/imagenette_round2/`.

## Imagenette round 3 (another 100 epochs from the round 2 weights), 2026-11-27

RepViT-M0.9 94.27% acc / 94.23% F1 (P 94.23, R 94.28; 133 min, 13.22 ms, fused 5.63 ms, same acc); MobileNetV3-L 94.22% / 94.16% (P 94.20, R 94.22; 86 min, 6.66 ms). Again a tie (about 2 images). `runs/imagenette_round3/`. One MobileNet resume after epoch 82 (Ctrl+C).

## ImageNet-1K training from scratch (this Mac), started 2026-11-27 11:25

RepViT-M0.9, batch 64, no distillation, no repeated augmentation, per-step warm-up, about 2 h 50 min per epoch. All 50,000 validation images after each epoch, in `runs/imagenet1k/log.txt`. 5.10 M parameters.

- Epoch 0 (first, done 14:17): top-1 1.43%, top-5 5.20%, train loss 6.90, val loss 6.45.
- Epoch 1 (second, done about 17:01): top-1 4.92%, top-5 14.40%, train loss 6.65, val loss 5.78.
- Epoch 2 (third, done 19:44): top-1 10.78%, top-5 26.22%, train loss 6.43, val loss 5.11.
- Stopped by the user 2026-11-27 21:05, partway into the 4th epoch. Final result to report: 3 full epochs, top-1 10.78%, top-5 26.22% (in slide 36 and the notes of slide 32).

Do not compare early epochs with the authors' log: their warm-up steps once per epoch (epochs 0-1 at lr 1e-6, 0.12%), ours rises every step, and batch size and learning rate differ.

## Facts to keep straight

- The paper's Figure 2 has 8 design steps after the MobileNetV3-L baseline (not 9). Neither the steps nor distillation are implemented here.
- Imagenette, CIFAR-10 and ImageNet-1K evaluation are not a reproduction of the paper's training.
- Imagenette rounds restart the learning rate each 100 epochs: report as rounds, not one 300-epoch run.

## Authors' ImageNet-1K model on the same CIFAR-10 bird/cat/dog test set (no fine-tuning), 2026-12-12

Same 3,000 test images, authors' RepViT-M0.9 (1000 classes, fused), score of each group = sum of ImageNet class probabilities (`GROUPS` in `backend/classifier.py`), answer = highest of the three groups (no 50% rule). Script was in the Claude scratchpad (`zs.py`).

| Input preprocessing | Accuracy | Macro F1 | Confusion (rows bird, cat, dog) |
|---|---|---|---|
| 32x32 -> 224 bilinear (as in training) | 67.70% | 64.58% | [[800,2,198],[24,239,737],[2,6,992]] |
| Authors' 256 / centre crop 224 | 69.50% | 67.53% | [[792,5,203],[13,304,683],[3,8,989]] |

Versus the fine-tuned RepViT 96.27%. Most errors: cats called dogs (683-737 of 1,000). Limits: the grouping is ours (cat = 5 domestic-cat classes), one run, not a paper number.
