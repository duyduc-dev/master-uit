---
name: clip-debiasing-reproduction-results
description: Vị trí và kết luận chính của kết quả chạy lại (nhiều seed) của nhóm; khác số bài báo ở tuổi và ABLE
metadata:
  type: project
---

Kết quả chạy lại nằm trong `submission/MACHINE_LEARNING/demo/do_an_VL_Debiasing.zip`, file `learning/VL_Debiasing/exp/FINAL_SUMMARY.md` (tổng hợp 2026-11-27), kèm `report.html`, `stats.json`.

Điểm chính: MaxSkew tuổi ViT-B/16 FairFace không giảm (0,633 ± 0,020 so với CLIP gốc 0,607, 5 seed); ABLE hơn baseline chỉ đúng chiều 6/12 ô; ablation 4/6 ô; V-L giảm dưới 1 điểm đúng 13/13 ô. Code chạy đánh giá dùng k = 1000 cho MaxSkew/NDKL.

**How to apply:** Khi nói về kết quả hoặc chuẩn bị hỏi đáp, phân biệt số bài báo với số chạy lại. Liên quan [[clip-debiasing-paper-section6-results]].
