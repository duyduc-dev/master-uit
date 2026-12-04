---
name: clip-debiasing-paper-related-work
description: Ghi chú chi tiết phần 2 (Related Work) paper "Joint Vision-Language Social Bias Removal for CLIP" (arXiv 2411.12785), cuối trang 2 đến đầu trang 3 bản tiếng Anh
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, cuối trang 2 và đầu trang 3 (bản tiếng Anh). Xem thêm [[clip-debiasing-paper-abstract]] và [[clip-debiasing-paper-introduction]].

Số trong ngoặc vuông [n] là số tham khảo của chính paper.

Phần này không có số liệu. Nó chỉ định vị bài so với các công trình trước, gồm ba mục nhỏ.

## 2.1. Đo lường thiên kiến xã hội (Social Bias Measurement)
Bối cảnh: thiên kiến xã hội (dự đoán nghiêng về nhóm giới tính, tuổi, chủng tộc) là mối quan tâm lâu dài ở thị giác, ngôn ngữ và V-L.

| Lĩnh vực | Cách đo | Trích dẫn |
|---|---|---|
| Thị giác | Chỉ số công bằng Demographic Parity và Equalized Odds: kiểm tra hiệu suất ở tác vụ downstream (ví dụ phân loại) có khác nhau giữa các nhóm xã hội không | [14], [19] |
| Ngôn ngữ, mức từ | WEAT (World Embedding Association Test) và chiếu lên hướng thiên kiến (bias direction) | [6], [5] |
| Ngôn ngữ, mức câu | Sau khi có mô hình tiền huấn luyện [12, 39]: SEAT, StereoSet, CrowS-Pairs | [31], [34], [36] |
| V-L (như CLIP) | Tỷ lệ ảnh truy xuất được thuộc các nhóm khác nhau; hoặc độ đa dạng của ảnh do mô hình sinh ra khi điều kiện trên embedding văn bản của CLIP | [17, 47], [8] |

Công trình [9] nghiên cứu sự đánh đổi giữa độ chính xác và công bằng của CLIP.

## 2.2. Loại bỏ thiên kiến xã hội (Social Bias Removal)
- **Thị giác:** thêm mục tiêu khử thiên kiến [2, 50], hoặc học thêm module công bằng [13, 22].
- **Ngôn ngữ:** tập trung mức từ và mức câu.
  - Hard-Debiasing [5]: xác định không gian con thiên kiến trên word embedding rồi chiếu để loại bỏ.
  - Phương pháp chiếu tương tự: SentenceDebias [29], Iterative Nullspace Projection [41], và [7, 42, 51].
- **V-L (CLIP):** xóa thông tin thuộc tính nhạy cảm khỏi embedding ảnh và văn bản, theo hai kiểu:
  1. Thao tác vector trực tiếp:
     - Chiếu với nghiệm dạng đóng (closed-form) [8, 10, 16].
     - Bỏ các đặc trưng có thông tin tương hỗ lớn nhất với nhãn nhạy cảm [47].
  2. Huấn luyện fair module:
     - Adversarial loss [3].
     - Mục tiêu trung hòa thiên kiến (bias-neutralising) [21, 24, 49].
     - Thường dùng tập ảnh có nhãn thuộc tính: FairFace [25], UTKFace [56].
- Hầu hết phương pháp CLIP chỉ khử **một modality**.

### Phân tích CLIP-clip [47] (trọng tâm)
CLIP-clip là phương pháp đa phương thức duy nhất được nêu. Cách làm:
1. Tìm các chiều của embedding **ảnh** có thiên kiến nhất, dựa trên thông tin tương hỗ (mutual information) giữa chiều đó và thuộc tính thiên kiến.
2. Loại các chiều đó, và loại cả các **chiều tương ứng** ở embedding văn bản.

Giả định ngầm: chiều chứa nhiều thiên kiến ở ảnh cũng chứa nhiều thiên kiến ở văn bản tương ứng. Paper cho rằng giả định này **kém thuyết phục** theo thực nghiệm của họ (bằng chứng ở Mục 3.2, chưa ghi vào memory).

## 2.3. Loại bỏ thiên kiến tổng quát (General Bias Removal)
- Nhóm riêng, không nhắm thuộc tính xã hội cụ thể.
- Mục tiêu: giảm tương quan giả giữa dự đoán và thuộc tính trong dữ liệu huấn luyện, để đạt tính bền vững theo nhóm (group robustness).
- Các thuộc tính: ngữ cảnh thị giác trong thị giác [23, 30, 46] và V-L [8, 53, 54, 58]; đặc trưng cú pháp trong ngôn ngữ [32, 37, 57].
- Một nhánh khác xử lý bài toán đuôi dài (long-tail), tức thiên kiến về các lớp chiếm ưu thế do mất cân bằng lớp [28, 33, 35, 55].

## Vị trí của paper so với các công trình trước
| Điểm | Cách cũ | Paper này |
|---|---|---|
| Số modality | Phần lớn một modality | Cả hai |
| So với CLIP-clip | Cắt cùng chiều ở hai modality | Căn chỉnh thiên kiến hai bên trước, rồi mới cắt |
| Đánh giá | Phần lớn in-domain | Thêm out-of-domain và ABLE |

## Nhận xét
- Luận điểm "CLIP-clip kém thuyết phục" chỉ được nêu ở đây, bằng chứng nằm ở Mục 3 (Hình 2 t-SNE, Hình 3 effect size).
- Hai baseline trong bảng kết quả đại diện cho hai hướng thao tác vector ở Mục 2.2: Biased-prompts [8] thuộc nhóm chiếu, CLIP-clip [47] thuộc nhóm cắt đặc trưng.
- FairFace và UTKFace nhắc ở đây là tập huấn luyện của phương pháp, khớp với phần thực nghiệm.

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu lưu chi tiết từng phần paper đã đọc, không chỉ ý chính.

**How to apply:** Dùng khi viết phần related work hoặc phần so sánh baseline trong báo cáo hay slide. Với số liệu cụ thể, đối chiếu lại bản tiếng Anh. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
