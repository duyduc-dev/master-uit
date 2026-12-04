---
name: clip-debiasing-paper-section5-experimental-settings
description: Ghi chú chi tiết Mục 5 (Experimental Settings) paper 2411.12785: dữ liệu, thiết kế in/out-of-domain, metric MaxSkew/NDKL, ImageNet/Flickr, công thức ABLE (đã kiểm chứng bằng tính toán), baseline
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, trang 6 (nửa phải) đến đầu trang 7 (bản tiếng Anh). Xem thêm [[clip-debiasing-paper-section4-method]] (phương pháp) và [[clip-debiasing-paper-section6-results]] (kết quả).

## Dữ liệu (Datasets)
- **Huấn luyện:** tập con huấn luyện của **FairFace** [25] và **UTKFace** [56], gồm ảnh khuôn mặt người có nhãn **giới tính, tuổi, chủng tộc**.
- **Đánh giá công bằng gồm cả in-domain và out-of-domain** (khác các nghiên cứu trước), bằng cách **hoán đổi tập kiểm tra**:
  - Huấn luyện trên FairFace (Bảng 1): in-domain = FairFace, out-of-domain = UTKFace và FACET.
  - Huấn luyện trên UTKFace (Bảng 2): in-domain = UTKFace, out-of-domain = FairFace và FACET.
- **FACET** [18]: tập dữ liệu gần đây, thêm ảnh **toàn thân** ngoài miền.
- **Đánh giá V-L:** ImageNet-1K [11] (phân loại), Flickr-1K [38] (truy xuất).

## Metric công bằng (Fairness Metrics)
- Theo [3, 43]: metric dựa trên **truy xuất**, **mean MaxSkew@k** và **mean NDKL@k**.
  - MaxSkew: lợi thế không công bằng **lớn nhất** dành cho ảnh có một thuộc tính nhất định trong tác vụ truy xuất.
  - NDKL: lợi thế không công bằng **trung bình**.
  - **Nhỏ hơn là công bằng hơn** (cả hai). Trong bảng ghi là MS↓ và NDKL↓.
- Giá trị k không nêu trong phần chính (có thể ở phụ lục).

## Metric căn chỉnh V-L (V-L Alignment Metrics)
- Zero-shot ImageNet-1k: **Top-1 và Top-5**.
- Flickr-1k: **Recall@5** cho truy xuất ảnh-sang-văn bản (**TR**) và văn bản-sang-ảnh (**IR**).

## ABLE (Alignment and Bias Level Evaluation), Eq. (12)
- Động lực: các metric trên chỉ đo công bằng hoặc căn chỉnh V-L, nhưng cần đánh giá toàn diện. Lấy cảm hứng từ F1 cho phân loại mất cân bằng.
- Công thức: `ABLE = 2 / ( 1/acc + 1/exp(-MaxSkew@k) )`. Là **trung bình điều hòa** của `acc` (ImageNet Top-1 zero-shot, đại diện căn chỉnh V-L) và `exp(-MaxSkew@k)` (đại diện công bằng). Khoảng [0, 1], lớn hơn là tốt hơn. Trong bảng ghi bằng phần trăm.
- Chú thích Bảng 1: ABLE tính dựa trên công bằng **in-domain** (MaxSkew in-domain).
- **Đã kiểm chứng bằng tính toán** (script Python trên toàn bộ 64 hàng của Bảng 1 và 2): công thức tái tạo đúng các giá trị ABLE trong bảng (sai số làm tròn nhỏ hơn 0.06), dùng MaxSkew in-domain và ImageNet Top-1. Ví dụ Original CLIP ViT-B/16 Gender: acc 0.6831, MS 0.218, exp(-0.218)=0.804, ABLE = 73.87. Ba hàng không khớp, đều là **Biased-prompts trên ViT-H/14**: Bảng 1 Gender (paper 80.62, tính 80.73), Bảng 1 Age (paper 65.40, tính 65.48), Bảng 2 Gender (paper 82.44, tính 83.12). Có thể là lỗi in hoặc dùng số liệu khác. Chênh lệch nhỏ.
- Tính chất cần nhớ:
  - ABLE chỉ dùng **MaxSkew in-domain** và **ImageNet Top-1**. Nó bỏ qua NDKL, kết quả out-of-domain và Flickr. "Toàn diện" ở đây là tương đối.
  - Vì là trung bình điều hòa, thành phần thấp hơn chi phối. Với age, `exp(-MS)` chỉ khoảng 0.52 (MS khoảng 0.65), nên ABLE age chỉ khoảng 59-61, thấp hơn gender (khoảng 74-82).
  - Chỉ so sánh ABLE trong cùng backbone và cùng loại thiên kiến.

## Baseline (Compared Baselines)
- So sánh với **Original CLIP** (không khử thiên kiến) và hai baseline công khai:
  - **CLIP-clip** [47]: dựa vào tập huấn luyện để ước lượng thông tin tương hỗ (MI) giữa các chiều embedding ảnh và nhãn thuộc tính, rồi loại các chiều có MI lớn nhất.
  - **Biased-prompts** [8]: **không cần huấn luyện** (training-free), tính ma trận chiếu đã hiệu chỉnh từ các prompt văn bản thiên vị để khử thiên kiến **embedding văn bản**.
- Backbone: **ViT-B/16, ViT-B/32, ViT-L/14, ViT-H/14**.
- Tất cả phương pháp được huấn luyện để loại **một** trong ba loại: giới tính, tuổi hoặc chủng tộc. Bảng 1-2 chỉ có giới tính và tuổi (nói "xem phụ lục để biết thêm kết quả").

## Nhận xét
1. Hai bảng đối chiếu với đúng hai baseline. Related Work có nhắc nhiều phương pháp khác (DEAR [43], FairerCLIP [10], SANER [21], BendVLM [16]...) nhưng **không được đưa vào so sánh**.
2. Hàng Biased-prompts ở Bảng 2 có các số V-L (IN1K, Flickr) **giống hệt** Bảng 1 và các số công bằng chỉ **hoán đổi cột** in/out-of-domain. Hợp lý vì nó training-free, nhưng nghĩa là nhãn "in-domain" không có ý nghĩa với Biased-prompts.
3. Chi tiết huấn luyện (α, M, N, τ, kiến trúc BA, optimizer, số epoch) và giá trị k **không có** trong phần chính.
4. Phụ lục (supplementary) không có trong file PDF 10 trang này.

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu đọc kỹ, lưu chi tiết từng phần paper.

**How to apply:** Dùng khi giải thích hoặc cài đặt đánh giá (ABLE, MaxSkew, NDKL), khi chuẩn bị slide phần thiết lập thí nghiệm, hoặc khi cần cảnh báo giới hạn của ABLE. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
