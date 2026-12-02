# Mistakes and gaps in the slides

Found by Claude on 2026-11-26. Not confirmed by the lecturer. Only some slides were viewed as images, so this list may be incomplete.

## Errors

| Deck, page | Slide says | Correct |
|---|---|---|
| Bai06_CV_Classification p21–22 | Raising the threshold: TP 9, FP 3; lowering: TP 7, FP 1 | The two result sets are swapped. Raising the threshold cannot increase TP |
| Bai06_CV_Classification p27 | TPR = TP/(TP+FP) | TP/(TP+FN) |
| Bai06_CV_Classification p46 | Recall 70%, specificity 60% | From the p43 matrix: recall 75%, specificity 66.7% |
| Bai10_ImageRetrieval p42 | AP = 0.7575 | (1 + 2/3 + 3/5)/3 = 0.7556 |
| Object Localization p23 (figure) | YOLO y_center 0.8614583 | 0.840625, as computed on p22 |
| SelfSupervised p23 | MoCo improves SimCLR | MoCo (Nov 2019) came before SimCLR (Feb 2020) |
| Phandoananh p27 (code) | Pixels below the threshold become 255 | p21 says pixels above become 1; the code is inverted |
| KNN p30 and p33 (code) | Defines `extract_color_histogram_rgb(image_path)` | p33 calls `compute_histogram_feature(img, bins=256)`, which is not defined; the function must also accept an array |

## Simplifications

- SelfSupervised p48 says CLIP, SAM and DINOv2 all rest on SSL. SAM is trained with supervised masks (its encoder is MAE-pretrained), and CLIP learns from image–text pairs.
- Bai02_Xulyanh_01 p61 calls L = 256 the largest gray level; 256 is the number of levels, the largest value is 255.

## Gaps

- Bai02_Xulyanh_01 p52 lists gamma correction, operations between two images and histogram, but the deck ends after invert.
- KNN p22 says 4 flower species and lists 5.
