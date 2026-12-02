---
name: official-code-findings
description: Location of the cloned official ExcelFormer code, how it differs from the paper, and blockers for running the demo
metadata:
  type: project
---

Cloned on 2026-11-30 at the user's request to `demo/excelformer` (github.com/whatashot/excelformer, commit 17f7052). Read only, never run. Model: `bin/excel_former.py`; augmentation: `lib/aug_utils.py`; default training: `run_default_config_excel.py`.

Differences from the paper:
- Head: `last_fc` maps f to 1, then LayerNorm, PReLU, then d to C (Eq. 5 maps f to C, then d to 1). No sigmoid in the model; regression output is raw.
- IAI (init_scale 0.01) covers W_q, W_k, W_v and also the GLU `linear0`; `W_out` is not attenuated.
- Mask uses -1e4 (paper -1e5); direction matches Eq. 2. First layer has no norm before attention.
- Feat-Mix and Hid-Mix draw each feature or dimension independently (Bernoulli), not exactly floor(lambda × n).
- CatBoost encoder is called as `fit(...).transform(X)` without y, so training rows use full-train statistics including their own label, not the ordered "rows above" scheme (checked in category_encoders 2.5.0 source). The notes files describe the ordered scheme and need this correction.
- Quantile transform outputs a normal distribution, with small noise added before fitting; encoded categorical columns are not quantile transformed.
- Default script: patience 200 (paper 32; tuning scripts use 32), 10-epoch warmup and cosine schedule.

Blockers for a demo: `device` is hard-coded to cuda; requirements pin old CUDA-era packages; data must come from huggingface.co/datasets/jyansir/excelformer; `DATASETS` is an asserted whitelist with a missing comma ('Brazilian_houseseye').

Related: [[course-project]], [[grading-rubric]].

More blockers for a full run (found 2026-11-30 by reading code and checking small-data shapes, nothing executed):
- `run_default_config_excel.py` line 311 `report_frequency` becomes 0 on 89 of 96 small datasets, so line 366 would raise ZeroDivisionError.
- `run_default_config.sh` passes `--mixup`, which the Python script does not define.
- `n_features` counts categorical columns twice after CatBoost encoding (affects batch size).
- Published data needs conversion to .npy plus info.json (task_type; no n_classes for binary), and `--normalization __none__`.
- The repo has no XGBoost or CatBoost scripts.
