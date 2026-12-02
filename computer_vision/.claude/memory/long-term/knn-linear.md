# KNN and linear classifiers

Source: `Classification_KNN_ Linear Classifier` (KNN p1–36, linear p37–101).

## KNN

- Lazy learning: stores all training data, training cost 0.
- Steps: distance from x to every training point; take the K nearest; vote.
- Distances: Euclidean, Manhattan, Minkowski.
- `weights='uniform'` (majority) or `'distance'` (inverse distance; distance 0 takes that label). The two can give different answers.
- Small K: sensitive to noise. Large K: loses local detail. Rule of thumb on slide: number of classes + 1.
- Choosing K: never on training data (K=1 is always perfect) or on test data; use train/validation/test or cross-validation.
- Faster search: K-D tree, Ball tree.
- Weaknesses: slow on large data, noise sensitive, depends on distance and features.

## Image example

- Dataset HoaVietNam: Cuc, Dao, Lan, Mai, Tho (slide text says 4 species but lists 5), split train/test, one folder per class.
- Feature: RGB color histogram, 256 bins × 3 = 768, normalized (`cv2.calcHist`, `cv2.normalize`).
- Model: `KNeighborsClassifier(n_neighbors=3)`, evaluated with `accuracy_score`.

## Linear classifier (images, IBM Skills Network material)

- Flatten the image to vector x. Score `z = w·x + b`; w, b are learned. `z = 0` is the decision line (plane in higher dimensions).
- Example `z = x1 − x2 + 1`, x = [0, −1] → z = 2.
- Step function: ŷ = 1 if z > 0, else 0 (labels: cat 0, dog 1). A cat falling on the dog side is misclassified.
- Logistic regression: `σ(z) = 1/(1+e^(−z))` gives p(dog); 1−p is p(cat). ŷ = 1 if σ(z) > 0.5. Example 0.92 dog / 0.08 cat.
- `sklearn.linear_model.LogisticRegression`: `fit`, `predict`, `predict_proba`, `score`.
