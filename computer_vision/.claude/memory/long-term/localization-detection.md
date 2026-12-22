# Object localization, detection and metrics

Sources: `2026.Object Localization_P1`, `2026.Object Detection`, `2025.ObjectDetection_EvalMetrics (2)`.

## Problems

- Localization: one object (the main or largest), output label + box.
- Detection: many objects, output a set of (label, box, usually confidence). Training data: (xi, {(yij, bij)}).

## Box formats (640×480 example)

| Format | Values | Example |
|---|---|---|
| Pascal VOC | xmin, ymin, xmax, ymax (pixels) | 98, 345, 420, 462 |
| Albumentations | VOC normalized | 0.153125, 0.71875, 0.65625, 0.9625 |
| COCO | xmin, ymin, width, height | 98, 345, 322, 117 |
| YOLO | x_center, y_center, w, h normalized | 0.4046875, 0.840625, 0.503125, 0.24375 |

## IoU

Intersection / union. Boxes (50,100,200,300) and (80,120,220,310): areas 30000, 26600, overlap 21600, IoU 0.6171. Also mIoU.

## Sliding window

Fixed window over an image pyramid, classifier (SVM, AdaBoost) at each position, then NMS. Simple, expensive, boxes imprecise for varied shapes. Other traditional method: Selective Search.

## Detectors

- Traditional, hand-crafted: Haar-like (Viola–Jones; faces; edge, line, four-rectangle features), HOG (Dalal–Triggs CVPR 2005: normalize → gradients → cell orientation votes → block normalize → linear SVM), DPM (root plus movable parts with deformation cost).
- Two-stage (propose regions, then classify and regress): R-CNN, SPP-Net, Fast R-CNN, Faster R-CNN, FPN, Mask R-CNN, Cascade R-CNN.
- One-stage (direct): YOLO, SSD, RetinaNet, CornerNet, CenterNet.

## Matching rule (TP/FP)

Per class: sort predictions by confidence (descending). Each takes the ground truth with highest IoU; TP if IoU ≥ threshold (usually 0.5) and that GT is unmatched, else FP. Unmatched GT = FN. Wrong class is also FP.

## AP and mAP

- AP = area under the precision–recall curve of one class over the whole dataset (cumulative, sorted by confidence).
- VOC 11-point: `AP = (1/11) Σ p_interp(r)`, r = 0, 0.1 … 1; `p_interp(r)` = max precision at recall ≥ r.
- mAP = mean AP over classes.
- COCO: AP@[.50:.05:.95] (primary, mean of 10 IoU thresholds), AP50, AP75; small < 32², medium 32²–96², large > 96²; AR with 1/10/100 detections.
- TIDE error types: classification, localization, both, duplicate, background, missed GT.

## NMS

- Take the highest-confidence box into D, delete boxes with IoU > N, repeat. Run per class. Problem: removes true neighbors; threshold is hard to pick.
- Soft-NMS lowers scores instead: `si` if IoU < Nt, else `si·(1 − IoU(M, bi))`.

## Exercise answers (computed by Claude, not on the slides)

- Eval p22: P1 TP (G1), P2 TP (G2), P3 FP, P4 FP (both taken) → precision 0.5, recall 1.0.
- Eval p24 table with 11-point AP: (5×1.0 + 4×0.67 + 2×0.6)/11 ≈ 0.807.
