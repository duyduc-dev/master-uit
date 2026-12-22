---
name: paper-weak-points
description: Inconsistencies and overstated claims in the ExcelFormer paper, for remarks and Q&A
metadata:
  type: project
---

Found by Claude reading the English v4 on 2026-11-30. Per-dataset numbers in Table 14 were not checked one by one.

- SPA direction: the introduction says more informative features gather from less informative ones; Eq. 2 and Section 3.1 say the opposite. The deck's slide 9 follows Eq. 2.
- Large datasets (Table 2): tuned XGBoost (rank 4.29) beats default Hid-Mix (4.76); default Feat-Mix (6.62) trails all three tuned baselines. Choosing between the two mixes is itself tuning.
- Apparent duplicates among the 96 small datasets (inferred from names, shapes and similar scores): Audit Data twice, Estonia passenger list twice, three Pima diabetes variants.
- No-augmentation lead is small (Table 1): 4.11 vs 4.20 for XGBoost, std about 2.7.
- "GRU" should be GLU (Section 6.1); sigmoid is stated as the regression output activation (Section 3.3); Figure 5 and its caption disagree (AUC vs accuracy, 15 vs 20 seeds).

Related: [[course-project]].
