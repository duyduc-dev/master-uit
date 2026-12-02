# ExcelFormer: Paper Explanation Notes

**Paper:** *ExcelFormer: Can a DNN be a Sure Bet for Tabular Prediction?* (J. Chen, J. Yan et al.; arXiv:2301.02819v4, formatted for KDD '24)
**Date written:** 2026-11-30

> Convention: numbers in examples are **made up for illustration** unless a table or figure from the paper is named. Values read from figures are **estimates**.

## Contents

0. [Abstract](#0-abstract)
1. [Background concepts](#1-background-concepts)
2. [Problem statement](#2-problem-statement)
3. [Section 1: Introduction](#3-section-1-introduction)
4. [P1: Lack of rotational variance](#4-p1-lack-of-rotational-variance)
5. [P2: Large data demand and Figure 1](#5-p2-large-data-demand-and-figure-1)
6. [P3: Over-smooth solution](#6-p3-over-smooth-solution)
7. [Section 2: Related work](#7-section-2-related-work)
8. [Section 3: ExcelFormer](#8-section-3-excelformer)
9. [Section 4: Data augmentation](#9-section-4-data-augmentation)
10. [Section 5: Training and loss functions](#10-section-5-training-and-loss-functions)
11. [Section 6: Experiments](#11-section-6-experiments)
12. [Section 7: Conclusions](#12-section-7-conclusions)
13. [Appendices](#13-appendices)
14. [Points to be careful about and Q&A](#14-points-to-be-careful-about-and-qa)
15. [Errors in the Vietnamese translation](#15-errors-in-the-vietnamese-translation)
16. [Detailed explanations](#16-detailed-explanations)

---

## 0. Abstract

**In one sentence:** the authors want a deep model that is a **"sure bet"** for tabular data: good on many kinds of tables without heavy tuning.

- **Context:** users build tables in their own way; columns are chosen subjectively and may be redundant or noisy.
- **Difficulties:** (i) choosing a model is hard; (ii) heavy hyperparameter search is needed.
- **Solutions:**

| Drawback | Plain meaning | Solution |
|---|---|---|
| P1: lack of rotational variance | Does not exploit that each column has its own meaning | Semi-permeable attention (SPA) with interaction-attenuated initialization (IAI) |
| P2: large data demand | With few samples it usually trails tree models | Hid-Mix, Feat-Mix |
| P3: over-smooth solution | Struggles to learn jagged boundaries | GLU |

Code: https://github.com/whatashot/excelformer

---

## 1. Background concepts

### Tabular data
Rows are samples, columns are features. A column can be **numerical** or **categorical**.

### Hyperparameters
Settings chosen before training, such as learning rate or number of layers.

### DNN (deep neural network)
Many layers of computation in sequence, with learned weights. One neuron: **multiply by weights, sum, apply a function**.

`z = 1×Math + 0×ID − 5`, `p = sigmoid(z)`

| Student | Math | z | p | Prediction (p ≥ 0.5 is pass) |
|---|---|---|---|---|
| An | 3 | −2 | 0.12 | Fail |
| Binh | 6 | 1 | 0.73 | Pass |

Rules such as "exactly one of the two" need more layers. With `h1 = ReLU(X − Y)`, `h2 = ReLU(Y − X)`, output `h1 + h2`:

| X | Y | Output |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Learning: predict, compare with the answer, adjust weights, repeat. MLP, FT-Transformer, SAINT and ExcelFormer are all DNNs.

### GBDT (gradient boosted decision trees)
Many decision trees built **one after another**, each correcting the errors of the earlier ones. XGBoost and CatBoost are GBDTs.

Predicting a final score, starting from the mean 6.5. Tree 1: `Math < 5?` yes: −2, no: +2. Tree 2: `Math < 3.5?` yes: −0.5, no: +0.17.

| Student | Math | True | Step 0 | After tree 1 | After tree 2 |
|---|---|---|---|---|---|
| An | 3 | 4 | 6.5 | 4.5 | 4.0 |
| Chi | 4 | 5 | 6.5 | 4.5 | 4.67 |
| Binh | 6 | 8 | 6.5 | 8.5 | 8.67 |
| Dung | 7 | 9 | 6.5 | 8.5 | 8.67 |
| Total error | | | 8 | 2 | 1.33 |

(In practice each tree corrects only a small part.)

| | XGBoost | CatBoost |
|---|---|---|
| Strength | Popular, fast, many options | Handles categorical columns well |
| Typical tree shape | Each branch may ask a different question | Symmetric trees: same question across a level |

| | GBDT | DNN |
|---|---|---|
| How it learns | Adds trees | Adjusts weights |
| Looks at columns | One at a time | Mixes them |
| Little data | Usually better | Usually worse |

---

## 2. Problem statement

Supervised prediction on tabular data.

| | Content | Example |
|---|---|---|
| Given | Labelled training table | Student records with results |
| Input | One row of f columns (numerical or categorical) | Math = 3, Literature = 5, School = A |
| Output | Predicted label | Pass / Fail |

| Task type | Output | Metric (higher is better) |
|---|---|---|
| Binary classification | 2 classes | AUC |
| Multi-class classification | Several classes | Accuracy |
| Regression | Real number | nRMSE (−RMSE) |

**Goal:** a deep model that works well on many kinds of tables without heavy tuning. **Scope:** numerical and categorical columns; long free text is not addressed.

> "Given a labelled table, learn a model that predicts the label of a new row and works well across many kinds of tables without complex tuning."

---

## 3. Section 1: Introduction

- **Context:** medicine, markets, finance. Unlike images and text, every table is different; users add and remove columns freely, which can cause missing information or noise.
- **Difficulties:** hyperparameter search is expensive; there is no general way to pick a model.
- **Goal:** a "sure bet" DNN.
- **Three drawbacks:** P1, P2, P3. The authors call P2 the **primary obstacle**.
- **Claimed contributions:** (1) beats GBDTs and DNNs on small and large tables; (2) stable across column count, size and task type; (3) fixed parameters still perform well and save time.

> "Tabular data is everywhere, but every table is different and often has missing or noisy columns, so users struggle to choose a model and spend a lot of effort tuning. The authors want a 'sure bet' neural network, by solving three drawbacks: not exploiting each column's meaning, needing lots of data, and over-smooth predictions."

---

## 4. P1: Lack of rotational variance

"P1" is only a label (problem number 1).

> **P1:** Each table column has its own meaning, but a DNN mixes columns instead of exploiting that (rotational invariance), so it is easily disturbed by uninformative columns, and the more of them there are, the more data it needs.

### Breaking down the phrase

| Term | Meaning |
|---|---|
| Rotation | Mixing the original columns into new ones |
| Rotational variance | Rotating the data changes how well the model learns |
| Lacking it (rotational invariance) | The model learns equally well with or without rotation |

### The four ideas in the P1 paragraph

1. Each column has its own meaning.
2. Rotationally variant algorithms (such as trees) learn tables more efficiently.
3. DNNs are rotationally invariant; their worst-case sample complexity grows **at least linearly** with the number of uninformative features (Ng, 2004).
4. Users often put uninformative columns into tables.

### Rotation example

Rule: pass if Math ≥ 5. Rotation: `c1 = Math + Lit`, `c2 = Lit − Math`.

| Student | Math | Lit | c1 | c2 | Result |
|---|---|---|---|---|---|
| An | 3 | 5 | 8 | 2 | Fail |
| Binh | 6 | 9 | 15 | 3 | Pass |
| Chi | 4 | 9 | 13 | 5 | Fail |
| Dung | 7 | 6 | 13 | −1 | Pass |

- **Tree, one question:** original `Math ≥ 5?` gets 4/4. Rotated `c1 ≥ 14?` gets 3/4 (Chi and Dung share c1 = 13 but differ in result). With more questions a tree can still fit, but it becomes more complex.
- **DNN:** computing `(c1 − c2) / 2` recovers Math exactly, so 4/4 in both cases.

### Why is it called "rotation"?

Treat each sample as a point and each column as an axis. Moving to c1, c2 rotates the axes by 45° and scales by √2. A boundary that was vertical (along one column) becomes slanted. A tree only cuts along single axes, so it needs a staircase; a DNN can draw a slanted line and is unaffected.

### What is rotation for?

It is **only a verification experiment**. It is not a step of ExcelFormer and does not improve predictions. Rotation keeps the information and only removes the boundaries between columns, so any drop in score shows the model had relied on the original columns.

| Change to the table | Can the original column be recovered? |
|---|---|
| Delete a column | No |
| Rotate | Yes |

> "It is only a verification experiment. The authors mix the columns to see whether the model really relies on individual columns. In normal use nothing is rotated."

### How does a DNN mix columns?

Scores: Math = 3, Lit = 5, ID = 2.

| Neuron | Math | Lit | ID | Sum | After ReLU |
|---|---|---|---|---|---|
| h1 | 0.5×3 | +0.3×5 | +0.2×2 | 3.4 | 3.4 |
| h2 | 0.1×3 | −0.4×5 | +0.6×2 | −0.5 | 0 |

Changing only ID from 2 to 12 gives h1 = 5.4 and h2 = 5.5: the useless column changes both. A tree asking `Math ≥ 5?` is unaffected.

In FT-Transformer and ExcelFormer, each column is embedded separately and then mixed in attention.

A DNN **can** learn near-zero weights for useless columns, but it needs enough data.

### Why not drop useless columns from the start?

Obviously useless columns (an ID number) should be dropped. However:

1. It is not always known which columns are useless.
2. A column may look useless alone but be useful together with another:

| Drug X | Drug Y | Side effect? |
|---|---|---|
| No | No | No |
| No | Yes | Yes |
| Yes | No | Yes |
| Yes | Yes | No |

3. "Less informative" is not "uninformative", and a removal threshold is yet another choice.

ExcelFormer takes a middle path: keep the column but restrict how it can send information (SPA).

### What about text columns?

A DNN **does not know** how to turn text into numbers; a preprocessing step in front of it must do that.

| Method | Description |
|---|---|
| One-hot | One 0/1 column per value |
| CatBoost Encoder (used by ExcelFormer) | Replace with the group's mean label |
| Embedding layer | The network learns a vector per value |

In ExcelFormer: text → CatBoost Encoder → number → embedding layer → vector → SPA, GLU.

---

## 5. P2: Large data demand and Figure 1

DNNs have a **large hypothesis space** (they can represent very many rules), so with few samples they easily pick the wrong one.

| Student | Math | ID | Result |
|---|---|---|---|
| An | 3 | 100 | Fail |
| Binh | 6 | 201 | Pass |
| Chi | 4 | 102 | Fail |
| Dung | 7 | 203 | Pass |

`Math ≥ 5` and `ID is odd` both score 4/4. A new student (Math 8, ID 104, actually passes): only the first rule is right. More data eliminates more wrong rules.

The paper says more data is needed for *robust performances*, meaning good and stable performance, not the model's "confidence".

> "P2: DNNs need a lot of training data to perform well; with little data they usually trail tree models."

### How to read Figure 1

1. **Title:** dataset name; the number in brackets is the training sample count at 100%.
2. **Horizontal axis:** percentage of the training set used.
3. **Vertical axis:** performance on test data, higher is better. Tick spacing is **non-uniform**.
4. **Legend:** XGBoost (light blue) and CatBoost (dark blue) are trees; MLP (orange), SAINT (pink) and FT-Transformer (red) are neural networks.
5. **Trace each line** from left to right.
6. **Compare:** vertically (which is higher), by slope (how much more data helps), and at crossings (when the lead changes).

All three panels make **the same point, P2**, on three task types.

| Dataset | Task | Metric | Leader at 1% | Leader at 100% |
|---|---|---|---|---|
| higgs-small (63K) | Binary | AUC | CatBoost ~70.8 | FT-Transformer ~80.5 |
| segmm-gpu (155K) | Regression | −RMSE | XGBoost ~−0.023 | SAINT ~−0.016 |
| jannis (54K) | Multi-class | Accuracy | XGBoost ~62.8 | FT-Transformer ~73.3 |

jannis in detail (estimates):

| Data | Approx. samples | XGBoost | FT-Transformer |
|---|---|---|---|
| 1% | 540 | 62.8 | 62.4 |
| 5% | 2,700 | 66.6 | 65.1 |
| 10% | 5,400 | 68.4 | 67.9 |
| 20% | 10,700 | 70.2 | 70.3 |
| 50% | 27,000 | 71.6 | 71.9 |
| 100% | 54,000 | 72.6 | 73.3 |

**Caveats:** axes are non-uniform (on higgs-small the 79–81 range is magnified about 3 times relative to 71–79); not every DNN wins with full data; on segmm-gpu at 100%, XGBoost is still level with or slightly above FT-Transformer; only 3 datasets, no standard deviations, and ExcelFormer is not shown.

> "All three plots show that with little data tree models are better, and as data grows neural networks pull ahead. That is why the authors propose creating more data with Hid-Mix and Feat-Mix."

---

## 6. P3: Over-smooth solution

DNNs prefer predictions that change gradually, while tabular data often jumps sharply at a threshold.

Rule: a therapy suits ages 18 to 60.

```
Truth                                Over-smooth DNN
 1 |      ┌──────────┐                1 |         .----.
   |      │          │                  |      .-'      '-.
 0 |──────┘          └──────          0 |___.-'            '-.___
   +------18---------60---- Age         +------18---------60---- Age
```

| Age | Answer | Tree | Over-smooth DNN (probability) |
|---|---|---|---|
| 17 | 0 | 0 | 0.55 (wrong) |
| 19 | 1 | 1 | 0.64 |
| 59 | 1 | 1 | 0.62 |
| 61 | 0 | 0 | 0.53 (wrong) |

A DNN **can** learn jagged boundaries with enough data, but it tends to smooth. **Figure 3** of the paper shows jagged boundaries on Higgs. Solution: **GLU**.

> "P3: DNNs tend to predict gradual changes, so they struggle to capture the sharp, irregular boundaries of tabular data."

---

## 7. Section 2: Related work

### 2.1 Tabular data prediction

| Direction | What is missing |
|---|---|
| GBDT (XGBoost) | Still preferred, especially on small tables |
| New neural modules for feature interaction | Have not surpassed GBDTs |
| Tree-like models (TabNet, Net-DNF, NODE) | Have not surpassed GBDTs |
| Conventional methods and regularization (Wide & Deep, DeepFM, TANGOS) | Have not surpassed GBDTs |
| Feature representation (embedding, discretization) | Have not surpassed GBDTs |
| Self-supervision and pretraining (XTab) | Hard to transfer across domains; XTab gains are modest |
| TabPFN | Good for small classification; less efficient on large data and regression |

### 2.2 Data augmentation

| Kind | What it does | When used | Examples |
|---|---|---|---|
| Preprocessing | Changes the data's form | Training and testing | CatBoost Encoder, quantile |
| Augmentation | Adds new samples | Training only | Mixup, CutMix, Feat-Mix, Hid-Mix |
| Metric | Scores the model | Evaluation | AUC, Accuracy, nRMSE |

**Problem with Mixup (paper's example):** mixing a 70-year-old and a 10-year-old (both unsuitable) yields a 40-year-old labelled "no", although that person could be suitable.

Two samples, mixed 50/50:

| Sample | Math | Lit | ID | Seat | Pass |
|---|---|---|---|---|---|
| A | 4 | 8 | 100 | 2 | 0 |
| B | 8 | 6 | 200 | 6 | 1 |

| Method | Where | How | New sample | Label |
|---|---|---|---|---|
| Mixup | Input | Average | (6, 7, 150, 4) | 0.5 |
| ManifoldMix | Hidden layer | Average | [0.2, 0.8] and [0.6, 0.4] give [0.4, 0.6] | 0.5 |
| CutMix (used in SAINT) | Input | Swap columns (Math, ID from A) | (4, 6, 100, 6) | 0.5 |
| Feat-Mix (proposed) | Input | Swap columns, label weighted by importance (0.6, 0.3, 0.05, 0.05) | (4, 6, 100, 6) | 0.35 |
| Hid-Mix (proposed) | Embedding | Swap dimensions | [0.2, 0.8, 0.5, 0.1] and [0.9, 0.3, 0.7, 0.6] give [0.2, 0.3, 0.5, 0.6] | 0.5 |

**Image variants** (the paper only groups them; the mechanisms are general knowledge): AttentiveMix (most attended region), SaliencyMix (most salient region), ResizeMix (shrink an image and paste it), PuzzleMix (optimized placement). Not directly applicable to tables.

**Kadra et al.:** tried several augmentation techniques for MLPs; effective on only a limited number of datasets and costly to enumerate.

> "Many directions have tried to improve DNNs for tabular data but they still struggle to beat tree models, especially with little data; and mixing methods from computer vision do not suit tables."

---

## 8. Section 3: ExcelFormer

```
Table ─► Preprocessing ─► Embedding ─► [ SPA ─► GLU ] × 3 ─► Prediction head ─► p
```

| Component | Role | Solves |
|---|---|---|
| Embedding | Each column becomes a vector (token) | |
| SPA | Controlled information exchange between columns | P1 |
| GLU | Transforms each vector | P3 |
| Prediction head | Produces the result | |

### 3.1 A. Semi-permeable attention (SPA)

`z' = softmax( ((z·Wq)(z·Wk)ᵀ ⊕ M) / √d ) (z·Wv)`

| Symbol | Meaning |
|---|---|
| z | Token matrix, f columns × d dimensions |
| Wq, Wk, Wv | Learned weight matrices |
| M | Fixed mask: −∞ (−10⁵ in the implementation) if I(receiver) > I(sender), otherwise 0 |
| I(·) | Feature importance, measured by mutual information |

Only a **more important** column sends to a **less important** one; the reverse is blocked.

Importance: Math 0.6 > Lit 0.3 > ID 0.05. Values: Math [6, 0], Lit [2, 4], ID [10, 10].

| Receiver | Scores (Math, Lit, ID) | After mask | After softmax | Output |
|---|---|---|---|---|
| Math | 0, 1, 2 | 0, −∞, −∞ | 1, 0, 0 | [6, 0] |
| Lit | 1, 1, 2 | 1, 1, −∞ | 0.5, 0.5, 0 | [4, 2] |
| ID | 1, 0, 0 | 1, 0, 0 | 0.58, 0.21, 0.21 | [6, 2.97] |

(The example omits the residual connection.) 32 attention heads by default.

> "SPA stops less important columns from sending information to more important ones."

### 3.1 B. Interaction-attenuated initialization (IAI)

`Var(w) = γ · Var_prev(w)`, γ = 10⁻⁴, mean kept at 0. Var_prev follows He or Xavier. Applied to all SPA parameters.

Example standard deviation: usual 0.1; with IAI 0.1 × √10⁻⁴ = 0.001.

**Why it is needed:** SPA blocks only one direction; the remaining paths would start by mixing with random weights.

| At the start (Lit = 5) | F (mixed part) | New Lit = Lit + F |
|---|---|---|
| SPA only | +3.2 | 8.2 |
| SPA + IAI | +0.032 | 5.032 |

Useful interactions grow as the data supports them. Interaction is not removed altogether because it is still necessary.

Unlike ReZero and LayerScale, IAI shrinks each weight directly instead of multiplying the branch by a learned factor.

| | SPA | IAI |
|---|---|---|
| Controls | Which direction may pass | How strong it is at the start |
| Nature | Fixed throughout | Set only at initialization |

> "SPA blocks only one direction, so IAI is added to make columns barely mix at the start; the model increases interaction only when the data shows it helps."

### 3.2 GLU

**What the FFN does:** attention mixes across columns; the FFN transforms each column's vector and does not mix columns.

| | Formula |
|---|---|
| Vanilla FFN | z' = Linear1(ReLU(Linear2(z))) |
| GLU | z' = tanh(Linear1(z)) ⊙ Linear2(z) |

Both use 2 fully connected layers, so cost is similar. Standard GLU uses sigmoid; the paper uses tanh for better optimization.

With z = [2, −1] and identity linear layers: FFN (ReLU) gives [2, 0]; GLU gives [1.93, 0.76].

Flexibility: `tanh(x − 5) × (x − 8)`:

| x | Output |
|---|---|
| 3 | 4.82 |
| 6.5 | −1.36 |
| 10 | 2.00 |

The sign changes twice; an FFN with a single hidden neuron changes sign at most once (a wider FFN can also do this).

**GLU in the embedding layer:** `zᵢ = tanh(fᵢ·Wᵢ,₁ + bᵢ,₁) ⊙ (fᵢ·Wᵢ,₂ + bᵢ,₂)`. Example: tanh([1, −0.5]) = [0.76, −0.46], times [3, 1] gives [2.28, −0.46].

**Note:** the paper gives no theoretical proof that GLU fits irregular boundaries better, only experiments. GLU is not a new idea of the authors.

> "The FFN processes each column's vector after attention. The authors replace it with GLU because multiplying two branches makes the model more flexible, with better results at almost the same cost."

### 3.3 A. Preprocessing

**Numerical columns: quantile transformation** (based on rank)

| Income (millions) | 5 | 6 | 7 | 8 | 100 |
|---|---|---|---|---|---|
| Min-max (x − 5)/95 | 0 | 0.01 | 0.02 | 0.03 | 1 |
| Quantile | 0 | 0.25 | 0.5 | 0.75 | 1 |

New values: 6.5 gives 0.375; 200 gives 1. Libraries can further map to a normal distribution; the paper does not say which is used.

**Categorical columns: CatBoost Encoder**

`value = (sum of labels in the group + global mean) / (group count + 1)`

During training only earlier rows are counted (global mean 0.5):

| Row | School | Pass | Computation | Value |
|---|---|---|---|---|
| 1 | A | 0 | (0 + 0.5)/1 | 0.50 |
| 2 | B | 1 | (0 + 0.5)/1 | 0.50 |
| 3 | A | 0 | (0 + 0.5)/2 | 0.25 |
| 4 | B | 1 | (1 + 0.5)/2 | 0.75 |

At test time the whole training set is used: A = 0.17; B = 0.83; unseen value = 0.50. Using only earlier rows avoids **label leakage**. Coding A = 1, B = 2 would create a false order.

> "Numerical columns are transformed by rank so outliers do not distort the data; text columns are replaced by each group's mean label, computed so the answer is not leaked."

### 3.3 B. Prediction head

`p = φ(Linear_d(P-ReLU(Linear_f(z^(L)))))`

| Step | What it does | Shape |
|---|---|---|
| z^(L) | Output of the last block | f × d |
| Linear_f | Fuses information across columns | C × d |
| P-ReLU | Negative values times a learned factor | C × d |
| Linear_d | Compresses the embedding dimension | C |
| φ | Produces the result | C |

Example: Math [2, 1], Lit [1, −1], ID [0, 3].

| Step | Computation | Result |
|---|---|---|
| Linear_f | 1×Math + 0.5×Lit − 0.5×ID | [2.5, −1] |
| P-ReLU (0.25) | −1 × 0.25 | [2.5, −0.25] |
| Linear_d | 1×2.5 + 2×(−0.25) − 1 | 1.0 |
| sigmoid | sigmoid(1.0) | 0.73 (pass) |

| Task | C | φ |
|---|---|---|
| Binary | 1 | sigmoid |
| Multi-class | Number of classes | softmax, e.g. [2, 1, 0] gives [0.67, 0.24, 0.09] |
| Regression | 1 | sigmoid (as stated in the paper; unusual and unexplained) |

> "Before the model, numerical columns get a quantile transform and text columns are encoded with the CatBoost Encoder; at the end the head fuses information across columns, compresses the vectors and outputs the result."

---

## 9. Section 4: Data augmentation

Mixup pushes the model to behave linearly between two samples, which conflicts with irregular boundaries (Figure 3). λ is drawn at random from a Beta(α, α) distribution.

### Hid-Mix: swap embedding dimensions

`z_m = S_H ⊙ z₁ + (1 − S_H) ⊙ z₂`, `y_m = λ·y₁ + (1 − λ)·y₂`

d = 4, λ = 0.75: take 3 dimensions from sample 1.

| | Dim 1 | Dim 2 | Dim 3 | Dim 4 | Label |
|---|---|---|---|---|---|
| Sample 1 | **0.2** | **0.8** | **0.5** | 0.1 | 0 |
| Sample 2 | 0.9 | 0.3 | 0.7 | **0.6** | 1 |
| New sample | 0.2 | 0.8 | 0.5 | 0.6 | 0.25 |

All columns swap the same dimension positions. The authors argue it behaves like bagging and helps reduce noise.

### Feat-Mix: swap columns, label weighted by importance

`x_m = s_F ⊙ x₁ + (1 − s_F) ⊙ x₂`, `y_m = Λ·y₁ + (1 − Λ)·y₂`

Λ = total importance of columns taken from sample 1 / total importance of all columns.

| | Math (0.6) | Lit (0.3) | ID (0.05) | Seat (0.05) | Label |
|---|---|---|---|---|---|
| Sample 1 | **4** | 8 | **100** | 2 | 0 |
| Sample 2 | 8 | **6** | 200 | **6** | 1 |
| New sample | 4 | 6 | 100 | 6 | Λ = 0.65, label 0.35 |

Without feature importance, Feat-Mix resembles CutMix. The authors argue Feat-Mix also encourages fewer feature interactions.

---

## 10. Section 5: Training and loss functions

The two schemes can be applied successively (Feat-Mix, embedding, Hid-Mix) or separately; for each dataset the authors use only one.

| Task | Loss | Example |
|---|---|---|
| Classification | Cross-entropy | Predict 0.73, label 1: 0.31. Mixed label 0.35: 0.96 |
| Regression | MSE | Predict 7.5, true 8: 0.25 |

---

## 11. Section 6: Experiments

### 6.1 Setup

| Item | Value |
|---|---|
| Architecture | L = 3, d = 256, 32 attention heads (Section 3.1), attention dropout 0.3 |
| Training | AdamW, learning rate 10⁻⁴, no weight decay, α_H = α_F = 0.5, early stopping patience 32 |
| Data | 96 small tables (under 10,000 samples, Taptap benchmark), 21 large tables (up to 581,835 samples) |
| Split | 80% train, 20% test; 20% of train held out for validation (1,000 samples: 640 / 160 / 200) |
| Tuning | Optuna. Mix Tuned: augmentation only. Fully Tuned: everything |
| Compared | XGBoost, CatBoost, FTT, SAINT, MLP, DCN v2, AutoInt, TabPFN, TransTab, XTab |
| Metrics | AUC, ACC, nRMSE; summarized by average rank |

Average rank example:

| Model | Dataset 1 | Dataset 2 | Average rank |
|---|---|---|---|
| A | 1 | 2 | 1.5 |
| B | 2 | 1 | 1.5 |
| C | 3 | 3 | 3 |

### 6.2 Main results (lower rank is better)

**Table 1: 96 small datasets**

| ExcelFormer setting | ExcelFormer | Tuned XGBoost |
|---|---|---|
| No augmentation (tuned) | 4.11 | 4.20 |
| Feat-Mix (default) | 3.91 | 4.21 |
| Hid-Mix (default) | 3.62 | 4.29 |
| Mix Tuned | 3.20 | 4.34 |
| Fully Tuned | 3.41 | 4.28 |

**Table 2: 21 large datasets**

| Model | Rank |
|---|---|
| XGBoost (default) | 8.52 |
| CatBoost (default) | 7.52 |
| FTT (default) | 6.71 |
| ExcelFormer Feat-Mix (default) | 6.62 |
| ExcelFormer Hid-Mix (default) | 4.76 |
| XGBoost (tuned) | 4.29 |
| CatBoost (tuned) | 6.24 |
| FTT (tuned) | 5.19 |
| ExcelFormer Mix Tuned | 2.38 |
| ExcelFormer Fully Tuned | 2.05 |

Per-dataset examples (Table 15), default Hid-Mix against tuned XGBoost:

| Dataset | ExcelFormer | XGBoost | Winner |
|---|---|---|---|
| pol (−RMSE) | −2.862 | −4.331 | ExcelFormer |
| road-safety (Accuracy %) | 88.15 | 90.48 | XGBoost |

### 6.3 Is it a "sure bet"? (Table 3)

| Group | Hid-Mix (default) | Best competitor | Mix Tuned |
|---|---|---|---|
| Classification | 3.88 | TabPFN 4.01 | 3.78 |
| Regression | 3.81 | XGBoost 3.43 | 3.17 |
| 16 or more columns | 3.62 | CatBoost 4.17 | 3.17 |

Mix Tuned leads every group. Default Hid-Mix leads every group except regression.

### 6.4 Ablation

**Table 4** (no data augmentation):

| Configuration | Rank (± std) |
|---|---|
| Baseline | 4.31 ± 0.94 |
| + IAI | 3.87 ± 1.58 |
| + SPA | 3.73 ± 2.04 |
| + GLU | 3.71 ± 1.52 |
| + SPA + IAI | 2.45 ± 1.60 |
| + SPA + IAI + GLU | 2.31 ± 1.46 |

**Table 5** (ranks computed separately per backbone):

| Augmentation | FT-Transformer | ExcelFormer |
|---|---|---|
| None | 3.28 | 3.68 |
| Mixup | 3.80 | 3.46 |
| CutMix | 2.91 | 2.88 |
| Feat-Mix | 2.50 | 2.38 |
| Hid-Mix | 2.24 | 2.36 |

---

## 12. Section 7: Conclusions

SPA + IAI, GLU, Hid-Mix and Feat-Mix make up ExcelFormer, which has a size comparable to earlier tabular Transformers and which the authors say beats GBDTs and DNNs without hyperparameter tuning.

---

## 13. Appendices

### A. Feat-Mix against CutMix (Table 6, with added Gaussian noise columns)

| Dataset (AUC) | CutMix: clean → noisy | Feat-Mix: clean → noisy |
|---|---|---|
| Breast | 0.702 → 0.688 | 0.713 → 0.700 |
| Diabetes | 0.822 → 0.809 | 0.837 → 0.834 |
| Campus | 0.972 → 0.938 | 0.980 → 0.969 |

On all 6 datasets in the table Feat-Mix scores higher than CutMix, and overall it drops less.

### B. Rotation test (Figure 5)

Uses binary classification datasets with only numerical columns and under 300 samples, with Gaussian noise columns added. Medians estimated from Figure 5a:

| Model | No rotation | Rotation | Drop |
|---|---|---|---|
| XGBoost | ~0.84 | ~0.72 | ~0.12 |
| CatBoost | ~0.87 | ~0.74 | ~0.13 |
| ExcelFormer (no augmentation) | ~0.86 | ~0.79 | ~0.07 |
| FT-Transformer | ~0.84 | ~0.80 | ~0.04 |

Trees drop the most. ExcelFormer drops more than FTT, meaning it relies more on individual columns.

### C. Tuning spaces (Tables 8–10)

ExcelFormer: layers 2–5, d ∈ {64, 128, 256}, heads ∈ {4, 8, 16, 32}, dropout 0–0.5, learning rate, weight decay, mix type and α; 50 iterations. XGBoost and CatBoost: up to 4096 trees; the tables list 500 tuning iterations.

### D. Development time (Table 7, seconds)

| Model | eye | california | house | jannis | higgs-small | Average |
|---|---|---|---|---|---|---|
| XGBoost (tuned) | 699.92 | 325.48 | 238.95 | 2260.57 | 425.67 | 790.12 |
| CatBoost (tuned) | 1241.43 | 589.10 | 387.77 | 4100.39 | 714.53 | 1406.64 |
| ExcelFormer (default) | 39.29 | 51.80 | 59.41 | 166.57 | 160.48 | 95.51 |

The paper also says ExcelFormer needs only about 1/100 to 1/50 of FTT's development time.

### E. Metric implementation

- **Feature importance:** sklearn's `mutual_info_classif` and `mutual_info_regression`. The paper calls it normalized mutual information; from general knowledge, these two functions return unnormalized values.
- **Average normalized AUC:** within each dataset, (score − min) / (max − min). For example 0.80, 0.85, 0.90 become 0, 0.5, 1. Then average over datasets.
- **Rank:** 5 runs with different seeds, averaged, then ranked.

### F, G. Datasets and detailed results

Tables 11–13 describe 117 datasets; Tables 14–15 give per-dataset scores.

---

## 14. Points to be careful about and Q&A

| Issue | Detail |
|---|---|
| SPA direction | The introduction says important columns gather from less important ones; Eq. 2 and Section 3.1 say the opposite. Follow the equation |
| "No tuning needed" | Large tables: the best default (4.76) loses to tuned XGBoost (4.29); default Feat-Mix (6.62) trails all three tuned competitors |
| Choosing Hid-Mix or Feat-Mix | This is itself a tuning choice |
| Lead without augmentation | Small: 4.11 against 4.20, standard deviation about 2.7 |
| Duplicate data | Apparent duplicates among the 96 small datasets (inferred from names, shapes and similar scores): Audit Data twice, Estonia twice, three Pima variants |
| Mixup "harmful" | Harmful on FTT (3.80 against 3.28), but on ExcelFormer better than none (3.46 against 3.68) |
| Tuning iterations | Section 6.1 says 50 on small tables, Tables 9–10 list 500; unclear |
| 8–15 times faster | A ratio of averages; on higgs-small alone it is about 2.7–4.5 times |
| Minor errors | "GRU" should be GLU (6.1); sigmoid for regression (3.3); Figure 5 disagrees with its caption (AUC and accuracy, 15 and 20 seeds) |
| Filtering columns first | No comparison with prior feature selection was found in the paper; this could be tried in a demo |

**Likely questions**

- **What is rotation for?** Verification only; nothing is rotated in normal use.
- **Why not drop useless columns?** They are not always known; some columns help only together with others.
- **What about text columns?** The CatBoost Encoder turns them into numbers first.
- **Are XGBoost and CatBoost neural networks?** No, they are GBDTs.

---

## 15. Errors in the Vietnamese translation

The file `ai-4a559e01-dc85-4112-a87b-87c8dfe290ef.pdf` appears to be a machine translation. Use the English `2301.02819v4.pdf` for numbers and terminology.

| Original | Translated as |
|---|---|
| SAINT | "THÁNH" (a holy saint) |
| Cat (CatBoost) | "Mèo" (the animal) |
| Model | "Người mẫu" (fashion model) |
| Mixup | "Sự nhầm lẫn" (confusion) |
| FT-Transformer | "Máy biến áp FT" (electrical transformer) |
| Weight decay | "Giảm cân" (losing weight) |
| Why is Feat-Mix superior (Appendix A) | A question about an audio mix |

Also worth fixing: "giải pháp chắc chắn" should read "lựa chọn chắc ăn" (sure bet), and "khả năng phù hợp" should read "khả năng khớp dữ liệu" (fitting capability). Some table underlines and figure labels are misplaced.

---

## 16. Detailed explanations

43 separate explanations grouped by topic. Example numbers are made up (unless stated to come from the paper), may differ between topics, and some points repeat the sections above.

### A. Paper overview

#### 1. First full read of the paper

I read both PDFs, 18 pages each. `2301.02819v4.pdf` is the English paper, and `ai-4a559e01-….pdf` is a Vietnamese translation of it that looks machine-made. The dense per-dataset results (Table 14) are tiny in the page images, so I haven't checked them number by number.

##### The paper
**ExcelFormer: Can a DNN be a *Sure Bet* for Tabular Prediction?** (Chen, Yan et al., arXiv v4, May 2024, formatted for KDD '24)

**Goal:** one deep model that works well across many tabular datasets with little or no tuning.

| Problem with deep tabular models | Proposed fix |
|---|---|
| P1: Rotational invariance makes them sensitive to uninformative features | **Semi-permeable attention (SPA)**: a mask based on mutual information stops a feature from receiving information from less informative ones. Attention weights also start near zero (variance scaled by γ = 10⁻⁴). |
| P2: They need a lot of data | **Hid-Mix** swaps embedding dimensions between two samples. **Feat-Mix** swaps features and weights the labels by feature importance. |
| P3: Their decision boundaries are too smooth | A **GLU** layer with tanh replaces the Transformer's feedforward network. |

**Setup:** 96 small datasets (under 10k samples) and 21 larger ones, compared by average rank (lower is better) over 5 seeds.

**Main results**
- **Small datasets:** ExcelFormer ranks first in every comparison. Mix Tuned scores 3.20 against 4.34 for tuned XGBoost, and default Hid-Mix scores 3.62 against 4.29.
- **Large datasets:** the fully tuned version is best (2.05), followed by Mix Tuned (2.38).
- **Ablation:** the rank improves from 4.31 (baseline) to 2.31 with SPA, the initialization and GLU combined.
- **Augmentation:** Feat-Mix and Hid-Mix beat Mixup and CutMix on both backbones tested.

##### Points to question
1. **The SPA direction is contradictory.** The introduction says more informative features gather information from less informative ones. Eq. 2 and Section 3.1 say the opposite.
2. **The "no tuning needed" claim is overstated for large datasets.** Tuned XGBoost (4.29) beats default Hid-Mix (4.76), and default Feat-Mix (6.62) trails all three tuned baselines. Choosing between the two mixes is also a form of tuning.
3. **Some of the 96 datasets look duplicated.** Examples are Audit Data (listed twice), the Estonia passenger list (twice) and three Pima diabetes variants with identical shapes. This could skew the average ranks.
4. **The no-augmentation lead is small:** 4.11 against 4.20 for XGBoost, with standard deviations near 2.7.
5. **There are smaller errors.** "GRU" appears where GLU is meant (6.1), sigmoid is stated as the output activation for regression (3.3), and Figure 5 disagrees with its caption (AUC vs. accuracy, 15 vs. 20 seeds).

##### The Vietnamese translation
Use the English version for terminology and table formatting. The translation has serious errors:

| Original | Translated as (meaning) |
|---|---|
| SAINT | "THÁNH" (a holy saint) |
| Cat (CatBoost) | "Mèo" (the animal) |
| Model | "Người mẫu" (fashion model) |
| Mixup | "Sự nhầm lẫn" (confusion) |
| FT-Transformer | "Máy biến áp FT" (electrical transformer) |
| Weight decay | "Giảm cân" (losing weight) |
| Appendix A, "Why is Feat-Mix superior…" | a question about a premium audio mix |

Some underlines and labels in its tables and figures are also misplaced or overlapping.

#### 2. Explaining the abstract

##### The main idea in one sentence
The authors want a deep learning model that is a **"sure bet"** for tabular data: it performs well on many kinds of tables without users needing complex tuning.

##### 1. Context
- **Tabular data** has rows as samples and columns as features, for example patient records or bank transactions.
- Everyone builds tables their own way: columns are chosen subjectively, some are redundant or noisy, and the prediction targets differ.

##### 2. Problem
The two common model families are **GBDT** (XGBoost, CatBoost) and **deep neural networks (DNN)**. Non-expert users face two difficulties:
1. **Choosing a model is hard**, because each model suits a different kind of data.
2. **Hyperparameters must be searched** (settings chosen before training, such as learning rate or number of layers), otherwise results are poor.

##### 3. Three DNN drawbacks and their solutions

| Drawback | Plain meaning | Solution |
|---|---|---|
| **P1.** Lack of rotational variance | A DNN does not exploit that each column has its own meaning, so useless columns easily disturb it | **Semi-permeable attention (SPA)**: less informative columns cannot send information to more important ones |
| **P2.** Large data demand | With few samples a DNN usually trails GBDT | **Hid-Mix, Feat-Mix**: mix two samples to create new training samples |
| **P3.** Over-smooth solution | Hard to learn jagged, irregular decision boundaries | **GLU**: replaces the feedforward network in the Transformer and fits data better |

**About "rotational invariance":** "rotating" data means mixing columns into new combinations, for example blending *age* and *income* into mixed columns. A rotationally invariant algorithm learns the mixed table as well as the original, meaning it does not rely on each column's own meaning. Decision trees differ because they split on individual columns. So the paper aims to **break** this invariance.

##### 4. Results
According to the authors, ExcelFormer beats previous methods on many tasks and can be used without complex tuning.

**Note for Q&A:** "no tuning needed" holds best for the 96 small tables. On the 21 large ones, tuned XGBoost (average rank 4.29) is still better than ExcelFormer with default Hid-Mix (4.76). Lower rank is better.

##### Phrases worth fixing in the Vietnamese translation
- "giải pháp chắc chắn" → **"lựa chọn chắc ăn"** (sure bet)
- "khả năng phù hợp của mô hình" → **"khả năng khớp dữ liệu"** (model fitting)
- "mạng nơ-ron truyền thẳng có chú ý" (attentive feedforward network) here simply means the **GLU** layer

#### 3. The abstract: concrete examples

One running problem: **predict whether a therapy suits a patient** (1 = suitable, 0 = not). The numbers below are **made up for illustration**, except the last part, which comes from the paper.

| Patient | Age | Blood pressure | Sex | Record ID | Suitable? |
|---|---|---|---|---|---|
| A | 70 | 150 | Male | A017 | 0 |
| B | 10 | 110 | Male | B203 | 0 |
| C | 45 | 130 | Female | C981 | 1 |

This is **tabular data**. The "Record ID" column is practically useless for prediction.

##### P1: Rotation and SPA
Rotate the *Age* and *Blood pressure* columns by 45°:

- new column 1 = (Age + Blood pressure) / √2
- new column 2 = (Blood pressure − Age) / √2

Patient A goes from (70, 150) to (155.6, 56.6). The simple rule "Age > 60 means unsuitable" is now spread over both columns. A rotationally invariant model finds both tables equally hard, so it gains nothing from the original table already having a clear "Age" column.

**SPA:** suppose importance is Age > Blood pressure > Sex > Record ID.

| Receiver ↓ / Sender → | Age | Blood pressure | Sex | Record ID |
|---|---|---|---|---|
| **Age** | ✅ | ❌ | ❌ | ❌ |
| **Blood pressure** | ✅ | ✅ | ❌ | ❌ |
| **Sex** | ✅ | ✅ | ✅ | ❌ |
| **Record ID** | ✅ | ✅ | ✅ | ✅ |

"Record ID" may receive from every column but cannot disturb any other column in the attention step.

##### P2: Creating more data
**Why Mixup is often unsuitable:** mixing A (70 years) and B (10 years) halfway gives a **40-year-old** labelled **0**, because both are 0. But a 40-year-old may well be suitable, so the new sample teaches the wrong thing.

**Feat-Mix** (swap whole columns between A and C), with importance 0.5, 0.3, 0.15, 0.05:

- Take *Age* and *Record ID* from A and the other two columns from C.
- New sample: **(70, 130, Female, A017)**
- A's share = 0.5 + 0.05 = 0.55
- New label = 0.55 × 0 + 0.45 × 1 = **0.45**

CutMix (which only counts columns) would give 0.5.

**Hid-Mix** (mixing embedding vectors). Suppose "Age" is encoded as 4 numbers:

- A: [**0.2**, 0.8, **0.5**, 0.1]
- C: [0.9, **0.3**, 0.7, **0.6**]
- New sample: [0.2, 0.3, 0.5, 0.6]
- Each contributes half, so the label = **0.5**

The other columns swap at exactly the same positions.

##### P3: Over-smooth solutions and GLU
Suppose the true rule is that only people aged 18 to 60 are suitable. The result changes abruptly between 60 and 61. An over-smooth model may predict about 0.5 for both, while a decision tree cuts exactly at the threshold.

**GLU** computes `tanh(a) × b`, where one branch acts as a "valve" on the other. With b = 2:

| a | Result |
|---|---|
| 3 | ≈ 1.99 (almost all passes) |
| 0 | 0 (blocked) |
| −3 | ≈ −1.99 (sign flipped) |

##### Real examples from the paper (Tables 15 and 7)
ExcelFormer with **default** Hid-Mix against **tuned** XGBoost:

| Dataset | ExcelFormer | XGBoost | Winner |
|---|---|---|---|
| pol (−RMSE, higher is better) | −2.862 | −4.331 | ExcelFormer |
| road-safety (accuracy, %) | 88.15 | 90.48 | XGBoost |

Average development time over 5 datasets: tuned XGBoost takes about **790 seconds**, default ExcelFormer about **96 seconds**.

#### 4. Problem statement

This is the **problem statement** (rubric item 2.1, **15 points**). The paper addresses **supervised prediction on tabular data**.

##### Input and output

| | Content | Example |
|---|---|---|
| **Given** | A labelled training table | Student records with results |
| **Input** | One row of *f* columns, **numerical** or **categorical** | Math = 3, Literature = 5, School = A |
| **Output** | Predicted label | Pass / Fail |

```
(Math=3, Literature=5, School=A) ──► [ Model F ] ──► Fail
              x                                        y
```

##### Three task types

| Type | Output | Example | Metric |
|---|---|---|---|
| Binary classification | 2 classes | Pass / Fail | AUC |
| Multi-class classification | Several classes | Excellent / Good / Average | Accuracy |
| Regression | A real number | Final score = 7.25 | nRMSE (−RMSE) |

For all three metrics, **higher is better**.

##### Goal of the paper
A deep model that is a **"sure bet"**:
- Good on **many kinds of tables** (small, large, few or many columns)
- **No heavy tuning needed**

##### Scope
The problem covers only **numerical** and **categorical** columns. **Long text is not addressed.**

##### One sentence to say
> "Given a labelled data table, learn a model that predicts the label of a new row, such that the model works well on many kinds of tables without complex tuning."

#### 5. Section 1: Introduction

##### The Introduction (Section 1 of the paper)

###### 1. Context
Tabular data is everywhere: **medicine** (clinical trials), **markets**, **finance** (risk).

| Images, text | Tabular data |
|---|---|
| Datasets share a fairly similar structure | Every table is different, with no common standard |
| For example: every image is a grid of pixels | For example: a hospital table and a bank table have entirely different columns |

Tables are made by **casual users**, so columns are added and removed freely, and information may be **missing** or **noisy**.

###### 2. Difficulties
- Expensive **hyperparameter search** for each dataset.
- **No general way** to choose a model.

###### 3. Goal
Design a **"sure bet"** DNN for many kinds of tables.

###### 4. Three drawbacks and solutions

| Drawback | Solution |
|---|---|
| **P1:** Lack of rotational variance | SPA + interaction-attenuated initialization |
| **P2:** Large data demand (the authors call it the **primary obstacle**) | Feat-Mix, Hid-Mix |
| **P3:** Over-smooth solution | GLU |

###### 5. Claimed contributions
1. Beats GBDTs and DNNs on both **small** and **large** tables.
2. Stable across **column count, size and task type**.
3. **Fixed parameters** still work well, saving time.

##### Two places to be careful
- **The introduction states SPA backwards:** it says important columns *gather* information from less important ones. **Equation 2** says the opposite: important columns **send** to weaker ones. Follow the equation.
- **Claim 3:** on the 21 large tables, tuned XGBoost still beats the best default version (4.29 against 4.76).

##### A talk of about 40 seconds
> "Tabular data is very common, but every table is different and often has missing or noisy columns. Users therefore struggle to choose a model and spend a lot of effort tuning. The authors want a 'sure bet' neural network, by solving three drawbacks: not exploiting the meaning of each column, needing lots of data, and over-smooth predictions."

---

### B. Background concepts

#### 6. What is a DNN

##### What is a DNN?
A **DNN (Deep Neural Network)** is a model made of **many layers** of computation in sequence that **learns its weights** from data. "Deep" means many layers.

##### 1. What does one neuron do?
**Multiply by weights → sum → apply a function.**

`z = 1×Math + 0×ID − 5`, then `p = sigmoid(z)` turns z into a number from 0 to 1.

| Student | Math | z | p | Prediction (p ≥ 0.5 is pass) |
|---|---|---|---|---|
| An | 3 | −2 | 0.12 | Fail |
| Binh | 6 | 1 | 0.73 | Pass |

##### 2. Several neurons form a network

```
 Input layer      Hidden layer(s)    Output layer
  (columns)        (one or more)       (result)

   Math ───────────► ○ ───┐
          ╲    ╱           ├────► ○  pass / fail
   Lit  ───────────► ○ ───┘
```

##### 3. Why several layers?
One neuron cannot solve the **drug X, Y** example (Yes = 1, No = 0). Adding a hidden layer can:

- `h1 = ReLU(X − Y)`
- `h2 = ReLU(Y − X)`
- `output = h1 + h2`

*(ReLU: negatives become 0, positives stay.)*

| X | Y | h1 | h2 | Output |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | **0** |
| 0 | 1 | 0 | 1 | **1** |
| 1 | 0 | 1 | 0 | **1** |
| 1 | 1 | 0 | 0 | **0** |

##### 4. How does a DNN learn?
Start with random weights → predict → compare with the answer → adjust weights to reduce error → repeat many times.

##### Link to the paper
- **MLP, FT-Transformer, ExcelFormer** are all DNNs. **XGBoost and CatBoost** are not; they use decision trees.
- **P1:** already at the "multiply by weights and sum" step, a DNN has **mixed the columns** together.

#### 7. What is GBDT

**GBDT = Gradient Boosted Decision Trees.**

| Part | Meaning |
|---|---|
| **Decision Trees** | Many **decision trees** |
| **Boosted** | Built **one after another**, each fixing the errors of the earlier ones |
| **Gradient** | How the **direction of correction** that reduces error is computed |

##### Example: predicting the final score
*(Made-up numbers; in practice each tree corrects only a small part.)*

**Step 0:** predict the mean score for everyone = **6.5**

**Tree 1:** `Math < 5?` → Yes: **−2**, No: **+2**

**Tree 2:** `Math < 3.5?` → Yes: **−0.5**, No: **+0.17**

| Student | Math | True score | Step 0 | After tree 1 | After tree 2 |
|---|---|---|---|---|---|
| An | 3 | 4 | 6.5 | 4.5 | **4.0** |
| Chi | 4 | 5 | 6.5 | 4.5 | **4.67** |
| Binh | 6 | 8 | 6.5 | 8.5 | **8.67** |
| Dung | 7 | 9 | 6.5 | 8.5 | **8.67** |
| **Total error** | | | 8 | 2 | **1.33** |

Each tree learns what is **still wrong** (true − predicted), so the total error keeps falling.

##### Compared with a DNN

| | GBDT | DNN |
|---|---|---|
| How it learns | Adds trees | Adjusts weights |
| Looks at columns | **One at a time** | **Mixes** them |
| Little data | Usually better | Usually worse |
| Examples | XGBoost, CatBoost | MLP, FT-Transformer, ExcelFormer |

#### 8. Are XGBoost and CatBoost trees

**Yes.** Both are **GBDT (Gradient Boosted Decision Trees)**: not **one** tree but **many decision trees in sequence**, each later tree **correcting the errors** of the earlier ones.

##### Example: predicting the final score (true value = 8)
*(Made-up numbers.)*

| Step | Tree adds | Total prediction | Remaining error |
|---|---|---|---|
| Tree 1 | 5 | 5 | 3 |
| Tree 2 | +2 | 7 | 1 |
| Tree 3 | +0.7 | 7.7 | 0.3 |
| ... | ... | near 8 | near 0 |

```
[Tree 1] + [Tree 2] + [Tree 3] + ...  =  final prediction
```

In the paper each model may use **up to 4096 trees** (Tables 9, 10), with early stopping.

##### How do the two differ?

| | XGBoost | CatBoost |
|---|---|---|
| Family | GBDT | GBDT |
| Strength | Popular, fast, many tuning options | Handles **text (categorical) columns** well |
| Typical tree shape | Each branch may ask a different question | **Symmetric trees**: the same question across a level |

##### Link to the CatBoost Encoder
ExcelFormer **borrows CatBoost's way of turning text into numbers**, but ExcelFormer itself is **still a neural network** and uses no trees.
---

### C. P1: Lack of rotational variance

#### 9. What is P1 and why rotate

##### What is P1?
**P1** is the first drawback: **DNNs lack rotational variance**. In other words, an ordinary DNN is **rotationally invariant**: it does not exploit that **each table column has its own meaning**.

##### Why rotate?
**Not to improve the data.** ExcelFormer does not rotate data in normal use. Rotation is only a **test** of whether a model relies on individual columns:

1. Train and test on the **original table**.
2. Mix the columns (rotate) in both training and test sets, then **train again**.
3. Compare the two results.

| After rotation | Meaning | For tabular data |
|---|---|---|
| Result **almost unchanged** | Rotationally invariant: the model never used the column structure | Bad |
| Result **drops sharply** | Rotationally variant: the model had exploited the original columns | Good |

So **a sharp drop after rotation is a good sign**: before, the model had used information that rotation destroys.

##### Example
True rule: **Age > 60 means unsuitable**.

| Patient | Original (Age, Blood pressure) | Rotated (c1, c2) |
|---|---|---|
| A | (**70**, 150) | (155.6, 56.6) |
| B | (**10**, 110) | (84.9, 70.7) |
| C | (**45**, 130) | (123.7, 60.1) |

- **Original table:** one column is enough: `Age > 60`.
- **Rotated table:** both columns must be combined: `c1 − c2 > 84.9`.

A decision tree cuts on **one column** at a time, so it suits the original table. On the rotated table it needs many cuts in a staircase shape.

##### Why is rotational invariance a drawback?
Imagine a table with 2 useful and 100 useless columns. A rotationally invariant algorithm treats the original table the same as one where all 102 columns are thoroughly mixed, so it must **find the useful directions itself** from the data. According to Ng (2004), the worst-case number of samples needed **grows at least linearly with the number of useless columns**. This makes P2 (lack of data) worse.

##### How does the paper test it?
Appendix B, Figure 5(a). The medians below are **estimated by eye from the chart**:

| Model | No rotation | Rotation | Drop |
|---|---|---|---|
| XGBoost | ~0.84 | ~0.72 | ~0.12 |
| CatBoost | ~0.87 | ~0.74 | ~0.13 |
| ExcelFormer (no augmentation) | ~0.86 | ~0.79 | ~0.07 |
| FT-Transformer | ~0.84 | ~0.80 | ~0.04 |

ExcelFormer drops more than FT-Transformer, meaning it **relies more on individual columns**, though not as much as decision trees. This comes from **SPA** (blocking some directions of information flow between columns) and **interaction-attenuated initialization** (columns are processed almost separately at first).

##### Short answer for Q&A
> "Rotating the data is a test. A table has columns with their own meanings, so a good model should exploit them. If mixing the columns does not affect a model, it never exploited them."

#### 10. Is P1 a drawback or just a label

##### 1. P1 is only a label
**P1 = Problem 1.** The authors use P1, P2, P3 as short names. The label "P1" has no other meaning.

The **content** of P1 is the drawback: **a DNN does not know how to exploit that each column has its own meaning.**

##### 2. Rotation is not required
**Using ExcelFormer requires no rotation.** "Rotation" is only a test to **detect** the drawback, and the drawback is named after the test, which is why it sounds confusing.

##### 3. An everyday example
To learn whether a person **uses colour** to recognize ripe fruit, show them **black-and-white** photos:

- Score **drops** → they **did** use colour.
- Score **unchanged** → they **never** used colour.

We do not want black-and-white photos; they are only for testing. Rotation is the same:

| Fruit example | Tabular data |
|---|---|
| Colour | The individual meaning of each column |
| Converting to black and white | **Rotation** (mixing the columns) |
| Score unchanged | The model does not exploit individual columns (**P1**) |

"Mixing columns" means replacing **Age** and **Blood pressure** with columns like **"Age + Blood pressure"** and **"Blood pressure − Age"**.

##### 4. Why is that a drawback?
A table has 3 columns: **Age**, **Blood pressure**, **Record ID**. A person knows at once that the record ID is useless.

- A **decision tree** examines each column, sees "Record ID" does not help, and **rarely picks it**.
- An **ordinary DNN** blends all columns from the start, so the useless column **seeps into** the useful ones. It needs **more data** to learn to ignore it.

##### 5. What does ExcelFormer do?
It restricts the mixing: **SPA** stops less important columns from sending information to more important ones in the attention step.

##### Summary for presenting
> "The first problem: a DNN mixes columns too freely, so useless columns disturb it. ExcelFormer fixes this by controlling the mixing."

#### 11. What does "lack of rotational variance" mean

##### Breaking down the phrase
| Term | Meaning |
|---|---|
| **Rotation** | Mixing original columns into new ones |
| **Rotational variance** | Rotating the data **changes** how the model learns |
| **Lacking** that property | With or without rotation, the model learns **the same** (also called **rotational invariance**) |

So "DNNs lack rotational variance" means: **a DNN does not care whether the columns are intact or mixed.**

##### Why does a DNN not care?
Because a DNN's first step is already **a weighted sum of the columns**.

Take patient A: Age = **70**, Blood pressure = 150. Mix as follows (dropping √2 for easy arithmetic):

- c1 = Age + Blood pressure = 220
- c2 = Blood pressure − Age = 80

Suppose the model needs to know Age:

| Data | DNN computes | Result |
|---|---|---|
| Original table | 1 × Age + 0 × Blood pressure | **70** |
| Mixed table | 0.5 × c1 − 0.5 × c2 | **70** |

The DNN only has to **learn different weights** to recover Age. To it, the two tables are the same.

##### A decision tree is different
A tree can only ask about **one column at a time**:

- Original table: "Age > 60?" → one question is enough.
- Mixed table: no question on c1 or c2 alone can replace it. The tree must ask many questions and is still only approximate.

A tree **is affected** by rotation, so it **has** rotational variance.

##### Why is "unaffected" a weakness?
It sounds like a strength, but the price is that a DNN **gains nothing from a table that is already clean**:

- The original table already provides a meaningful "Age" column.
- A DNN does not trust that column by default. It still has to **use data to find** which weighted sum of columns to take.
- The more useless columns, the more weights must learn to reach 0, so the more **samples are needed**.

##### One sentence to remember
> A **tree** reads the table column by column. A **DNN** mixes the columns from the start, so whether they arrived mixed makes no difference. That is P1.

#### 12. Example with tables only

**Original table**

| Patient | Age | Blood pressure | Suitable? |
|---|---|---|---|
| A | 70 | 110 | 0 |
| B | 50 | 150 | 1 |
| C | 65 | 150 | 0 |
| D | 40 | 110 | 1 |

**Rotated table** (c1 = Age + Blood pressure, c2 = Blood pressure − Age)

| Patient | c1 | c2 | Suitable? |
|---|---|---|---|
| A | 180 | 40 | 0 |
| B | 200 | 100 | 1 |
| C | 215 | 85 | 0 |
| D | 150 | 70 | 1 |

---

**Tree, one question allowed**

| Patient | Original: `Age ≤ 60?` | Rotated: `c1 ≤ 160?` | Answer |
|---|---|---|---|
| A | 0 ✅ | 0 ✅ | 0 |
| B | 1 ✅ | **0 ❌** | 1 |
| C | 0 ✅ | 0 ✅ | 0 |
| D | 1 ✅ | 1 ✅ | 1 |
| **Correct** | **4/4** | **3/4** | |

---

**DNN, allowed to add columns**

| Patient | Original: `Age` | Rotated: `(c1 − c2) / 2` | Prediction (≤ 60 → 1) |
|---|---|---|---|
| A | 70 | (180 − 40) / 2 = **70** | 0 ✅ |
| B | 50 | (200 − 100) / 2 = **50** | 1 ✅ |
| C | 65 | (215 − 85) / 2 = **65** | 0 ✅ |
| D | 40 | (150 − 70) / 2 = **40** | 1 ✅ |
| **Correct** | **4/4** | **4/4** | |

---

| Model | Original → Rotated | Conclusion |
|---|---|---|
| Tree | 4/4 → 3/4 | **Has** rotational variance |
| DNN | 4/4 → 4/4 | **Lacks** rotational variance (**P1**) |

#### 13. Why rotate

**Rotation is not required.** Running ExcelFormer needs none. We rotate only to **check** whether a model relies on the individual original columns.

**Why choose rotation as the check?** Because it **keeps the information** and only **removes the boundaries between columns**.

Patient A:

| Change to the table | A becomes | Can Age = 70 be recovered? |
|---|---|---|
| No change | Age 70, BP 110 | ✅ already there |
| Delete the Age column | BP 110 | ❌ information lost |
| **Rotate** | c1 = 180, c2 = 40 | ✅ (180 − 40) / 2 = 70 |

Since the information is complete, a drop in score **can only come from the columns being mixed**:

| Model | Original → Rotated | Inference |
|---|---|---|
| Tree | 4/4 → 3/4 | It had **relied on individual columns** |
| DNN | 4/4 → 4/4 | It **does not rely on individual columns** (P1) |

**Rotation = a test, not a step of the method.**

#### 14. Why is it called rotation (picture)

Because **mixing columns this way really is a rotation when drawn**. Treat each patient as **a point** and each column as **an axis**.

**Original table:** the boundary `Age = 60` is a **vertical** line.

```
BP
150 |          B=1       |    C=0
    |                    |
110 |D=1                 |         A=0
    +--------------------+------------- Age
                         60
```

**After switching to c1, c2:** the same 4 people, but the boundary is **tilted 45°**.

```
c2
100 |                        B=1     /
 85 |                          /   C=0
 70 |    D=1             /
 55 |              /
 40 |        /       A=0
    +------------------------------------ c1
```

(The two pictures use different scales. The c1, c2 formulas are a 45° rotation with a √2 enlargement.)

| | Tree (only **vertical** or **horizontal** lines) | DNN (can draw **slanted** lines) |
|---|---|---|
| Vertical boundary | One cut | Can do it |
| Slanted boundary | Must cut a **staircase** | **Still can** |

So:

- **Rotation** = turning a straight boundary into a slanted one.
- A tree **is affected**.
- A DNN **is unaffected**, because slanted or vertical is all the same to it (**P1**).
- Tabular boundaries usually follow **individual columns** (like `Age = 60`), so trees have the advantage.

#### 15. Pass / fail example

##### Example: pass or fail

True rule: **Math ≥ 5 means pass** (Literature has no effect).

**1. Original table**

| Student | Math | Literature | Result |
|---|---|---|---|
| An | 3 | 5 | Fail |
| Binh | 6 | 9 | Pass |
| Chi | 4 | 9 | Fail |
| Dung | 7 | 6 | Pass |

Asking **"Math ≥ 5?"** → **4/4** correct.

**2. Rotate (mix the two columns)**

| Student | c1 = Math + Lit | c2 = Lit − Math | Result |
|---|---|---|---|
| An | 8 | 2 | Fail |
| Binh | 15 | 3 | Pass |
| **Chi** | **13** | 5 | **Fail** |
| **Dung** | **13** | −1 | **Pass** |

**3. Decision tree** (each question uses one column)

Asking **"c1 ≥ 14?"**:

| Student | c1 | Tree predicts | Correct? |
|---|---|---|---|
| An | 8 | Fail | ✅ |
| Binh | 15 | Pass | ✅ |
| Chi | 13 | Fail | ✅ |
| Dung | 13 | Fail | ❌ |

Chi and Dung have **the same c1 = 13** but different results, so one question on c1 cannot separate them → **3/4**.

**4. DNN** (may add and subtract columns)

| Student | (c1 − c2) / 2 | DNN predicts (≥ 5 is pass) | Correct? |
|---|---|---|---|
| An | (8 − 2) / 2 = 3 | Fail | ✅ |
| Binh | (15 − 3) / 2 = 6 | Pass | ✅ |
| Chi | (13 − 5) / 2 = 4 | Fail | ✅ |
| Dung | (13 + 1) / 2 = 7 | Pass | ✅ |

→ **4/4**

**5. Conclusion**

| Model | Before → after rotation | |
|---|---|---|
| Tree | 4/4 → **3/4** | Relies on the "Math" column |
| DNN | 4/4 → **4/4** | Does not need "Math" intact (**P1**) |

#### 16. What is rotation for

**To serve as evidence. Nothing else.**

Rotation does **not** make the model predict better and is **not** part of ExcelFormer.

##### Like a car crash test
Nobody drives a car into a wall to get somewhere; they do it to **prove the car is safe**. The authors do not rotate tables to predict; they do it to **prove their model exploits individual columns**.

##### What do the authors need to prove?
1. They say: "DNNs do not exploit individual columns (P1)."
2. They say: "We add SPA to fix it."
3. The reader asks: **"How do we know it is really fixed?"**
4. They answer with **rotation**: mix the columns and see how much the score drops. **A bigger drop = more reliance on the original columns before.**

##### Their result (Figure 5a, estimated from the chart)

| Model | Original | Rotated | Drop |
|---|---|---|---|
| FT-Transformer (no SPA) | ~0.84 | ~0.80 | ~0.04 |
| ExcelFormer (with SPA, no augmentation) | ~0.86 | ~0.79 | **~0.07** |

ExcelFormer drops more, so the authors conclude that **it exploits individual columns more**.

##### If the examiner asks "what is rotation for?"
> "It is only a verification experiment. The authors mix the columns to see whether the model really relies on individual columns. In normal use nothing is rotated."

#### 17. The four ideas in the P1 paragraph

##### P1: DNNs lack rotational variance
The P1 paragraph in the paper has 4 ideas, in this order:

| # | The paper says | Example |
|---|---|---|
| 1 | Each column has its **own meaning** | "Math" differs from "Literature" and from "ID" |
| 2 | So **rotationally variant** algorithms (such as decision trees) learn tables more efficiently | A tree asks directly "Math ≥ 5?" |
| 3 | DNNs are **rotationally invariant**, so they need more samples the more useless columns there are | Add 100 columns like "ID" and a DNN needs more students to learn |
| 4 | Users often put **useless columns** into tables | ID, pen colour, seat |

##### Chain of reasoning
**Each column has meaning** → **a DNN mixes columns and does not exploit that** → **useless columns easily disturb it** → **it needs more data**

##### Example for idea 3
A table has a **Math** column and 3 useless columns. True rule: Math ≥ 5 means pass.

A DNN computes: `w1×Math + w2×ID + w3×Pen colour + w4×Seat`

| | w1 | w2 | w3 | w4 |
|---|---|---|---|---|
| Needed | 1 | 0 | 0 | 0 |
| Possible with little data (assumed) | 0.7 | 0.2 | −0.1 | 0.3 |

The more useless columns, the more weights must go to **0**, so the more samples are needed.

##### Say it in 20 seconds
> "Each column in a table has its own meaning. A decision tree examines columns one by one, so it can exploit that. A neural network mixes the columns, so useless columns easily disturb it and it needs more data. That is problem P1."

**Suggested fix for slide 7:** state fully that the number of samples needed, **in the worst case**, grows **at least** linearly with the number of useless columns.

#### 18. Does a DNN also compute with useless columns

**Yes, roughly.** A DNN puts **every column** into the computation, useless ones included. Two more points matter.

**1. A DNN can still learn to ignore them**, by pushing their weights close to 0. For that it needs **enough data**.

An: Math = 3, ID = 100 → actually **fails** (pass when the computed score ≥ 5)

| Situation | Weights (Math; ID) | DNN computes | Result |
|---|---|---|---|
| Lots of data | 1; **0** | 1×3 + 0×100 = 3 | Fail ✅ |
| Little data (assumed) | 1; **0.05** | 1×3 + 0.05×100 = 8 | Pass ❌ |

*(In practice data is normalized so the gap is not this large; this is only to make it visible.)*

**2. The root of the problem is that a DNN does not examine columns separately by default.** Since it mixes them from the start, it must learn by itself what to discard. A decision tree picks columns one at a time, and an unhelpful column is usually **not picked**.

##### A standard line to say
> "P1: a DNN mixes all columns, including those unrelated to the output. It needs a lot of data to learn to ignore them, so with little data it is easily disturbed."

#### 19. Why not drop useless columns from the start

Good question. **An obviously useless column** (such as an ID number) **should be dropped**. But that is not always possible:

**1. We do not know in advance which columns are useless.** Tables have dozens or hundreds of columns with obscure names.

**2. A column can look useless alone yet be useful together with another.**

| Takes drug X | Takes drug Y | Side effect? |
|---|---|---|
| No | No | No |
| No | Yes | **Yes** |
| Yes | No | **Yes** |
| Yes | Yes | No |

- Looking only at X: half yes, half no → **looks useless**.
- Looking only at Y: the same.
- Looking at **both**: 100% correct (side effect when they differ).

Dropping each column because it "looks useless" would lose the answer.

**3. "Less informative" does not mean "uninformative".** A weak column may still help in some cases, and the removal threshold is one more thing to choose.

##### ExcelFormer takes a middle path

| Approach | What it does | Risk |
|---|---|---|
| Remove entirely | Delete columns before training | Wrong removals, lost information |
| Ordinary DNN | Let all columns mix freely | Easily disturbed |
| **SPA** | **Keep the column**, but stop weak columns sending to stronger ones | Still depends on measuring importance correctly |

**Note for Q&A:** I did not find a comparison in the paper with **filtering columns beforehand**. Your group could try it in the demo: XGBoost, MLP or ExcelFormer, **with and without column filtering**. This would also count as an "experiment beyond the reference" for item 4.4.

#### 20. One sentence explaining P1

> **P1:** Each table column has its own meaning, but a DNN mixes columns instead of exploiting that (rotational invariance), so it is easily disturbed by uninformative columns, and the more of them there are, the more data it needs to learn correctly.

#### 21. How does a DNN mix columns

**A DNN mixes columns by adding them all together, each multiplied by a weight.**

An has Math = 3, Literature = 5, ID = 2 *(scores and weights are made up)*.

##### First layer of an MLP

| Neuron | Math | Lit | ID | Sum | After ReLU |
|---|---|---|---|---|---|
| h1 | 0.5×3 | + 0.3×5 | + 0.2×2 | **3.4** | 3.4 |
| h2 | 0.1×3 | − 0.4×5 | + 0.6×2 | **−0.5** | 0 |

```
Math ─┬──► h1 ──┐
      │ ╲╱      │
Lit  ─┼─╱╲──────┼──► result
      │╱  ╲     │
ID   ─┴──► h2 ──┘
```

Later layers see only **h1, h2**, no longer Math, Literature or ID separately.

##### Consequence: change only ID from 2 to 12

| | ID = 2 | ID = 12 |
|---|---|---|
| h1 | 3.4 | **5.4** |
| h2 | 0 | **5.5** |

Math and Literature are unchanged, yet both h1 and h2 change because **the useless column has seeped in**.

A decision tree asks `Math ≥ 5?`, so changing ID has **no effect at all**.

##### In Transformers (FT-Transformer, ExcelFormer)
Each column is first encoded **separately**, then mixed in the **attention** step:

`new Math = 0.6×Math + 0.3×Lit + 0.1×ID`

**SPA** sets the weight of ID in this row to **0** if ID is measured as less important than Math.

#### 22. What if a column is text

**Text must be turned into numbers first**, because a DNN can only compute with numbers. ExcelFormer uses the **CatBoost Encoder** (Section 3.3).

**Idea:** replace each text value with the **pass rate** of its group.

##### Example: a "School" column (A, B)
Overall pass rate = 0.5 *(made-up data)*

###### During training: look only at the rows **above**
`value = (passes from the same school above + 0.5) / (students from the same school above + 1)`

| Student | School | Result | Computation | Replacement value |
|---|---|---|---|---|
| An | A | Fail (0) | (0 + 0.5) / (0 + 1) | **0.50** |
| Binh | B | Pass (1) | (0 + 0.5) / (0 + 1) | **0.50** |
| Chi | A | Fail (0) | (0 + 0.5) / (1 + 1) | **0.25** |
| Dung | B | Pass (1) | (1 + 0.5) / (1 + 1) | **0.75** |

A row's own result is not used, to avoid **leaking the answer**.

###### When predicting a new student: use the whole training set

| School | Computation | Replacement value |
|---|---|---|
| A | (0 + 0.5) / (2 + 1) | **0.17** |
| B | (2 + 0.5) / (2 + 1) | **0.83** |
| C (unseen) | use the overall rate | **0.50** |

##### Why not set A = 1, B = 2, C = 3?
The model would wrongly assume **C > B > A**, although school names have no order.

##### Afterwards
The "School" column is now numeric, so it is **mixed like any other column**:

`h1 = 0.5×Math + 0.3×Lit + 0.2×School`

**Note:** this is for **categorical** columns (sex, school, province). For **long text** such as written comments, the paper gives no method.

#### 23. How does a DNN know to turn text into numbers

**A DNN does not know by itself.** There must be a **text-to-number step placed before** the DNN, chosen by the programmer.

```
"School = A"  ──►  [ Encoder ]       ──►  0.17      ──►  [ DNN ]  ──► result
    (text)         (separate step)        (number)       (sees numbers only)
```

The DNN **does not know** that 0.17 was once the text "A".

##### Where does the encoder get the number?

**Method 1: One-hot** (a fixed rule, one 0/1 column per value)

| School | is A? | is B? | is C? |
|---|---|---|---|
| A | 1 | 0 | 0 |
| B | 0 | 1 | 0 |
| C | 0 | 0 | 1 |

**Method 2: CatBoost Encoder** (computed from pass rates, **used by ExcelFormer**)

| School | Value |
|---|---|
| A | 0.17 |
| B | 0.83 |

**Method 3: Embedding layer** (the network **learns** the numbers)

| School | Initially (random) | After training (assumed) |
|---|---|---|
| A | [0.4, −0.2] | [−0.9, 0.1] |
| B | [0.1, 0.7] | [0.8, 0.3] |

The program looks up the table: on seeing "A" it takes row A. The network only adjusts **the numbers** in the table to reduce errors.

##### In ExcelFormer

```
text "A" ─► CatBoost Encoder ─► 0.17 ─► embedding layer ─► vector ─► SPA, GLU
```

##### A one-line answer
> "A neural network computes only on numbers. Turning text into numbers is done by preprocessing; ExcelFormer uses the CatBoost Encoder."
---

### D. P2 and Figure 1

#### 24. P2: DNNs need a lot of data

##### P2: DNNs need a lot of data
**A DNN can learn very many different rules**, so with few samples it easily picks the wrong one.

##### Example
True rule: **Math ≥ 5 means pass** (the model does not know it in advance).

**The training set has only 4 students:**

| Student | Math | ID | Result |
|---|---|---|---|
| An | 3 | 100 | Fail |
| Binh | 6 | 201 | Pass |
| Chi | 4 | 102 | Fail |
| Dung | 7 | 203 | Pass |

**Two rules both score 4/4:**

- Rule 1: pass if `Math ≥ 5`
- Rule 2: pass if `ID is odd`

**A new student:** Ha, Math = 8, ID = 104, actually **passes**.

| Rule | Prediction | |
|---|---|---|
| Math ≥ 5 | Pass | ✅ |
| ID is odd | Fail | ❌ |

**Add Ha to the training set** and rule 2 is eliminated. The more data, the fewer wrong rules "survive".

##### The paper's term
**Hypothesis space** = the set of all rules a model can learn. A DNN's space is **large**, so it needs **a lot of data** to choose correctly.

##### Evidence: Figure 1
The authors train with 1% to 100% of the data on 3 large datasets:

| Amount of data | Trend |
|---|---|
| Little | GBDT (XGBoost, CatBoost) is usually **better** |
| A lot | DNNs usually **catch up or overtake** |

##### Solution
**Create more samples** by mixing two samples: **Hid-Mix** and **Feat-Mix**.

##### One sentence to say
> "P2: a DNN can learn very many rules, so it needs a lot of data to choose correctly; with little data it usually loses to tree models."

#### 25. What Figure 1 shows

##### What does Figure 1 tell us?
**How much each model improves as the amount of training data changes.** It is the evidence for **P2**.

##### How to read it

| Element | Meaning |
|---|---|
| **3 plots** | 3 datasets; the number in brackets is the training sample count at 100% |
| **Horizontal axis** | Percentage of the training set used (1% → 100%) |
| **Vertical axis** | AUC, −RMSE, Accuracy: **higher is better** |
| **Light blue, dark blue** | GBDT: XGBoost, CatBoost |
| **Orange, pink, red** | DNN: MLP, SAINT, FT-Transformer |

##### Results *(numbers estimated from the figure)*

| Dataset | Best with **1%** | Best with **100%** |
|---|---|---|
| higgs-small (63K), AUC | **CatBoost** ~70.8 | **FT-Transformer** ~80.5 |
| segmm-gpu (155K), −RMSE | **XGBoost** ~−0.023 | **SAINT** ~−0.016 |
| jannis (54K), Accuracy | **XGBoost** ~62.8 | **FT-Transformer** ~73.3 |

**With little data a GBDT leads; with enough data a DNN leads.**

##### Clearest example: SAINT on segmm-gpu

| Data | SAINT | XGBoost | SAINT's position |
|---|---|---|---|
| 1% | ~−0.066 | ~−0.023 | **Worst** |
| 20% | overtakes XGBoost | | Takes the lead |
| 100% | ~−0.016 | ~−0.018 | **Best** |

##### Be careful when presenting
- **The axes are not evenly spaced.** On higgs-small the 79–81 range is magnified about 3 times relative to 71–79, so gaps at the top look larger than they are.
- **Not every DNN wins with enough data.** On segmm-gpu at 100%, XGBoost is still level with or slightly above FT-Transformer.
- **With little data the gap is not always large.** FT-Transformer is quite close to the GBDTs on higgs-small and jannis.
- Only **3 datasets**, **no standard deviations** drawn, and **no ExcelFormer**.

##### One sentence to say
> "Figure 1 shows that with little data tree models are usually better; as data increases neural networks improve quickly and can overtake them. So the data shortage problem, P2, must be solved."

#### 26. What is the legend

**Almost right.** The **legend** is the **key** telling which model each line colour stands for. All 5 are models **other than ExcelFormer**, but **not all of them are neural networks**.

| Colour | Model | Type | Neural network? |
|---|---|---|---|
| Light blue | XGBoost | Boosted decision trees (GBDT) | ❌ |
| Dark blue | CatBoost | Boosted decision trees (GBDT) | ❌ |
| Orange | MLP | Basic DNN with fully connected layers | ✅ |
| Pink | SAINT | Transformer-style DNN: attention across columns and rows | ✅ |
| Red | FT-Transformer | Transformer-style DNN: attention across columns | ✅ |

**Memory aid:** **blue** shades are **trees**, **warm** shades (orange, pink, red) are **neural networks**.

#### 27. Horizontal and vertical axes

**It is the other way round**, and the vertical axis is not confidence.

| Axis | Meaning |
|---|---|
| **Horizontal** (→) | **Percentage of the training set** used for training |
| **Vertical** (↑) | **Performance score**: how well the model predicts on test data |

```
Score (higher is better)
  ↑
  │                    ●────────●
  │           ●───────
  │      ●───
  │   ●
  └───┴──┴───┴─────────┴────────┴──→  % training data
      1% 5% 10%  ...  50%     100%
```

##### Reading one point
**jannis** plot, XGBoost line, at **1%**:

- **Horizontal = 1%:** trained on about **540 samples** (1% of 54K).
- **Vertical ≈ 62.8:** about **63 of every 100 test samples** predicted correctly.

##### Each plot's vertical axis has its own metric

| Dataset | Metric | Plain meaning |
|---|---|---|
| higgs-small | **AUC** | Pick one positive and one negative sample at random: the chance the model scores the positive higher |
| segmm-gpu | **−RMSE** | Error when predicting a number, with a minus sign, so closer to 0 is better |
| jannis | **Accuracy** | Share of correct predictions |

#### 28. What the three plots show

**DNNs need more data than tree models (P2).**

```
Score
  ↑                                 ╭── DNN (pulls ahead)
  │              ╭──────────────────┴── Tree
  │        ╭────╱
  │  Tree ─╯   ╱
  │           ╱
  │  DNN ────╯
  └──────────────────────────────────→  Training data
     little                       a lot
```

*(A sketch of the general trend, not real numbers.)*

##### Three takeaways
1. **More data** makes every model **better**.
2. **Little data** (1%): a **tree** leads in all 3 plots.
3. **Enough data** (100%): a **DNN** leads in all 3 plots.

##### Why three plots?
To show the trend **repeats on three kinds of task**:

| Plot | Task type | Leader: 1% → 100% |
|---|---|---|
| higgs-small | Binary classification | CatBoost → FT-Transformer |
| segmm-gpu | Regression | XGBoost → SAINT |
| jannis | Multi-class classification | XGBoost → FT-Transformer |

**Note:** this is the trend of the **leading** model; not every DNN beats the trees. For example, MLP on jannis at 100% still does not overtake XGBoost.

##### One sentence to say
> "All three plots show that with little data tree models are better, and the more data there is, the more neural networks pull ahead. That is why the authors propose creating more data with Hid-Mix and Feat-Mix."

#### 29. Are the three plots three different problems

**No.** All 3 plots are about **a single problem: P2**. They are just **3 different datasets** proving the same thing.

| Plot | ❌ Not | ✅ Actually |
|---|---|---|
| higgs-small | P1 | **P2** on binary classification |
| segmm-gpu | P2 | **P2** on regression |
| jannis | P3 | **P2** on multi-class classification |

It is like testing a drug on **3 patients**: 3 results, but answering **one question**.

##### So where are P1 and P3?

| Problem | Illustrating figure |
|---|---|
| **P1:** lack of rotational variance | **Figure 5** (Appendix B) |
| **P2:** large data demand | **Figure 1** |
| **P3:** over-smooth solution | **Figure 3** (jagged boundaries on Higgs) |

#### 30. Reading the plot in detail

##### Read in 6 steps, using **jannis** as the sample

###### Step 1: Read the title
`jannis (54K)` = dataset jannis; at **100%** there are about **54,000 training samples**.

###### Step 2: Read the horizontal axis (amount of data)

| Tick | 1% | 5% | 10% | 20% | 50% | 100% |
|---|---|---|---|---|---|---|
| Samples (approx.) | 540 | 2,700 | 5,400 | 10,700 | 27,000 | 54,000 |

###### Step 3: Read the vertical axis (score)
`Acc.` = share of correct predictions (%). **Higher is better.**

The ticks 62, 64, 71, 74 are **not evenly spaced**: 62→64 is stretched about **twice** as much as 64→71.

###### Step 4: Read the legend
Blue = trees (XGBoost, CatBoost). Orange, pink, red = neural networks (MLP, SAINT, FT-Transformer).

###### Step 5: Trace each line from left to right
*(Numbers estimated from the figure)*

| Data | XGBoost | FT-Transformer | Which is higher? |
|---|---|---|---|
| 1% | 62.8 | 62.4 | XGBoost (+0.4) |
| 5% | 66.6 | 65.1 | XGBoost (+1.5) |
| 10% | 68.4 | 67.9 | XGBoost (+0.5) |
| 20% | 70.2 | 70.3 | Almost equal |
| 50% | 71.6 | 71.9 | FT-Transformer (+0.3) |
| 100% | 72.6 | 73.3 | FT-Transformer (+0.7) |

###### Step 6: Compare in 3 ways

| View | Question | On jannis |
|---|---|---|
| **Vertical** (same %) | Which line is on top? | XGBoost at 1%, FT-Transformer at 100% |
| **Slope** | How much does more data help? | Steep before 20%, then flattening |
| **Crossing** | When does the lead change? | Around **20%** |

##### Applying this to the other two plots

| | higgs-small | segmm-gpu |
|---|---|---|
| Vertical axis | AUC | −RMSE (**negative**: −0.016 beats −0.066) |
| Leader at 1% | CatBoost | XGBoost |
| Leader at 100% | FT-Transformer | SAINT |

##### Note
The gaps on jannis are **fairly small** (under 2 points at the ticks in the table), and the figure has **no standard deviations**, so do not say the DNN "wins overwhelmingly".

##### What to say while pointing at the figure
> "The horizontal axis is the share of training data, the vertical axis is accuracy. On the left, with little data, the XGBoost line is on top. Around 20% the two lines meet. Towards the right, FT-Transformer overtakes."

#### 31. P2 and "reliability"

**Yes**, but two things must be explicit: it is the **DNN**, and it is **compared with tree models**.

| Phrasing | Assessment |
|---|---|
| "P2 means lots of data is needed for high reliability" | Missing the subject, since every model improves with more data |
| "P2 means **DNNs** need **more data** to reach **good, stable performance**; with little data they usually **lose to tree models**" | ✅ Complete |

##### About "reliability"
The original says *robust performances*, meaning **good and stable performance**. It is **not** the confidence or probability a model outputs.

Figure 1 shows only **performance scores** (AUC, −RMSE, Accuracy) and **does not measure stability** because there are no standard deviations. When pointing at the figure, say **"performance"**.

##### Example on jannis *(estimated from the figure)*

| Data | XGBoost (tree) | FT-Transformer (DNN) |
|---|---|---|
| 5% | **66.6** | 65.1 |
| 100% | 72.6 | **73.3** |

##### Standard line
> "P2: DNNs need a lot of training data to perform well; with little data they usually trail tree models."

---

### E. P3: Over-smooth solution

#### 32. What is P3

##### P3: Over-smooth solution
**A DNN favours prediction curves that change gradually**, while tabular data often **jumps abruptly** at a threshold.

##### Example
True rule: the therapy suits only people **aged 18 to 60**.

**Reality (a decision tree captures it):**

```
 1 |            ┌────────────┐
   |            │            │
 0 |────────────┘            └──────────
   +------------18-----------60-------- Age
```

**An over-smooth DNN:**

```
 1 |                .------.
   |            .-'          '-.
 0 |___....---'                  '---..
   +------------18-----------60-------- Age
```

**Consequence** *(made-up probabilities, ≥ 0.5 means suitable)*:

| Age | Answer | Tree | Over-smooth DNN | DNN predicts |
|---|---|---|---|---|
| 17 | 0 | 0 ✅ | 0.55 | 1 ❌ |
| 19 | 1 | 1 ✅ | 0.64 | 1 ✅ |
| 59 | 1 | 1 ✅ | 0.62 | 1 ✅ |
| 61 | 0 | 0 ✅ | 0.53 | 1 ❌ |

The DNN is wrong **near the boundary**.

**Note:** a DNN **can** learn jagged curves with enough data, but it **tends** to smooth them.

##### In the paper
**Figure 3:** on the Higgs dataset the boundary between the two classes is very **jagged** and interleaved.

##### Solution: GLU
Replace the feedforward network with a **GLU**: `z' = tanh(a) × b`

The two branches are **multiplied**, helping the model fit irregular boundaries better. In the ablation table (Table 4), adding GLU improves the rank from **4.31 to 3.71** (lower is better).

##### All three together

| | Problem | Solution |
|---|---|---|
| **P1** | Mixes columns, easily disturbed by useless ones | SPA (with interaction-attenuated initialization) |
| **P2** | Needs lots of data | Hid-Mix, Feat-Mix |
| **P3** | Over-smooth predictions | GLU |

##### One sentence to say
> "P3: DNNs tend to predict gradual changes, so they struggle to capture the abrupt and irregular boundaries of tabular data."

---

### F. Section 2: Related work

#### 33. Explaining Section 2

**Section 2 of the paper is Related Work**, meaning **what others have done and what is still missing**.

##### 2.1 Tabular data prediction

| Research direction | Idea | What is missing |
|---|---|---|
| **GBDT** (XGBoost) | Boosted trees | Still preferred, especially on small tables |
| **New network modules** | Handle interactions between different kinds of columns | Have not surpassed GBDT |
| **Tree emulation** (TabNet, NODE) | A DNN follows "decision paths" | Have not surpassed GBDT |
| **Conventional methods, regularization** | Wide & Deep, DeepFM, TANGOS | Have not surpassed GBDT |
| **Feature representation** | Embeddings, discretizing numerical columns | Have not surpassed GBDT |
| **Self-supervision, pretraining** (XTab) | Pretrain on many tables | Hard to transfer across domains; XTab improves little |
| **TabPFN** | Pretrained for small tables | Good at small-table classification; less efficient on large tables and regression |

→ **Conclusion:** DNNs still trail GBDTs, especially on **small tables**.

##### 2.2 Mixup and other data augmentations

**Mixup:** averages two samples.

| Sample | Age | Therapy suitable? |
|---|---|---|
| Elderly man | 70 | No |
| Young boy | 10 | No |
| **Mixed sample** | (70 + 10) / 2 = **40** | **No** (mixed label), but in reality possibly **Yes** ❌ |

| Method | How | Problem |
|---|---|---|
| **Mixup** | Averages inputs | Makes the model over-smooth |
| **ManifoldMix** | Mixes in hidden layers | Similar to Mixup |
| **CutMix** | Cuts and pastes a part (SAINT uses it for tables) | Heavily affected by useless columns |
| **SaliencyMix, PuzzleMix...** | Cut and paste image regions | Not directly applicable to tables |
| **Kadra et al.** | Tried several augmentations for MLPs | Effective on few datasets, costly to try |

→ So the authors propose **Hid-Mix** and **Feat-Mix**.

##### One sentence to say
> "Many directions have improved DNNs for tabular data but they still struggle to beat tree models, especially with little data; and mixing methods from computer vision do not suit tables."

#### 34. What kind of methods are those in 2.2

**Neither metrics nor preprocessing.** They are **data augmentation**: **creating new training samples** from existing ones.

| Kind | What it does | When used | Examples in the paper |
|---|---|---|---|
| **Preprocessing** | Changes the **form** of data, adds no samples | Training and testing | CatBoost Encoder, quantile transform |
| **Data augmentation** | **Adds** new samples | Training **only** | Mixup, CutMix, Feat-Mix, Hid-Mix |
| **Metric** | **Scores** the model | Evaluation | AUC, Accuracy, nRMSE |

##### Place in the pipeline

```
Original table ─► [Preprocessing] ─► [Data augmentation] ─► [Model] ─► [Metric]
                                       (training only)                   (scoring)
```

*(ManifoldMix and Hid-Mix mix **inside** the model, after the data has passed through some layers.)*

##### Example
| | Sample 1 | Sample 2 | New sample (50/50) |
|---|---|---|---|
| Math | 4 | 8 | 6 |
| Label (pass) | 0 | 1 | 0.5 |

From **2** samples we get a **3rd** one (this is Mixup).

**Link:** these methods address **P2** (lack of data).

#### 35. How each method augments data

Using **the same two samples** for comparison, mixed **50/50** *(made-up numbers)*:

| Sample | Math | Lit | ID | Seat | Pass |
|---|---|---|---|---|---|
| **A** | 4 | 8 | 100 | 2 | 0 |
| **B** | 8 | 6 | 200 | 6 | 1 |

##### 1. Mixup: **average** every column
| Math | Lit | ID | Seat | Label |
|---|---|---|---|---|
| 6 | 7 | 150 | 4 | **0.5** |

##### 2. ManifoldMix: average **in a hidden layer**
| A (hidden) | B (hidden) | Mixed sample | Label |
|---|---|---|---|
| [0.2, 0.8] | [0.6, 0.4] | [0.4, 0.6] | **0.5** |

##### 3. CutMix: **swap whole columns**
Take *Math, ID* from A and the rest from B:

| Math | Lit | ID | Seat | Label |
|---|---|---|---|---|
| **4** | 6 | **100** | 6 | 2/4 columns from A → **0.5** |

##### 4. Feat-Mix (proposed): swap columns, **counting importance**
Importance: Math 0.6; Lit 0.3; ID 0.05; Seat 0.05

| Math | Lit | ID | Seat | Label |
|---|---|---|---|---|
| **4** | 6 | **100** | 6 | A contributes 0.65 → 0.65×0 + 0.35×1 = **0.35** |

##### 5. Hid-Mix (proposed): **swap embedding dimensions**
Vector of the Math column:

| A | B | Mixed sample | Label |
|---|---|---|---|
| [**0.2**, 0.8, **0.5**, 0.1] | [0.9, **0.3**, 0.7, **0.6**] | [0.2, 0.3, 0.5, 0.6] | **0.5** |

Unlike ManifoldMix, it **swaps** individual numbers instead of averaging.

##### 6. Variants for **images**
*(The paper only mentions them as a group; the mechanisms are general knowledge.)*

| Method | How the image patch to paste is chosen |
|---|---|
| AttentiveMix | The region a network attends to most |
| SaliencyMix | The most salient region |
| ResizeMix | Shrink a whole image and paste it onto the other |
| PuzzleMix | Optimize placement by saliency and local statistics |

Tables have no neighbouring "image regions", so these are **not directly applicable**.

##### 7. Kadra et al.
Not a new mixing method but **trying and selecting combinations** of many existing techniques for MLPs.

##### Summary

| Method | Where it mixes | How |
|---|---|---|
| Mixup | Input | Average |
| ManifoldMix | Hidden layer | Average |
| CutMix | Input | Swap columns |
| **Feat-Mix** | Input | Swap columns, label by importance |
| **Hid-Mix** | Embedding | Swap dimensions |

---

### G. Section 3: ExcelFormer

#### 36. Section 3 and 3.1

##### Section 3: ExcelFormer overview (Figure 2)

```
Table ─► Preprocessing ─► Embedding ─► [ SPA ─► GLU ] × L ─► Prediction head ─► p
         (to numbers)     (each column    (repeated, L = 3)
                           becomes a vector)
```

| Component | Role | Solves |
|---|---|---|
| Embedding | Each column becomes a vector (*token*) | |
| **SPA** | Lets columns exchange information **under control** | P1 |
| **GLU** | Transforms each vector | P3 |
| Prediction head | Produces the result | |

##### Section 3.1: Solving P1
**Problem:** a less informative column contributes little, yet the model spends extra samples learning to ignore it. There are **2 solutions**.

##### A. SPA
`z' = softmax( ((z·Wq)(z·Wk)ᵀ ⊕ M) / √d ) (z·Wv)`

| Symbol | Meaning |
|---|---|
| `z` | Matrix of vectors: *f* columns × *d* dimensions |
| `Wq, Wk, Wv` | **Learned** weight matrices |
| `M` | **Fixed** mask: `−∞` (−10⁵ in the implementation) if I(receiver) > I(sender), otherwise `0` |
| `I(·)` | Importance, measured by mutual information |

**Example** *(made-up numbers)*: Math (0.6) > Lit (0.3) > ID (0.05)

| Receiver | Attention scores (Math, Lit, ID) | After mask | After softmax |
|---|---|---|---|
| Math | 0, 1, 2 | 0, −∞, −∞ | **1, 0, 0** |
| Lit | 1, 1, 2 | 1, 1, −∞ | **0.5, 0.5, 0** |
| ID | 1, 0, 0 | 1, 0, 0 | **0.58, 0.21, 0.21** |

With value vectors Math = [6, 0], Lit = [2, 4], ID = [10, 10]:

| Column | Output |
|---|---|
| Math | **[6, 0]** |
| Lit | 0.5×[6, 0] + 0.5×[2, 4] = **[4, 2]** |
| ID | **[6, 2.97]** |

By default there are **32 attention heads** (multi-head).

##### B. Interaction-attenuated initialization (IAI)
`Var(w) = γ · Var_prev(w)`, with **γ = 10⁻⁴**

SPA weights are made very small **at the start** (the He or Xavier variance times γ), with the mean still 0.

| | Weight standard deviation *(assumed)* |
|---|---|
| Usual initialization | 0.1 |
| IAI | 0.1 × √10⁻⁴ = **0.001** |

Because of the shortcut `output = x + F(x)`:

| Stage | F(x) (the SPA part) | Model |
|---|---|---|
| Early training | ≈ 0 | Each column is processed almost **separately** |
| Later | Grows **if the data shows it is useful** | Only needed interactions are switched on |

**Unlike ReZero and LayerScale:** those multiply the whole branch by a learned factor; IAI **shrinks each weight directly**.

##### One sentence to say
> "SPA stops less important columns from sending information to more important ones; IAI makes interaction between columns very weak at first and lets it grow only when the data needs it."

#### 37. What is SPA (simple example)

**SPA (Semi-Permeable Attention)** is attention that **lets information flow one way only**: from **more important** columns to **less important** ones.

- **Attention:** each column "looks at" other columns to gather information.
- **Semi-permeable:** some looking directions are blocked.

##### Example
Importance: **Math > Literature > ID**
Values: Math = 6, Literature = 9, ID = 100 (noise)

*(Simplified: in reality each column is a vector and the model learns the attention scores.)*

**Ordinary attention:** every column looks at every column; assume equal shares.

| Receiver | Math | Lit | ID | New value |
|---|---|---|---|---|
| Math | 1/3 | 1/3 | 1/3 | (6 + 9 + 100) / 3 = **38.3** |
| Lit | 1/3 | 1/3 | 1/3 | **38.3** |
| ID | 1/3 | 1/3 | 1/3 | **38.3** |

→ The ID ruins both Math and Literature.

**SPA:** a column may only look at columns **as important as or more important than** itself.

| Receiver | Math | Lit | ID | New value |
|---|---|---|---|---|
| Math | 1 | ❌ 0 | ❌ 0 | **6** |
| Lit | 1/2 | 1/2 | ❌ 0 | (6 + 9) / 2 = **7.5** |
| ID | 1/3 | 1/3 | 1/3 | **38.3** |

→ Math and Literature are **not** disturbed by the ID.

##### The formula in the paper
`z' = softmax((Q·Kᵀ + M) / √d) · V`

- `M = −∞` if the receiver is more important than the sender, so the weight becomes **0**.
- `M = 0` in all other cases: unchanged.
- Importance is measured by **mutual information** (how much a column tells about the label).

##### Link to P1
SPA makes the model **treat columns differently** instead of mixing them all alike. This lets it exploit each column's meaning.

#### 38. Why interaction-attenuated initialization (IAI) is needed

This is **method B: interaction-attenuated initialization (IAI)**.

##### Because SPA blocks only **one direction**
The other paths stay open, for example Math → Literature and Math → ID. **At the start** the weights are **random**, so these paths mix **haphazardly** before anyone knows whether they help.

##### Example: Literature column = 5
*(Made-up numbers; Literature receives from Math and itself.)*

`new Lit = Lit + F` (F is the mixed part from attention)

| At the very start | F | New Lit | Comment |
|---|---|---|---|
| SPA only | +3.2 (random) | **8.2** | Distorted from the start |
| SPA + **IAI** | +0.032 | **5.032** | Almost **unchanged** |

##### And afterwards?

| Interaction | Data shows | Weights |
|---|---|---|
| Math → Lit **useful** | Using it reduces errors | **Grow** |
| Math → ID **useless** | Using it does not help | Usually **stay small** |

Principle: **do not mix by default, mix only when needed.**

##### The two methods complement each other

| | SPA | IAI |
|---|---|---|
| Controls | **Which direction** may pass | **How strongly** at the start |
| Nature | Fixed throughout | Set only at the start, then learning continues |

##### Why not remove interaction entirely?
Because interaction between columns **is still necessary**. In the earlier drug X, Y example, **both** must be considered to predict.

##### Evidence: Table 4 (lower rank is better)

| Configuration | Rank |
|---|---|
| Baseline | 4.31 |
| + IAI | 3.87 |
| + SPA | 3.73 |
| **+ SPA + IAI** | **2.45** |

Using **both** is clearly better than either alone.

##### One sentence to say
> "SPA blocks only one direction, so IAI is added to make columns barely mix at the start; the model increases interaction only when the data shows it helps."

#### 39. 3.2: The GLU layer

##### 3.2: Solving P3 with a GLU layer

**Problem:** tabular data has irregular boundaries. The feedforward network (**FFN**) in a Transformer has **weaker non-linear fitting ability**, so the authors **replace the FFN with a GLU**.

##### Formulas

| | Formula |
|---|---|
| **Vanilla FFN** | `z' = Linear1( ReLU( Linear2(z) ) )` |
| **GLU** | `z' = tanh( Linear1(z) ) ⊙ Linear2(z)` |

- `⊙` is **element-wise multiplication**.
- Both have **2 fully connected layers**, so cost is similar.
- A standard GLU uses **sigmoid** (0 to 1); this paper uses **tanh** (−1 to 1) because it optimizes better.

##### Example: why can a GLU bend more?
One GLU unit *(made-up weights)*: `tanh(x − 5) × (x − 8)`

| x | tanh(x − 5) | x − 8 | Output | Sign |
|---|---|---|---|---|
| 3 | −0.96 | −5 | **4.82** | + |
| 6.5 | 0.91 | −1.5 | **−1.36** | − |
| 10 | 1.00 | 2 | **2.00** | + |

The output goes **+ → − → +**, changing sign **twice**.

An FFN with a **single** hidden neuron `w × ReLU(x − c) + b` only goes **one way**, changing sign at most **once**.

*(A wider FFN can also make this curve. The example only shows how flexible each unit is.)*

##### GLU is also used in the embedding layer
`zᵢ = tanh(fᵢ·Wᵢ,₁ + bᵢ,₁) ⊙ (fᵢ·Wᵢ,₂ + bᵢ,₂)`

Math column after normalization `f = 0.5`, turned into a 2-dimensional vector:

| Step | Dim 1 | Dim 2 |
|---|---|---|
| tanh branch: tanh([1, −0.5]) | 0.76 | −0.46 |
| Other branch | 3 | 1 |
| **Product** | **2.28** | **−0.46** |

Each column has **its own weights**.

##### Position in the model
```
Embedding (GLU) ─► [ SPA ─► GLU ] ─► [ SPA ─► GLU ] ─► [ SPA ─► GLU ] ─► Prediction
                    mix columns  transform each column
```

##### Evidence: Table 4 (lower rank is better)

| Configuration | Rank |
|---|---|
| Baseline | 4.31 |
| + GLU | **3.71** |
| + SPA + IAI | 2.45 |
| + SPA + IAI + GLU | **2.31** |

##### One sentence to say
> "The authors replace the feedforward network with a GLU, in which two linear branches are multiplied through a tanh, helping fit irregular boundaries better at almost the same cost."

#### 40. What the FFN does and why replace it with GLU

##### What does the FFN do?
After attention has **mixed across columns**, the FFN **transforms each column's vector**. This step **does not mix columns**.

```
              Attention (SPA)              FFN
Math  ─►  ┐                  ┌─► Math'  ─► FFN ─► Math''
Lit   ─►  ├─  exchange     ──┼─► Lit'   ─► FFN ─► Lit''
ID    ─►  ┘                  └─► ID'    ─► FFN ─► ID''
```

| Step | Analogy |
|---|---|
| Attention | **Asking each other** for information |
| FFN | Each one **thinks alone** about what was received |

##### Example with vector z = [2, −1]
*(Linear layers keep the numbers unchanged, to make it easy to see.)*

| | Computation | Result |
|---|---|---|
| **FFN** | ReLU([2, −1]) | **[2, 0]**: the negative number is **discarded** |
| **GLU** | tanh([2, −1]) ⊙ [2, −1] = [0.96, −0.76] ⊙ [2, −1] | **[1.93, 0.76]** |

##### Why replace it with GLU?

| Reason | Explanation |
|---|---|
| **Tabular data has irregular boundaries** (P3) | The model needs to bend more flexibly |
| **GLU is more strongly non-linear** | The two branches are **multiplied**: one controls whether the other passes strongly, weakly, or flips sign |
| **Similar cost** | Still 2 linear layers |
| **Better experimentally** | Table 4: rank **4.31 → 3.71** |

**Note for Q&A:** the paper gives **no theoretical proof** that GLU fits irregular boundaries better. The evidence is **experimental** (the ablation table). GLU is also **not** a new idea of the authors.

##### One sentence to say
> "The FFN processes each column's vector separately after attention. The authors replace it with a GLU because multiplying two branches makes the model more flexible, with better results at almost the same cost."

#### 41. 3.3: The rest of ExcelFormer

##### 3.3: The rest of ExcelFormer
It consists of **preprocessing** at the start and the **prediction head** at the end.

```
Table ─► [Preprocessing] ─► Embedding ─► (SPA + GLU) × 3 ─► [Prediction head] ─► p
          ▲ 3.3                                              ▲ 3.3
```

##### A. Preprocessing
Done similarly to earlier work (for example FT-Transformer).

| Column type | Processing |
|---|---|
| **Numerical** | **Quantile transformation** |
| **Categorical (text)** | **CatBoost Encoder** |

**Numerical column:** replace each value by its **rank position** *(illustrated on a 0 to 1 scale)*.

| Income (millions) | 5 | 6 | 7 | 8 | **100** |
|---|---|---|---|---|---|
| After transform | 0 | 0.25 | 0.5 | 0.75 | **1** |

→ The outlier **100** is no longer so far apart.

**Text column:**

| School | A | B |
|---|---|---|
| Replacement value | 0.17 | 0.83 |

##### B. Prediction head
Takes the output of the last block.

`p = φ( Linear_d( P-ReLU( Linear_f( z^(L) ) ) ) )`

| Step | What it does | Shape |
|---|---|---|
| `z^(L)` | One vector per column | f × d |
| `Linear_f` | **Fuses information across columns** | C × d |
| `P-ReLU` | Negative values are **multiplied by a learned factor** (not discarded) | C × d |
| `Linear_d` | **Compresses the vector dimension** | C |
| `φ` | Turns it into the result | C |

##### Example: 3 columns, 2-dimensional vectors, pass / fail (C = 1)
*(Made-up weights.)*

**Input:** Math = [2, 1], Lit = [1, −1], ID = [0, 3]

| Step | Computation | Result |
|---|---|---|
| 1. `Linear_f` | 1×Math + 0.5×Lit − 0.5×ID | [2.5, −1] |
| 2. `P-ReLU` (factor 0.25) | −1 × 0.25 | [2.5, −0.25] |
| 3. `Linear_d` | 1×2.5 + 2×(−0.25) − 1 | 1.0 |
| 4. `sigmoid` | sigmoid(1.0) | **0.73 → Pass** |

##### The φ function by task type

| Task | C | φ |
|---|---|---|
| Binary classification | 1 | sigmoid |
| Multi-class classification | Number of classes | softmax, e.g. scores [2, 1, 0] → [0.67, 0.24, 0.09] |
| Regression | 1 | sigmoid *(as stated in the paper)* |

**Note for Q&A:** sigmoid only outputs numbers from 0 to 1, so using it for **regression** is **unusual**, and the paper does not explain it.

##### One sentence to say
> "Before the model, numerical columns get a quantile transform and text columns are encoded with the CatBoost Encoder; at the end the prediction head fuses information across columns, compresses the vectors and outputs the result."

#### 42. 3.3 part A: each processing method

Part A has **2 processing methods**.

##### 1. Quantile transformation (for **numerical** columns)
**Idea:** care about **which position** a value holds, not how large it is.

**Income column (millions):** 7, 5, **100**, 6, 8

| Step | Action | Result |
|---|---|---|
| 1 | Sort | 5, 6, 7, 8, 100 |
| 2 | Rank from 0 | 0, 1, 2, 3, 4 |
| 3 | Divide by (sample count − 1) = 4 | 0, 0.25, 0.5, 0.75, 1 |

**Compared with ordinary scaling** `(x − 5) / 95`:

| Income | 5 | 6 | 7 | 8 | 100 |
|---|---|---|---|---|---|
| Ordinary scaling | 0 | 0.01 | 0.02 | 0.03 | 1 |
| **Quantile** | 0 | **0.25** | **0.5** | **0.75** | 1 |

→ Ordinary scaling **bunches** the first 4 people; quantile **spreads them evenly**.

**New values** (based on the training set):

| New value | Position | Result |
|---|---|---|
| 6.5 | Between 6 and 7 | **0.375** |
| 200 | Above the maximum | **1** |

*(Libraries can further map to a normal distribution, for example 0.25 → −0.67; 0.5 → 0; 0.75 → 0.67. The paper does not say which is chosen.)*

##### 2. CatBoost Encoder (for **text** columns)
**Idea:** replace each text value with the **mean label** of its group.

`value = (sum of the group's labels + global mean) / (group sample count + 1)`

**During training** only the rows **above** are counted (global mean = 0.5):

| Row | School | Pass | Computation | Value |
|---|---|---|---|---|
| 1 | A | 0 | (0 + 0.5) / 1 | 0.50 |
| 2 | B | 1 | (0 + 0.5) / 1 | 0.50 |
| 3 | A | 0 | (0 + 0.5) / 2 | 0.25 |
| 4 | B | 1 | (1 + 0.5) / 2 | 0.75 |

**At test time** the whole training set is used:

| School | Computation | Value |
|---|---|---|
| A | (0 + 0.5) / 3 | **0.17** |
| B | (2 + 0.5) / 3 | **0.83** |
| C (new) | global mean | **0.50** |

**Why only rows above?** Including the current row would make the number **contain that row's answer** (**label leakage**), and the model would learn by rote.

##### Comparison

| | Quantile | CatBoost Encoder |
|---|---|---|
| Columns | Numerical | Text |
| Based on | Rank | Mean label |
| Uses the answer? | ❌ | ✅ |
| Result | One number | One number |

##### One sentence to say
> "Numerical columns are converted by rank so outliers do not distort the data; text columns are replaced by each group's mean label, computed so the answer is not revealed."

---

### H. Section 4 to the appendices

#### 43. Detailed summary of the remaining parts

##### The rest of the paper: Section 4 → Appendices
*(Examples marked "made up" use invented numbers; numbers in result tables come from the paper.)*

###### Section 4: Solving P2 with data augmentation
**Reason:** Mixup forces the model to change **linearly** between two samples, contrary to the irregular boundaries of tables (Figure 3). The authors propose 2 other methods.

`λ` is drawn at random from a **Beta(α, α)** distribution.

###### Hid-Mix: swap **embedding dimensions**
`z_m = S_H ⊙ z₁ + (1 − S_H) ⊙ z₂`  `y_m = λ·y₁ + (1 − λ)·y₂`

**Example** (made up): d = 4, λ = 0.75, so take 3 dimensions from sample 1; y₁ = 0, y₂ = 1.

| | Dim 1 | Dim 2 | Dim 3 | Dim 4 | Label |
|---|---|---|---|---|---|
| Sample 1 | **0.2** | **0.8** | **0.5** | 0.1 | 0 |
| Sample 2 | 0.9 | 0.3 | 0.7 | **0.6** | 1 |
| New sample | 0.2 | 0.8 | 0.5 | 0.6 | **0.25** |

All columns swap at **the same dimension positions**. The authors argue it acts like **bagging**, helping reduce noise.

###### Feat-Mix: swap **columns**, label by **importance**
`x_m = s_F ⊙ x₁ + (1 − s_F) ⊙ x₂`  `y_m = Λ·y₁ + (1 − Λ)·y₂`
`Λ = total importance of columns taken from sample 1 / total importance of all columns`

**Example** (made up): λ = 0.5, take 2/4 columns from sample 1.

| | Math (0.6) | Lit (0.3) | ID (0.05) | Seat (0.05) | Label |
|---|---|---|---|---|---|
| Sample 1 | **4** | 8 | **100** | 2 | 0 |
| Sample 2 | 8 | **6** | 200 | **6** | 1 |
| New sample | 4 | 6 | 100 | 6 | Λ = 0.65 → **0.35** |

###### Section 5: Training and loss functions
- The two can be used successively (Feat-Mix → embedding → Hid-Mix), but on each dataset the authors **use only one**.

| Task | Loss | Example (made up) |
|---|---|---|
| Classification | Cross-entropy | Predict 0.73, label 1: −ln 0.73 = **0.31**. Mixed label 0.35: **0.96** |
| Regression | MSE | Predict 7.5, true 8: (−0.5)² = **0.25** |

###### Section 6: Experiments

###### 6.1 Setup

| Item | Value |
|---|---|
| Architecture | L = 3, d = 256, 32 attention heads, dropout 0.3 |
| Training | AdamW, learning rate 10⁻⁴, no weight decay, α = 0.5, early stopping (patience 32) |
| Data | **96** small tables (< 10,000 samples), **21** large tables (up to 581,835) |
| Split | 1,000 samples → **640** train, **160** validation, **200** test |
| Tuning | Optuna. **Mix Tuned:** augmentation only. **Fully Tuned:** everything |
| Compared | XGBoost, CatBoost, FTT, SAINT, MLP, DCN v2, AutoInt, TabPFN, TransTab, XTab |
| Metrics | AUC, ACC, nRMSE; summarized by **average rank** |

**Average rank example** (made up):

| Model | Dataset 1 | Dataset 2 | Average rank |
|---|---|---|---|
| A | 1 | 2 | **1.5** (best) |
| B | 2 | 1 | **1.5** |
| C | 3 | 3 | **3** |

###### 6.2 Main results *(lower rank is better)*

**Table 1: 96 small datasets**

| ExcelFormer setting | ExcelFormer | Tuned XGBoost |
|---|---|---|
| No augmentation (tuned) | 4.11 | 4.20 |
| Feat-Mix (default) | 3.91 | 4.21 |
| Hid-Mix (default) | 3.62 | 4.29 |
| **Mix Tuned** | **3.20** | 4.34 |
| Fully Tuned | 3.41 | 4.28 |

**Table 2: 21 large datasets**

| Model | Default | Tuned |
|---|---|---|
| XGBoost | 8.52 | 4.29 |
| CatBoost | 7.52 | 6.24 |
| FTT | 6.71 | 5.19 |
| ExcelFormer | Feat-Mix 6.62; Hid-Mix **4.76** | Mix 2.38; Fully **2.05** |

###### 6.3 Is it a "sure bet"? (Table 3)
Datasets are grouped by **task type, sample count, column count**.

| Group | Hid-Mix (default) | Best competitor |
|---|---|---|
| Classification | **3.88** | TabPFN 4.01 |
| Regression | 3.81 | **XGBoost 3.43** |
| 16 or more columns | **3.62** | CatBoost 4.17 |

**Mix Tuned leads every group**.

###### 6.4 Ablation (removing or adding parts)

**Table 4:** baseline 4.31 → IAI 3.87 → SPA 3.73 → GLU 3.71 → SPA+IAI 2.45 → **all 2.31**

**Table 5** (compared within the same architecture):

| Augmentation | On FT-Transformer | On ExcelFormer |
|---|---|---|
| None | 3.28 | 3.68 |
| Mixup | 3.80 | 3.46 |
| CutMix | 2.91 | 2.88 |
| Feat-Mix | 2.50 | 2.38 |
| **Hid-Mix** | **2.24** | **2.36** |

###### Section 7: Conclusions
SPA + IAI, GLU, Hid-Mix and Feat-Mix make up ExcelFormer, which the authors say **beats GBDTs and DNNs without needing tuning**.

###### Appendices

###### A. Is Feat-Mix better than CutMix? (Table 6, with noise columns added)

| Dataset (AUC) | CutMix: clean → noisy | Feat-Mix: clean → noisy |
|---|---|---|
| Diabetes | 0.822 → 0.809 | 0.837 → **0.834** |
| Campus | 0.972 → 0.938 | 0.980 → **0.969** |

Feat-Mix is higher and **drops less**.

###### B. Rotation test (Figure 5)
Trees drop the most; ExcelFormer drops **more than FTT**, meaning it relies more on individual columns.

###### C. Tuning spaces (Tables 8–10)
ExcelFormer is tuned for **50** iterations; the XGBoost and CatBoost spaces list **500**.

###### D. Time (Table 7, average over 5 datasets)

| XGBoost (tuned) | CatBoost (tuned) | ExcelFormer (default) |
|---|---|---|
| 790 seconds | 1,407 seconds | **96 seconds** |

###### E. How metrics are computed
- Column importance: `sklearn` mutual information.
- Normalized AUC: scores 0.80, 0.85, 0.90 → **0, 0.5, 1**.

###### F, G. Datasets and detailed results
Tables 11–13 describe 117 datasets; Tables 14–15 give per-dataset scores.

###### ⚠️ Points likely to be questioned

| Issue | Detail |
|---|---|
| "No tuning needed" | Large tables: default 4.76 **loses** to tuned XGBoost 4.29 |
| Still must choose Hid-Mix or Feat-Mix | This is also a tuning choice |
| Mixup "harmful" | Harmful on FTT, but on ExcelFormer **better than none** |
| Tuning iterations | Section 6.1 says 50 for small tables, Tables 9–10 say 500: **unclear** |
| 8–15 times faster | A ratio of averages; on higgs-small alone only about 2.7–4.5 times |
| Minor errors | "GRU" should be GLU; Figure 5 caption does not match the axis (20 and 15 seeds) |
| Data | There appear to be **duplicate** datasets among the 96 small ones |
