# Kịch bản thuyết trình (10 phút, 22 slide)

**Bài báo:** Joint Vision-Language Social Bias Removal for CLIP (Zhang, Guo, Kankanhalli – NUS, arXiv:2411.12785)
**File slide:** `CLIP_Debiasing_Presentation_10min.pptx`

> **Lưu ý:** bản này giữ đủ các ý chính của bài trong 22 slide nên **rất chặt**: tổng khoảng 9 phút 55 giây, gần như không dư giờ. Mỗi slide chỉ nói 10–40 giây, tức khoảng 20–80 từ. Cần tập nói với đồng hồ ít nhất hai lần. Nếu vẫn quá giờ, xem mục "Nếu bị quá giờ" ở cuối.

| Slide | Nội dung | Thời gian | Cộng dồn |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | 0:15 |
| 2 | Nội dung trình bày | 0:10 | 0:25 |
| 3 | Lý do: CLIP học cả định kiến | 0:30 | 0:55 |
| 4 | Phát biểu bài toán | 0:30 | 1:25 |
| 5 | Khảo sát: ảnh và chữ lệch khác nhau | 0:30 | 1:55 |
| 6 | Ý tưởng chính | 0:25 | 2:20 |
| 7 | Bước 1: tách embedding | 0:25 | 2:45 |
| 8 | Bước 2: căn chỉnh (Lba) | 0:35 | 3:20 |
| 9 | Bước 3: câu đối chứng (Lcd) | 0:35 | 3:55 |
| 10 | Khác gì phương pháp trước | 0:30 | 4:25 |
| 11 | Bộ dữ liệu | 0:25 | 4:50 |
| 12 | Bảng tổng hợp độ đo | 0:40 | 5:30 |
| 13 | Ví dụ MaxSkew@10 | 0:40 | 6:10 |
| 14 | ABLE | 0:40 | 6:50 |
| 15 | Kết quả 1: FairFace | 0:30 | 7:20 |
| 16 | Kết quả 2: UTKFace | 0:25 | 7:45 |
| 17 | Giữ alignment và ablation | 0:25 | 8:10 |
| 18 | Module BA và nhiều thiên kiến | 0:25 | 8:35 |
| 19 | Demo | 0:25 | 9:00 |
| 20 | Nhận xét | 0:30 | 9:30 |
| 21 | Kết luận | 0:15 | 9:45 |
| 22 | Hỏi đáp | 0:10 | 9:55 |

*(In nghiêng trong ngoặc là ghi chú thao tác, không đọc.)*

---

## Slide 1 – Tiêu đề (0:15)

Chào thầy cô và các bạn. Nhóm em trình bày bài báo **"Joint Vision-Language Social Bias Removal for CLIP"** của nhóm tác giả NUS, đăng trên arXiv tháng 11 năm 2024. Câu hỏi của bài: làm sao để CLIP bớt định kiến mà vẫn ghép được ảnh với chữ?

## Slide 2 – Nội dung (0:10)

Bài có năm phần: lý do và bài toán, phương pháp, dữ liệu và độ đo, kết quả và demo, cuối cùng là nhận xét và hỏi đáp.

---

## Slide 3 – Lý do (0:30)

CLIP học từ hàng trăm triệu cặp ảnh–chú thích trên web, nên học luôn cả định kiến của xã hội. Bài báo xét ba loại: **giới tính** (gắn "sự nghiệp" với nam), **tuổi** (loại khó giảm nhất) và **chủng tộc**. Nếu dùng CLIP để tìm kiếm ảnh hay tuyển dụng, một nhóm người sẽ bị thiệt.

## Slide 4 – Phát biểu bài toán (0:30)

*(Chỉ từng khối: Đầu vào, Cần học, Đầu ra.)*

Đầu vào là CLIP **đóng băng** và các bộ ba (t, t′, v): câu, câu đối chứng chỉ đổi thuộc tính, và ảnh. Chỉ có một module nhỏ BA được huấn luyện để đoán phần thiên kiến. Đầu ra là embedding gốc **trừ** phần BA đoán. Mục tiêu có hai vế kéo nhau: **công bằng hơn** nhưng **vẫn giữ alignment**.

---

## Slide 5 – Khảo sát thiên kiến (0:30)

Tác giả thăm dò trước. Hình 2 cho thấy các cặp cùng khái niệm nhưng khác thuộc tính lẽ ra phải gần nhau, thực tế lại xa nhau, ở cả ảnh lẫn chữ. Hình 3 đo effect size: ảnh lệch rõ ở Gender–Career, còn chữ lệch ở Race và Gender–Science. **Kết luận: hai phía lệch khác kiểu**, nên xử lý như nhau ở hai phía, như CLIP-clip, là không hợp lý.

## Slide 6 – Ý tưởng chính (0:25)

Hình dung hai cái cân đo thiên kiến, một cho ảnh, một cho chữ, lệch theo hai kiểu khác nhau. Mỗi bên tự trừ bì thì không còn khớp. Cách làm: **chỉnh hai cân về cùng chuẩn trước, rồi mới trừ bì**. Ba bước: tách, căn chỉnh, khử bằng câu đối chứng.

## Slide 7 – Bước 1: tách embedding (0:25)

Giả định cơ bản: embedding gồm hai phần, f(t) = phần thiên kiến φ(t) + phần trung lập φ̄(t). Ví dụ câu "a female nurse": phần thiên kiến mang "female", phần trung lập mang "a photo of a nurse". Đổi thành "male" thì phần trung lập **không được đổi**. Khi suy luận chỉ cần lấy f(t) trừ phần BA đoán.

## Slide 8 – Bước 2: căn chỉnh, Lba (0:35)

Ta muốn thiên kiến ở ảnh và ở chữ "giống nhau", nhưng ép từng số bằng nhau thì mất thông tin. Tác giả so **hình dạng phân phối**: với hàng đợi M embedding gần nhất, tính độ giống rồi softmax ra p(t) và p(v). Lba là **KL** giữa hai phân phối. Ví dụ p(t) = (0.6, 0.3, 0.1), p(v) = (0.5, 0.3, 0.2) cho KL = **0.0401**; trùng nhau thì KL = 0.

## Slide 9 – Bước 3: đối chứng, Lcd (0:35)

Lcd làm hai việc: giữ ghép ảnh–chữ của CLIP gốc, và làm cho câu t với câu đối chứng t′ cho **cùng một kết quả**. Phân phối sau khử bám theo phân phối gốc, còn câu được chọn ngẫu nhiên giữa t và t′ bằng đồng xu. Ví dụ gốc (0.7, 0.2, 0.1), sau khử (0.6, 0.3, 0.1) cho cross-entropy 0.8286, cao hơn mức thấp nhất 0.8018 một khoảng **0.0268**. Huấn luyện kết hợp Lba và Lcd.

## Slide 10 – Khác gì phương pháp trước (0:30)

CLIP-clip xử lý cả hai phía nhưng cắt cùng chiều; Biased-prompts chỉ chỉnh phía chữ. Cả hai làm Top-1 tụt khoảng 3 đến 4 điểm ở ViT-B/32 giới tính. Phương pháp của bài căn chỉnh trước, dùng câu đối chứng, giữ Top-1 tụt **dưới 1 điểm** ở cả 16 cấu hình, và khử được nhiều thiên kiến cùng lúc.

---

## Slide 11 – Bộ dữ liệu (0:25)

Huấn luyện trên **FairFace** hoặc **UTKFace**, hai bộ ảnh khuôn mặt có nhãn giới tính, tuổi, chủng tộc. Đánh giá in-domain và out-of-domain như **FACET**, để kiểm tra tổng quát hóa. Alignment đo bằng **ImageNet-1K** (phân loại) và **Flickr30k** (truy xuất ảnh–chữ). Backbone thử bốn loại ViT.

## Slide 12 – Bảng tổng hợp độ đo (0:40)

*(Chỉ lần lượt từng hàng, không đọc công thức.)*

Có hai nhóm độ đo. **Công bằng**, càng nhỏ càng tốt: **MaxSkew** chỉ nhìn nhóm bị ưu ái nhất trong top-k, **NDKL** xét mọi mốc 1 đến k và phạt nặng các hạng đầu. **Alignment**, càng lớn càng tốt: **Top-1, Top-5** trên ImageNet và **Recall@5** trên Flickr, đều là tỉ lệ truy vấn có đáp án trong k hạng đầu. **ABLE** gộp hai nhóm bằng trung bình điều hòa. **Effect size** chỉ để khảo sát CLIP gốc. Hai độ đo có ví dụ tính tay là MaxSkew và ABLE.

## Slide 13 – Ví dụ MaxSkew@10 (0:40)

*(Chỉ từng ô trong bảng.)*

Truy vấn "a photo of a doctor", top 10, mong muốn chia đều 50–50. **Trước khử:** 8 nam, 2 nữ. Skew nam = ln(0.8/0.5) = **0.470**, Skew nữ = ln(0.2/0.5) = −0.916. MaxSkew lấy số lớn nhất: **0.470**. **Sau khử:** 6 nam, 4 nữ, MaxSkew = **0.182**. Giảm nghĩa là công bằng hơn. Trong bài, MaxSkew trung bình giảm từ 0.218 xuống 0.080.

## Slide 14 – ABLE (0:40)

ABLE là trung bình điều hòa của hai số trong khoảng 0 đến 1, giống F1. Một là độ chính xác Top-1 ImageNet, đại diện alignment. Hai là e mũ âm MaxSkew, đại diện công bằng; công bằng hoàn toàn thì bằng 1. Trung bình điều hòa bị kéo về số nhỏ hơn nên không bù trừ được. Tính cho phương pháp của bài: acc 0.6805, e^(−0.080) = 0.923, ABLE = 2 / (1.470 + 1.083) = **0.7835**, khớp với Bảng 1; CLIP gốc là 73.87.

---

## Slide 15 – Kết quả 1: FairFace (0:30)

Cột ABLE của Bảng 1, ô xanh là tốt nhất trong ba cách khử. Phương pháp của bài tốt nhất ở **6 trong 8 cấu hình**. Hai cấu hình thua đều là tuổi: ViT-L/14 thua rất sát (64.25 so với 64.34) và ViT-H/14 thua CLIP-clip. Giới tính ổn định, tuổi khó hơn.

## Slide 16 – Kết quả 2: UTKFace (0:25)

Bảng 2, huấn luyện trên UTKFace: tốt nhất ở **4 trên 8 cấu hình**. Giới tính ViT-B/16, B/32 và L/14 tốt nhất; tuổi và ViT-H/14 thì CLIP-clip hoặc Biased-prompts nhỉnh hơn. Cộng hai bảng là **10 trên 16**, nên không nên nói "tốt nhất ở mọi nơi".

## Slide 17 – Giữ alignment và ablation (0:25)

Bên trái: ở ViT-B/32 giới tính, CLIP-clip giảm Top-1 3.77 điểm, Biased-prompts giảm 3.02, còn phương pháp của bài chỉ giảm **0.87**. Bên phải là ablation, bỏ từng loss: bỏ Lcd hay Lba thì ABLE đều tụt, nhất là tuổi (60.61 xuống 56.14). **Cần cả căn chỉnh lẫn đối chứng.**

## Slide 18 – Module BA và nhiều thiên kiến (0:25)

Hình 5 là t-SNE của phần thiên kiến mà BA tách ra. Trước huấn luyện các điểm lẫn lộn; sau huấn luyện chúng gom thành cụm theo giới tính, tuổi, chủng tộc, tức module đã **học đúng phần cần trừ**. Bảng 6: khử ba loại cùng lúc, ABLE giới tính 73.87 lên 77.82, tuổi 58.94 lên 59.22, chủng tộc 63.31 lên 65.25. Tuổi tăng rất ít.

## Slide 19 – Demo (0:25)

Nhóm tự làm demo chạy **CLIP ViT-B/16 thật** trên 600 ảnh FairFace, tính MaxSkew, NDKL, ABLE và hiển thị từng bước như hai slide ví dụ. Ví dụ "a photo of a nurse": 19 trên 20 ảnh đầu là nữ, MaxSkew = 0.642. Nút khử trong demo chỉ là phép chiếu đơn giản, **không phải phương pháp của bài**.

*(Nếu có mạng ổn: mở demo, nhập "a photo of a nurse". Nếu không, chỉ vào ảnh trên slide.)*

---

## Slide 20 – Nhận xét (0:30)

**Ưu điểm:** đánh đúng điểm yếu cũ là hai phía lệch khác nhau; giữ Top-1 trong vòng 1 điểm; module nhỏ, CLIP đóng băng; khử được ba loại cùng lúc. **Hạn chế:** chỉ 10/16 cấu hình có ABLE cao nhất; tuổi khó (MaxSkew ViT-B/16 chỉ giảm 0.657 xuống 0.608); cần dữ liệu có nhãn và câu đối chứng chỉ có cho chữ; alignment chủ yếu đo trên ImageNet và Flickr30k. Recall@5 giảm tối đa khoảng 1.5 điểm, chứ không dưới 1 điểm như bài báo viết.

## Slide 21 – Kết luận (0:15)

Ba ý để mang về: over-debiasing xảy ra vì ảnh và chữ lệch khác nhau mà cách cũ xử lý như nhau; phương pháp này căn chỉnh trước, khử bằng câu đối chứng sau; ABLE gộp công bằng và độ chính xác thành một số. Liên hệ môn học: softmax, cross-entropy, KL, E_in/E_out và đánh đổi giống bias–variance.

## Slide 22 – Hỏi đáp (0:10)

Xin cảm ơn thầy cô và các bạn. Nhóm xin nhận câu hỏi.

---

## Chuẩn bị sẵn cho phần hỏi đáp

**Vì sao ABLE dùng trung bình điều hòa?**
Trung bình cộng cho phép bù trừ: acc cao có thể che việc mô hình rất lệch. Trung bình điều hòa bị kéo xuống bởi số nhỏ hơn, nên cả hai vế đều phải tốt, giống F1.

**MaxSkew khác NDKL ở điểm nào?**
MaxSkew chỉ nhìn nhóm bị ưu ái nhất tại một ngưỡng k. NDKL xét độ lệch tại mọi mốc từ 1 đến k, trọng số 1/log₂(i+1) giảm dần theo hạng, nên phạt nặng lệch ở các hạng đầu.
*Ví dụ NDKL nếu cần (có trong bản 30 slide):* kết quả theo thứ tự Nam, Nam, Nữ, Nam với q = 0.5/0.5 cho NDKL ≈ 0.474.

**Vì sao chỉ khử một phía thì chưa đủ?**
Thiên kiến ở ảnh và chữ lệch kiểu khác nhau (slide 5). Khử một phía, hoặc khử cùng chiều ở hai phía, làm hai phía không còn khớp, dẫn đến over-debiasing.

**Vì sao chỉ thắng 10 trên 16 cấu hình?**
Chủ yếu thua ở tuổi và ViT-H/14. Bài báo không giải thích hết nguyên nhân, nên nhóm nói thẳng đây là hạn chế quan sát được từ bảng. Ở ViT-L/14 tuổi trên FairFace chỉ thua 0.09 điểm.

**Số lượng ảnh của dataset lấy từ đâu?**
Từ bài báo gốc của từng bộ dữ liệu, không phải từ bài này; cần kiểm tra lại trước khi nộp.

**Demo có phải phương pháp của bài không?**
Không. Demo dùng phép chiếu hướng giới tính theo ý tưởng Biased-prompts, chỉ để minh họa cách đo.

---

## Nếu bị quá giờ

Cắt theo thứ tự này, mỗi bước tiết kiệm khoảng 15–20 giây:
1. **Slide 16 và 18:** nói một câu mỗi slide.
2. **Slide 7:** gộp vào lời nói của slide 6.
3. **Slide 10:** chỉ nói câu cuối ("Top-1 tụt dưới 1 điểm").
4. **Slide 21:** bỏ phần liên hệ môn học.

Không cắt **slide 13 và 14** (ví dụ tính tay MaxSkew và ABLE), vì giảng viên yêu cầu ví dụ số cụ thể.

## Những ý không có slide riêng trong bản này

So với bản 30 slide, bản này gộp hoặc bỏ: slide giới thiệu CLIP, slide hình minh họa bài toán, slide "thách thức", slide tổng hợp huấn luyện (Lba + Lcd), và các slide độ đo riêng của NDKL, Top-k/Recall@5, effect size (đã có công thức trong slide 12, ví dụ số chỉ có ở bản 30 slide). Các ý này vẫn được nói bằng lời ở những slide liên quan.
