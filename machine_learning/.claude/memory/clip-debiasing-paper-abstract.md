---
name: clip-debiasing-paper-abstract
description: Tóm tắt (abstract) và ý chính của paper "Joint Vision-Language Social Bias Removal for CLIP" (arXiv 2411.12785) dùng cho final_project
metadata:
  type: project
---

Paper: *Joint Vision-Language Social Bias Removal for CLIP* (Zhang, Guo, Kankanhalli, NUS, 2024, arXiv 2411.12785v1). Files trong `final_project/`: `2411.12785v1.pdf` (bản gốc tiếng Anh) và `ai-e65ac0aa-...pdf` (bản dịch tiếng Việt, công thức/bảng bị lỗi, nên dùng bản Anh cho số liệu). Cả hai đều 10 trang.

**Cấu trúc abstract:**
1. Bối cảnh: CLIP mạnh nhưng mang thiên kiến xã hội (giới tính, tuổi, chủng tộc) học từ dữ liệu web, nên khó dùng thực tế.
2. Cách cũ: xóa thông tin thiên kiến khỏi embedding. Hạn chế: làm hỏng V-L alignment (ảnh và câu mô tả không còn khớp nhau). Paper gọi là *over-debiasing*.
3. Nguyên nhân: thiên kiến ở ảnh và văn bản khác nhau, nhưng cách cũ khử không cân bằng (chỉ một bên, hoặc cùng một công thức cho cả hai).
4. Giải pháp: **căn chỉnh thiên kiến ảnh-văn bản trước, rồi mới loại bỏ** ở cả hai modality. Module BA được huấn luyện, CLIP gốc đóng băng. Hai loss: `L_ba` (KL divergence, căn chỉnh) và `L_cd` (counterfactual debiasing).
5. Đánh giá mới: metric **ABLE** (trung bình điều hòa của độ chính xác ImageNet top-1 và exp(-MaxSkew@k)) và đánh giá out-of-domain (FairFace, UTKFace, FACET).

**Kết quả (đã kiểm tra với bảng):** V-L giảm so với CLIP gốc: ImageNet Top-1 tối đa 0.93 điểm, Flickr TR tối đa 0.8 điểm, nhưng Flickr IR giảm tới 1.5 điểm (ViT-B/16, Bảng 1), nên "dưới 1 điểm" chỉ đúng với ImageNet và TR (đã sửa, xem [[clip-debiasing-paper-section6-results]]). ABLE tốt nhất ở 6/8 hàng của Bảng 1 (FairFace; thua ở ViT-L/14 Age và ViT-H/14 Age), còn ở Bảng 2 (UTKFace) chỉ tốt nhất hoặc hòa ở 3/8 hàng (nhiều hàng do CLIP-clip, Biased-prompts hoặc Original CLIP dẫn đầu), nên không nên nói "thắng áp đảo". (Đã sửa: bản ghi trước ghi nhầm 7/8.)

**Why:** Người dùng đang làm final project về CLIP debiasing (thư mục có bản thuyết trình `CLIP_Debiasing_Presentation_10min.pdf`, `powerpoint/`, `demo/`, `VL_Debiasing/`) và muốn ghi nhớ phần tóm tắt paper.

**How to apply:** Khi làm slide, báo cáo hay demo, dùng cấu trúc trên và nêu kết quả đúng như đã kiểm tra. Người dùng giao tiếp bằng tiếng Việt; trả lời bằng tiếng Việt khi họ viết tiếng Việt.
