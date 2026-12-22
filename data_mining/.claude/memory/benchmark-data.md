---
name: benchmark-data
description: Format and verified facts about the authors' published datasets, including duplicates among the 96 small ones
metadata:
  type: reference
---

huggingface.co/datasets/jyansir/excelformer, checked on 2026-11-30 (small files only; large files, about 508 MB, not opened).

- Files `{train,val,test}-small.parquet`; columns `dataset_name`, `table`, `task`. `table` is a Python-literal string (parse with `ast.literal_eval`) holding X_num, X_cat, y, y_info.
- 96 datasets: 49 binary classification, 47 regression; 97 to 1000 samples (median 372); 2 to 108 features.
- Already preprocessed: numeric columns normalized, categorical columns as integer codes, regression y standardized (mean and std in y_info), no missing values. The demo must not quantile-transform again. The repo code expects .npy files, so a loader is needed.
- Duplicates (same labels and per-column value distributions; rows not matched one by one): Audit Data (kaggle, UCI); Estonia passenger list; boston and Boston-house-price-data; forest_fires and Forest-Fire-Area; openml Diabetes-Data-Set and Pima-Indians-Diabetes.
- Near duplicates (same labels, features differ slightly): kaggle Pima with null values; auto_price and autoPrice.

Related: [[official-code-findings]], [[paper-weak-points]].
