---
name: repro-viz-and-slides
description: Standalone HTML explainer and VitePress slide deck for GLU, Head, Hid-Mix, Feat-Mix, based on the team's reproduction PDF
metadata:
  type: project
---

Built 2026-12-07 in `paper/repro_viz/`: `explainer.html` (single-file, 4 tabs) and `slides/` (VitePress, 13 slides, custom Deck component, no default theme; arrows to navigate, `#N` deep link).
Source is `Reproducing_ExcelFormer__...pdf` in the data_mining root (the team's own report, whose numbering differs from the paper: GLU §3.3, augmentation §3.4, head §3.5). It includes Table 3 (GLU not reproduced) and Table 4 (Mixup on FTT better than no DA, opposite to paper).
Separate from the older site [[excelformer-viz-site]] (follows the original paper's numbering).

**Why:** user (Dang Duy Duc, owner of GLU, DA and head sections in the report) asked for an HTML visualization plus slides rebuilt in VitePress.
**How to apply:** `cd paper/repro_viz/slides && npm run dev`. Head demo uses f→1 then d→C like the official code, flagged in the page since Eq. 10 does not state intermediate sizes. Demo numbers are illustrative. See [[official-code-findings]].
