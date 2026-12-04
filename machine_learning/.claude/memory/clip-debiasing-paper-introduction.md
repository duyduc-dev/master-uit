---
name: clip-debiasing-paper-introduction
description: Ghi chú chi tiết từng đoạn của phần 1 (Introduction) paper "Joint Vision-Language Social Bias Removal for CLIP" (arXiv 2411.12785), trang 1-2 bản tiếng Anh
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, trang 1-2 (bản gốc tiếng Anh). Bản dịch tiếng Việt là `ai-e65ac0aa-...pdf`, cùng nội dung nhưng có lỗi dịch. Xem tóm tắt abstract ở [[clip-debiasing-paper-abstract]].

Các số trong ngoặc vuông [n] là số thứ tự tài liệu tham khảo của chính paper.

## Đoạn 1: Bối cảnh và vấn đề
- Các mô hình tiền huấn luyện Vision-Language (V-L) như CLIP [40] và BLIP [27] đang rất phổ biến.
- Tiền huấn luyện trên lượng lớn cặp ảnh-văn bản từ web giúp căn chỉnh ngữ nghĩa thị giác và ngôn ngữ.
- Sự căn chỉnh này cho hiệu năng zero-shot tốt trên nhiều ứng dụng, ví dụ phân loại ảnh [11] (ImageNet) và truy xuất đa phương thức [38] (Flickr30k).
- Vấn đề: thiên kiến xã hội cản trở việc triển khai thực tế. Mô hình V-L thường gắn khái niệm **trung lập** (ví dụ nghề nghiệp) với **thuộc tính nhạy cảm** của con người (ví dụ giới tính), dẫn đến đầu ra thiên vị với một số nhóm xã hội cụ thể [47].

## Đoạn 2: Nguồn gốc thiên kiến
- Thiên kiến nằm ẩn trong các embedding đã học.
- Hai nguồn gốc: **định kiến (stereotype)** [4] và **tương quan giả (spurious correlation)** [44] trong dữ liệu huấn luyện.

## Đoạn 3: Cách làm hiện có và phát hiện over-debiasing
- Chú thích 1: paper dùng "social debiasing" và "social bias removal" thay thế cho nhau.
- Các phương pháp khử thiên kiến xã hội hiện có cố gắng "gỡ" liên kết khái niệm-thuộc tính bằng cách loại thông tin thuộc tính khỏi embedding ảnh và/hoặc văn bản. Ba hướng:
  1. Học một module công bằng (fair module) riêng [3, 21, 24, 43].
  2. Thao tác trực tiếp vector embedding, thông qua phép chiếu (projection) [8, 10, 16].
  3. Cắt đặc trưng (feature clipping) dựa trên thông tin tương hỗ (mutual information) [47].
- Sau khi xem lại một số phương pháp tiêu biểu, tác giả thấy một nhược điểm lớn: chúng **làm tổn hại nghiêm trọng khả năng căn chỉnh V-L** của embedding tạo ra. Hiện tượng này được đặt tên là **over-debiasing** (khử thiên kiến quá tay).
- **Hình 1** minh họa kết quả của hai phương pháp, Biased-prompts [8] và CLIP-clip [47]:
  - Trục x: mức thiên kiến (MaxSkew), nhỏ hơn là ít thiên kiến hơn (chú thích 2).
  - Trục y: độ chính xác ImageNet zero-shot Top-1.
  - Mức thiên kiến giảm, nhưng hiệu năng downstream tụt đáng kể (mũi tên màu tím).
  - Hình vẽ cả ba loại thiên kiến: giới tính (đỏ), chủng tộc (xanh lá), tuổi (xanh dương).

## Đoạn 4: Tìm lý do của over-debiasing (hai quan sát)
1. **Thiên kiến tồn tại ở cả embedding ảnh lẫn văn bản của CLIP** (Hình 2). Nhưng hầu hết phương pháp trước chỉ khử một modality, bỏ nguyên modality còn lại [3, 8, 43].
2. **Thiên kiến ở hai modality không khớp nhau** (Mục 3.2). CLIP-clip [47] khử cả hai modality, nhưng bằng cách cắt **đúng các chiều giống nhau** ở embedding văn bản như đã cắt ở embedding ảnh. Cách này không khử thiên kiến đáng tin cậy vì thiên kiến ảnh và văn bản thường bị lệch (misaligned).

## Đoạn 5: Phương pháp đề xuất
Động lực: các quan sát trên. Phương pháp khử thiên kiến V-L chung cho cả ảnh và văn bản, gồm hai thao tác:
- **Bias alignment (căn chỉnh thiên kiến):** căn chỉnh embedding thiên kiến giữa ảnh và văn bản **trước khi** khử. Đây là điểm khác CLIP-clip, vốn áp cùng một thao tác khử cho cả hai modality mà không căn chỉnh.
- **Counterfactual debiasing (khử thiên kiến phản thực tế):** dùng bộ ba gồm **hai văn bản thiên vị ngược chiều nhau** (cùng thông tin trung lập) và **một ảnh thiên vị**. Mục tiêu khử thiên kiến kéo hai văn bản đã khử lại gần nhau, để loại thiên kiến mà giữ thông tin trung lập. Kết hợp thêm mục tiêu contrastive learning gốc để giữ căn chỉnh V-L trong embedding đã khử.

## Đoạn 6: Giao thức đánh giá và kết quả được nêu
Hai giao thức đánh giá mới:
- **ABLE** (Alignment and Bias Level Evaluation): metric đánh giá toàn diện cả mức khử thiên kiến lẫn căn chỉnh V-L.
- **Đánh giá out-of-domain:** dùng tập ngoài miền để kiểm tra khả năng tổng quát hóa. Trái với hầu hết phương pháp trước chỉ đánh giá in-domain.

Tác giả khẳng định (trong phần giới thiệu):
- Phương pháp có "ưu thế đáng kể" so với các baseline trên các backbone ViT-B/16, ViT-B/32, ViT-L/14, ViT-H/14.
- Cho phép khử **nhiều loại thiên kiến xã hội cùng lúc**, nên áp dụng được cho yêu cầu thực tế hơn.

## Ba đóng góp (nêu ở cuối Introduction)
1. Xem xét lại các phương pháp khử thiên kiến hiện có trong CLIP, chỉ ra over-debiasing. Lý do gốc được làm rõ từ góc nhìn khử thiên kiến V-L không căn chỉnh.
2. Đề xuất phương pháp khử thiên kiến V-L chung mới để giải quyết over-debiasing. Phương pháp giảm thiên kiến cả ảnh và văn bản dù phân phối khác nhau, mà vẫn giữ căn chỉnh V-L.
3. Đề xuất hai giao thức đánh giá mới để đánh giá toàn diện việc giảm thiên kiến và căn chỉnh V-L.

## Mạch lập luận
CLIP có thiên kiến -> cách cũ khử thiên kiến nhưng hỏng alignment (over-debiasing) -> vì sao: thiên kiến ảnh khác thiên kiến văn bản mà cách cũ khử không cân bằng/không căn chỉnh -> giải pháp: căn chỉnh trước, khử sau, thêm counterfactual -> đo bằng ABLE + out-of-domain.

## Nhận xét đã kiểm tra với số liệu (để dùng cẩn thận)
- Câu "ưu thế đáng kể trên các backbone" ở Introduction mạnh hơn số liệu. Ở Bảng 1 (FairFace) phương pháp có ABLE tốt nhất 6/8 hàng (thua ở ViT-L/14 Age: Biased-prompts 64.34 vs Ours 64.25; và ViT-H/14 Age: CLIP-clip 68.41 vs Ours 67.62). Ở Bảng 2 (UTKFace) chỉ tốt nhất hoặc hòa ở 3/8 hàng (ViT-B/16 Gender, ViT-L/14 Gender, và hòa với Original CLIP ở ViT-B/32 Gender 75.60). (Đã sửa: bản ghi trước ghi nhầm 7/8.)
- Hình 1 có cả race, nhưng Bảng 1-2 chỉ có gender và age. Race chỉ có ở ablation (Bảng 5) và universal debiasing (Bảng 6).
- Bằng chứng cho hai quan sát ở Đoạn 4 nằm ở Mục 3 (Hình 2 t-SNE, Hình 3 effect size). Chưa ghi chi tiết Mục 3 vào memory.

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu lưu chi tiết từng phần paper đã đọc, không chỉ ý chính.

**How to apply:** Dùng file này khi viết báo cáo, làm slide hoặc kiểm tra lập luận của Introduction. Với số liệu cụ thể, đối chiếu lại bản tiếng Anh. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
