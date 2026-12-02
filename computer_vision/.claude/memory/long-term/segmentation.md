# Image segmentation (Phân đoạn ảnh)

Source: `2025.Phandoananh`.

Split an image into meaningful regions or objects by color, brightness, texture, depth.

## Types

Binary (foreground 1 / background 0), multi-level, region-based, semantic (class per pixel), instance (each object), panoptic (semantic + instance).

Applications: self-driving and robots, medical (tumors, organs), satellite terrain, background removal.

## Methods

- Traditional: thresholding, region, edge, clustering. Deep: CNN, Transformer.
- Thresholding: pick the value from the histogram. Variants: global, manual, adaptive, optimal, local adaptive. Global fails under uneven lighting; adaptive splits the image into blocks (slide code asks for each block's threshold by hand).
- Clustering: k-means, mean shift.
- K-means: pick k random centers → assign by L2 distance → recompute centers as means → repeat until no change or max iterations. Code: `KMeans(n_clusters=k, random_state=42, n_init=10)` on `image.reshape((-1,3))`.

## Evaluation

Qualitative: visual check, compare with manual result. Quantitative: IoU, Dice, accuracy (names only, no formulas on the slides).
