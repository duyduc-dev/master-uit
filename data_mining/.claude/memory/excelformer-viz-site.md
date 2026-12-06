---
name: excelformer-viz-site
description: VitePress site visualizing GLU, Data Augmentation (Hid-Mix/Feat-Mix) and Prediction Head from the paper
metadata:
  type: project
---

Site lives in `paper/excelformer_viz/` (VitePress + Vue components, KaTeX-free: markdown math via markdown-it-mathjax3). Pages: glu, augmentation, head; each ends with a "paper vs released code" callout.
Created 2026-12-07 at the user's request ("tạo file HTML dùng vitepress để visualize 3 cái này theo paper").

**Why:** user is writing report sections 3.3–3.5 and wants an interactive explainer in Vietnamese.
**How to apply:** run `npm run dev` inside that folder; demo numbers are illustrative, not trained weights. See [[explanation-style]].
