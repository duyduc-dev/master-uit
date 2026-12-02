# Self-supervised and contrastive learning

Source: `2026.SelfSupervisedLearning`.

## SSL

Supervised learning needs costly labels (ImageNet 1.2M images), is task specific and weak on new domains. SSL builds a pretext task from unlabeled data to learn representations, then uses them for a downstream task.

- Image pretext tasks: colorization, jigsaw, inpainting, rotation prediction (0/90/180/270).
- Video: next frame, frame order, audio–visual matching.

## Contrastive learning

Pull positive pairs (two augmentations of one image) together, push negatives apart.

InfoNCE: `L = −log [ exp(sim(zi,zj)/τ) / Σk exp(sim(zi,zk)/τ) ]`, τ = temperature. Quality depends on augmentation diversity, batch size / number of negatives, architecture.

## Methods

| Method | Key idea |
|---|---|
| SimCLR (2020) | strong augmentation (crop, color jitter, blur), encoder f + projection head g, contrastive loss |
| MoCo (2019–20) | queue of negatives + momentum encoder, no huge batch |
| BYOL | no negatives; online network predicts target network |
| DINO (2021) | ViT; attention maps highlight objects |
| DINOv2 | larger ViT, far more data |
| MAE | mask 75% of patches; encoder sees the rest; decoder reconstructs |
| VideoMAE | mask 90% spatio-temporal patches; Kinetics-400 |
| CLIP (2021) | image–caption contrastive, shared embedding space, zero-shot classification |

## Applications and comparison

Medical (slide: 70% less labeling), surveillance anomaly detection, product search, robotics, multimodal. Small labeled data: supervised is stronger. Large unlabeled data: SSL wins. SSL needs big data and complex training. Demos: UvA DL SimCLR notebook, CLIP zero-shot.
