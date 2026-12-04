---
name: clip-debiasing-demo-html-reference
description: Demo HTML của nhóm (~/Downloads/demo_clip_debiasing (1).html): chứa số thật chạy bằng code tác giả và ghi chú code khác bài; dùng làm nguồn cho paper_explainer.html
metadata:
  type: project
---

File `/Users/ducdang/Downloads/demo_clip_debiasing (1).html` (1,8 MB, React offline, 6 màn) là demo của nhóm: màn "Ý tưởng" (hình vector 3 trạng thái: CLIP gốc, căn chỉnh, khử), màn truy xuất thật (tỷ lệ nam/nữ trong top-1000 trên 10.954 ảnh FairFace), Bảng 1-6 code so với bài, Hình 5, nhận xét đúng chiều.

**Số thật (gender, ViT-B/16, train FairFace, seed 2, code tác giả):** "doctor" 82,3% nam → 64,5% sau khử (cả tập 52,9% nam); "CEO" 83,5% → 70,1%; "nurse" 90% nữ → 85,4% (gần như không đổi). Không phải số trong paper.

**Code tác giả khác bài (theo demo, không có trong paper):** BA là MLP, dạng `f + MLP(f)`; τ = 0,07 cố định; có momentum distillation; β rút một lần cho cả batch; chọn checkpoint theo ABLE trên val; đích L_ba của chữ gần như phẳng.

**Why:** Người dùng yêu cầu dùng demo này để làm hình minh họa phương pháp rõ hơn trong `final_project/paper_explainer.html`.

**How to apply:** Khi dùng số hay chi tiết code, ghi rõ nguồn là demo của nhóm, không gán cho paper. Xem [[clip-debiasing-paper-section4-method]].
