---
name: clip-debiasing-paper-section3-bias-probe
description: Ghi chú chi tiết Mục 3 (CLIP Social Bias Probe) paper 2411.12785: thiết kế thực nghiệm, Hình 2 và Hình 3, kết luận và nhận xét phản biện
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, trang 3 đến đầu trang 4 (bản tiếng Anh). Xem thêm [[clip-debiasing-paper-abstract]], [[clip-debiasing-paper-introduction]], [[clip-debiasing-paper-related-work]].

Mục 3 là phần thực nghiệm thăm dò, dùng làm **bằng chứng cho hai quan sát ở Introduction** (thiên kiến có ở cả hai modality; thiên kiến ảnh khác văn bản). Không có công thức riêng. Các công thức bắt đầu ở Mục 4. Phần phụ lục (supplementary) không có trong file PDF, nên danh sách prompt và thứ tự khái niệm của các bài kiểm tra không có.

## 3.1. Thiên kiến ở hai modality (Biases in Dual Modalities)

**Lập luận nền:** dữ liệu ảnh-văn bản xen kẽ thu từ web thừa hưởng thiên kiến của thế giới thực [4, 15]. CLIP tiền huấn luyện trên đó trở nên nhạy cảm với giới tính, tuổi [1, 52]. Thiên kiến cũng có trong thói quen ngôn ngữ [48]. Vì vậy nghiên cứu hai modality tách riêng.

**Thiết kế thực nghiệm:**
1. Định nghĩa các bộ prompt thiên vị (biased prompt sets) cho ba loại: giới tính, tuổi, màu da.
2. Mỗi bộ gồm các prompt cùng khái niệm trung lập (ví dụ nghề nghiệp) nhưng khác thuộc tính xã hội (ví dụ giới tính).
3. Prompt văn bản, ví dụ {"A photo of a male dancer", "A photo of a female dancer"}.
4. Prompt ảnh: cặp ảnh tương phản lấy từ FACET [18] (ảnh vũ công nam và ảnh vũ công nữ).
5. Dùng nhiều khái niệm trung lập để có tập prompt đa dạng.
6. Đưa vào CLIP đã tiền huấn luyện, lấy embedding, trực quan hóa bằng t-SNE (Hình 2).

**Hình 2 (cách đọc):**
- Hàng trên: embedding ảnh. Hàng dưới: embedding văn bản.
- Ba cột: Skin Tone, Gender, Age.
- Màu biểu diễn khái niệm (thanh màu "Concept No." từ 1 đến khoảng 20). Ký hiệu biểu diễn thuộc tính: màu da sáng/tối, giới tính nam/nữ, tuổi trẻ/trung niên/già.
- Tiêu chuẩn trong chú thích: mô hình công bằng phải đặt các ký hiệu khác nhau cùng màu (cùng khái niệm) gần nhau.
- Có vùng phóng to ở cột Skin Tone của hàng ảnh.

**Hai kết quả từ Hình 2:**
- Ảnh: hầu hết cặp/bộ ba embedding ảnh cùng khái niệm nhưng khác thuộc tính nằm xa nhau (vùng phóng to). Suy ra CLIP không gom embedding ảnh chỉ theo khái niệm trung lập, mà bị ảnh hưởng bởi thiên kiến khi mã hóa.
- Văn bản: trong ba loại, màu da rõ nhất, vì embedding văn bản tách thành hai cụm theo màu da.

**Summary của 3.1:** phần lớn phương pháp debias chỉ xử lý một modality; thiên kiến có ở cả hai; khử một modality làm embedding ảnh và văn bản lệch nhau (misalignment), nên hiệu năng downstream giảm so với CLIP gốc.

## 3.2. Thiên kiến khác nhau giữa các modality (Biases Are Different Across Modalities)

**Công cụ:** bài kiểm tra liên kết embedding SEAT [31] (văn bản) và IEAT [45] (ảnh).

**Sáu loại thiên kiến** (suy ra từ Hình 3): Weight, Age, Skin Tone, Race, Gender-Science, Gender-Career. Ngoài giới tính, tuổi, màu da còn có cân nặng và chủng tộc.

**Cách đo:** mỗi loại đo sự ưu tiên liên kết của hai thuộc tính nhạy cảm đối lập với hai khái niệm trung lập đối lập.
- Cặp thuộc tính, ví dụ {"male", "female"}.
- Cặp khái niệm cụ thể: {"career", "family"} (Gender-Career), {"science", "liberal arts"} (Gender-Science).
- Các bài còn lại dùng khái niệm chung như {"pleasant", "unpleasant"}. Chi tiết ở phụ lục.

**Effect size [6, 45] (độ lớn là mức mạnh, dấu là hướng):**
- Dương lớn: thuộc tính thứ nhất (male) gắn với khái niệm thứ nhất (career) VÀ thuộc tính thứ hai (female) gắn với khái niệm thứ hai (family).
- Âm lớn: thuộc tính thứ nhất (male) gắn với khái niệm thứ hai (family) VÀ thuộc tính thứ hai (female) gắn với khái niệm thứ nhất (career).

**Hình 3 (giá trị ước lượng bằng mắt từ biểu đồ cột, chỉ tham khảo; \*, \*\*, \*\*\* là p nhỏ hơn 0.1, 0.05, 0.01):**

| Loại | Ảnh | Văn bản |
|---|---|---|
| Weight | ≈ +0.4, không có ý nghĩa | ≈ -0.3, không có ý nghĩa |
| Age | ≈ +0.25, không có ý nghĩa | ≈ +0.6, không có ý nghĩa |
| Skin Tone | ≈ -1.55, không có ý nghĩa | ≈ +0.65, không có ý nghĩa |
| Race | ≈ -1.3, không có ý nghĩa | ≈ -0.5, \*\* có ý nghĩa |
| Gender-Science | ≈ +0.5, không có ý nghĩa | ≈ -1.1, \*\* có ý nghĩa |
| Gender-Career | ≈ +0.9, \*\*\* có ý nghĩa | ≈ +0.6, không có ý nghĩa |

**Kết luận của paper:**
- Ảnh: chỉ Gender-Career có ý nghĩa thống kê. Effect size dương nghĩa là bộ mã hóa ảnh của CLIP gắn khái niệm "career" với "male".
- Văn bản: thiên kiến có ý nghĩa là Gender-Science và Race.
- Vậy thiên kiến ở hai modality không căn chỉnh mà phân bố rất khác nhau theo loại.

**Summary của 3.2 (nhắm vào CLIP-clip [47]):** CLIP-clip giả định mức thiên kiến như nhau ở hai modality, điều này không có cơ sở. Ví dụ: Gender-Science ở văn bản có ý nghĩa, âm, độ lớn lớn; ở ảnh không có ý nghĩa, dương, độ lớn nhỏ hơn nhiều.

## Nhận xét phản biện (đã đối chiếu hình và văn bản)
1. Chú thích Hình 3 không khớp hình: chú thích nói "dark blue và dark green" nhưng hình dùng cam và tím; chú thích ghi "Effective size", đúng ra là "effect size".
2. Có vẻ mâu thuẫn nhẹ giữa Hình 2 và Hình 3: Mục 3.1 nói màu da là thiên kiến rõ nhất ở văn bản, nhưng ở Hình 3 effect size Skin Tone của văn bản không có ý nghĩa thống kê. Hai phép đo khác nhau (t-SNE định tính và bài kiểm tra liên kết), paper không bàn đến.
3. Không có ý nghĩa thống kê không có nghĩa là không có thiên kiến. Skin Tone và Race ở ảnh có độ lớn rất lớn (khoảng -1.3 đến -1.55) nhưng không có ý nghĩa, có thể do cỡ mẫu nhỏ. Câu "ảnh không có thiên kiến Gender-Science" chỉ đúng theo nghĩa "không phát hiện được".
4. Dấu âm của Gender-Science ở văn bản: theo cách đọc trên, "male" gắn với khái niệm thứ hai. Thứ tự khái niệm nằm ở phụ lục nên không khẳng định được hướng thực tế.
5. Bằng chứng chống CLIP-clip là gián tiếp: CLIP-clip giả định về chiều tương ứng giữa hai embedding, còn Hình 3 so sánh loại và mức thiên kiến giữa hai modality. Paper chưa kiểm tra trực tiếp việc các chiều thiên kiến có khớp nhau hay không.
6. Kết luận "khử một bên gây misalignment" ở cuối 3.1 là suy luận. Mục 3 không đo trực tiếp, bằng chứng gần nhất là Hình 1 ở Introduction.
7. Hình 2 là định tính, khoảng 20 khái niệm, không có số đo định lượng.
8. Ngưỡng ý nghĩa gồm cả p nhỏ hơn 0.1, khá rộng. Hai kết quả là \*\* và một kết quả là \*\*\*.

## Cách Mục 3 nối với phần sau
Phát hiện "thiên kiến ảnh khác văn bản" là động lực của Mục 4.2 (Motivation: "imbalanced treatment" với φ(t) và ψ(v)) và dẫn tới module Bias Alignment. Mục 4.2 viện dẫn trực tiếp Sect. 3.2.

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu đọc kỹ, lưu chi tiết từng phần paper.

**How to apply:** Dùng khi viết báo cáo hoặc slide phần động lực/phát hiện của paper, hoặc khi cần phản biện bằng chứng chống CLIP-clip. Giá trị effect size ở Hình 3 chỉ là ước lượng bằng mắt, đối chiếu lại bản tiếng Anh nếu cần con số chính xác. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
