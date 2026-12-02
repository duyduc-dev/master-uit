# Image classification and evaluation metrics

Source: `Bai06_CV_Classification`. Slide mistakes: [slide-errors](slide-errors.md).

## Problem

Input: labeled set D = {(xi, yi)} (image or d-dimensional feature vector) and a new image x. Output: ŷ in the label set. Offline training stage, online prediction stage. Features e.g. BoW-SIFT, VGG.

## Binary metrics

- Accuracy `(TP+TN)/(TP+TN+FP+FN)`
- Precision (PPV) `TP/(TP+FP)`
- Recall (TPR, sensitivity) `TP/(TP+FN)`
- Specificity `TN/(TN+FP)`
- F1 `2PR/(P+R)`; weights the lower value more (P=60, R=100 → 75, not 80).
- Example TP=100, FN=5, FP=10, TN=50: accuracy 90.91%, precision 90.91%, recall 95.24%.
- Choose recall for disease screening, precision for recommendations. Raising the threshold usually raises precision and lowers recall.

## ROC and AUC

- ROC: TPR (y) against FPR = FP/(FP+TN) (x) over all thresholds. Starts (0,0) at threshold 1, ends (1,1) at threshold 0. Closer to top-left is better; diagonal is poor.
- AUC in [0,1] = probability that a random positive ranks above a random negative.
- `sklearn.metrics.roc_curve`, `auc`.

## Multi-class

- Confusion matrix in the slides: rows = predicted, columns = actual. scikit-learn uses the transpose.
- Example (Cat, Fish, Hen; rows 4 6 3 / 1 2 0 / 1 2 6): P = 30.8, 66.7, 66.7; R = 66.7, 20.0, 66.7; F1 = 42.1, 30.8, 66.7 (%).
- Macro: plain mean over classes. Weighted: weight by class support: F1 46.4, precision 58.1, recall 48.0 (supports 6, 10, 9).
- Top-1 / top-5 accuracy and error; also run time (hardware dependent).
- Cross-entropy loss `−Σ yi·log(ŷi)`.
- Code: `accuracy_score`, `precision_score(average='micro'|'macro'|'weighted')`, `classification_report`.

## Exercise answers (computed by Claude, not on the slides)

- p47 (TP=5, FP=1, FN=2, TN=2): accuracy 0.700, precision 0.833, recall 0.714, specificity 0.667, F1 0.769.
- p65 (Apple, Orange, Mango; predicted rows 7 8 9 / 1 2 3 / 3 2 1): accuracy 0.278; precision 0.292, 0.333, 0.167; recall 0.636, 0.167, 0.077.
- p66 is a 9-class confusion matrix exercise, not solved.
