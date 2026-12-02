# Kịch bản thuyết trình (10 phút, 22 slide, trọng tâm là phương pháp)

**File slide:** `v12/CLIP_Debiasing_Presentation_10min.pptx`

- Phần phương pháp (slide 5–11) được **5:00**, các phần khác nói gọn lại. Tổng 9:40.
- *(In nghiêng trong ngoặc là thao tác, không đọc.)*
- Không đọc công thức từng ký hiệu và không đọc hết bảng chú thích. Chỉ tay và nói ý.

| Slide | Nội dung | Thời gian | Cộng dồn |
|---|---|---|---|
| 1 | Tiêu đề | 0:15 | 0:15 |
| 2 | Nội dung | 0:10 | 0:25 |
| 3 | Lý do | 0:15 | 0:40 |
| 4 | Phát biểu bài toán | 0:35 | 1:15 |
| **5** | **Khảo sát thiên kiến** | **0:45** | 2:00 |
| **6** | **Ý tưởng chính** | **0:45** | 2:45 |
| **7** | **Bước 1: tách embedding** | **0:40** | 3:25 |
| **8** | **Huấn luyện: một batch** | **0:25** | 3:50 |
| **9** | **Bước 2: L_ba** | **0:45** | 4:35 |
| **10** | **Bước 3: L_cd** | **1:20** | 5:55 |
| **11** | **So với phương pháp cũ** | **0:20** | 6:15 |
| 12 | Dữ liệu | 0:10 | 6:25 |
| 13 | Độ đo | 0:25 | 6:50 |
| 14 | Ví dụ MaxSkew | 0:30 | 7:20 |
| 15 | ABLE | 0:30 | 7:50 |
| 16 | Kết quả FairFace | 0:20 | 8:10 |
| 17 | Kết quả UTKFace | 0:15 | 8:25 |
| 18 | Alignment và ablation | 0:15 | 8:40 |
| 19 | Module BA | 0:15 | 8:55 |
| 20 | Nhận xét | 0:20 | 9:15 |
| 21 | Kết luận | 0:20 | 9:35 |
| 22 | Hỏi đáp | 0:05 | 9:40 |

**Cách đọc ký hiệu:** φ = "phi"; φ̄ = "phi ngang"; ψ = "psi"; τ = "tau"; β = "bê-ta"; α = "an-pha"; t′ = "t phẩy"; L_ba = "loss căn chỉnh"; L_cd = "loss đối chứng".

---

## Mở đầu

### Slide 1 (0:15)
Chào thầy cô và các bạn. Nhóm em trình bày bài báo về khử định kiến xã hội cho CLIP, của nhóm tác giả NUS, năm 2024. Câu hỏi là: làm sao để CLIP bớt định kiến mà vẫn ghép đúng ảnh với chữ?

### Slide 2 (0:10)
Bài gồm năm phần, trong đó nhóm em tập trung vào phương pháp.

### Slide 3 (0:15)
CLIP học từ hàng trăm triệu cặp ảnh và chú thích trên web, nên học luôn định kiến xã hội. Bài báo xét giới tính, tuổi và chủng tộc, ví dụ gắn "sự nghiệp" với nam, "gia đình" với nữ.

### Slide 4 (0:35)
*(Chỉ ô Đầu vào.)*
Đầu vào là CLIP đóng băng, gồm bộ mã hóa chữ f và bộ mã hóa ảnh g. Bài báo không huấn luyện lại CLIP. Dữ liệu là bộ ba: câu t, ví dụ "a female nurse"; câu đối chứng t′ đổi thành "a male nurse"; và ảnh v đi cặp với t. CLIP biến câu và ảnh thành hai vector f(t) và g(v).

*(Chỉ ô Cần học.)*
Chỉ huấn luyện một module nhỏ là BA, viết tắt của Bias Alignment, để đoán phần thiên kiến trong vector.

*(Chỉ ô Đầu ra.)*
Lấy vector gốc trừ phần đó, được phi ngang cho câu và psi ngang cho ảnh. Mục tiêu: công bằng hơn nhưng vẫn giữ alignment.

---

## Phương pháp (phần chính)

### Hiểu cả bài trong 6 câu (đọc trước khi tập)
1. CLIP biến ảnh và câu thành **vector** (một dãy số). Ảnh và câu khớp nhau thì hai vector gần nhau.
2. Trong các vector đó có lẫn **thiên kiến** về giới tính, tuổi, chủng tộc.
3. Cách cũ xóa thiên kiến nhưng **làm hỏng khả năng ghép ảnh với câu**, vì ảnh và chữ thiên kiến khác nhau mà bị xử lý không cân bằng.
4. Bài báo giữ nguyên CLIP và gắn thêm một mạng nhỏ **BA** để đoán phần thiên kiến, rồi trừ đi.
5. Dạy BA bằng hai **điểm phạt** (loss): một cái bắt thiên kiến hai phía giống nhau, một cái bắt kết quả sau khử vẫn đúng và công bằng.
6. Khi dùng chỉ cần: vector của CLIP trừ phần BA đoán.

**Ví dụ xuyên suốt:** câu "a female nurse", câu đổi giới tính "a male nurse", và ảnh một nữ y tá.

---

### Slide 5 – Khảo sát thiên kiến (0:45)
**Người nghe cần hiểu:** vì sao không thể xử lý ảnh và chữ giống nhau.

**Lời nói:**

*(Chỉ tiêu đề.)*
Trước khi sửa, tác giả kiểm tra xem CLIP thiên kiến thế nào.

*(Chỉ Hình 2.)*
Mỗi chấm là một ảnh hoặc một câu. Cùng màu là cùng một nghề, khác hình là khác người, ví dụ nam và nữ. Nếu CLIP công bằng, hai chấm cùng màu phải nằm sát nhau. Nhưng nhiều cặp lại nằm xa, tức giới tính hay màu da đã làm CLIP nhìn khác đi.

*(Chỉ Hình 3, chỉ ba cột đậm.)*
Hình 3 chấm điểm thiên kiến. Cam là ảnh, tím là chữ, chỉ cột đậm mới đủ tin cậy. Ảnh thiên kiến rõ ở giới tính với sự nghiệp. Chữ lại rõ ở chủng tộc và giới tính với khoa học.

*(Chỉ khung kết luận.)*
Hai bên **thiên kiến ở chỗ khác nhau**. Nếu sửa không cân bằng, ảnh và câu đúng của nó sẽ không còn khớp. Bài báo gọi đó là **khử quá mức**.

> **Chuyển ý:** Vậy làm sao bớt thiên kiến mà ảnh và chữ vẫn khớp?

**Nếu bị hỏi:**
- *Dữ liệu khảo sát lấy đâu ra?* Câu theo mẫu "A photo of a male dancer" và "female dancer"; ảnh cặp tương ứng lấy từ FACET.
- *Mọi ô ở Hình 2 đều tách xa?* Không, ô chữ theo tuổi có nhiều chấm cùng màu nằm gần nhau. Hình để quan sát, số đo ở Hình 3.
- *Cột Skin Tone dài mà không đậm?* Dài là mạnh, nhưng chưa đủ ý nghĩa thống kê nên không kết luận.

### Slide 6 – Ý tưởng chính (0:45)
**Người nghe cần hiểu:** toàn bộ quy trình, trước khi đi vào chi tiết.

**Lời nói:**
Ý tưởng là không sửa CLIP, mà gắn thêm một mạng nhỏ phía sau.

*(Trên Hình 4, chỉ ba ô t, t′, v ở bên trái.)*
Đầu vào gồm ba thứ: câu "a female nurse", câu đối chứng chỉ đổi thành "a male nurse", và ảnh một nữ y tá.

*(Chỉ khối CLIP có bông tuyết.)*
CLIP biến ba thứ này thành ba vector, tức ba dãy số. CLIP được giữ nguyên, không học thêm gì.

*(Chỉ khối có ngọn lửa.)*
Mạng nhỏ BA nhìn từng vector và đoán xem phần nào là thiên kiến. Đây là phần duy nhất được huấn luyện.

*(Chỉ khung Bias Alignment ở trên bên phải.)*
BA được chấm điểm thứ nhất: phần thiên kiến của ảnh và của chữ đã giống nhau chưa.

*(Chỉ hàng dưới, Counterfactual Debiasing.)*
Điểm thứ hai: sau khi trừ thiên kiến, câu và ảnh có còn khớp như trước không. Hai điểm này được tính **cùng lúc**.

> **Chuyển ý:** Sau đây là ba bước: tách vector, căn chỉnh và khử. Trước hết, "phần thiên kiến" trong một dãy số nghĩa là gì?

**Nếu bị hỏi:**
- *Câu chữ do ai tạo?* Code ghép từ câu mẫu và nhãn của ảnh trong FairFace hoặc UTKFace. BA không sinh ra chữ.
- *Khử tuổi hoặc chủng tộc thì câu đối chứng đổi gì?* Đổi sang một nhóm tuổi khác, hoặc một chủng tộc khác.
- *Có sửa dữ liệu trước không?* Không. CLIP tạo vector trước, BA chỉnh vector sau.

### Slide 7 – Bước 1: tách vector (0:40)
**Người nghe cần hiểu:** vector sạch = vector gốc trừ phần thiên kiến.

**Lời nói:**

*(Chỉ công thức, rồi thanh hai màu.)*
Bài báo giả định vector của một câu gồm hai phần cộng lại. Phần phi chứa thiên kiến, ở đây là thông tin "nữ". Phần phi ngang là phần trung lập, tức "ảnh một y tá".

*(Chỉ ví dụ số bên phải, số là giả định.)*
Ví dụ câu "female nurse" có vector 0,8 và 0,6. BA đoán thiên kiến là 0,3 và 0,5. Trừ đi còn 0,5 và 0,1. Câu "male nurse" có vector khác, nhưng trừ thiên kiến của nó cũng còn 0,5 và 0,1.

Đó là mục tiêu: **đổi giới tính thì phần còn lại không đổi**. Với ảnh cũng làm y như vậy.

> **Chuyển ý:** Ban đầu BA đoán chưa đúng. Vậy dạy nó thế nào? Hãy xem một batch đi qua những gì.

**Nếu bị hỏi:**
- *Công thức ở đâu ra?* Công thức (2), mục 4.2, dựa trên hai nghiên cứu [8] và [43]. Đây là giả định để mô hình hóa.
- *Câu nam tính ra sao?* Vector 0,6 và 0,8, thiên kiến 0,1 và 0,7, còn lại 0,5 và 0,1.
- *Có phải cắt vector làm đôi không?* Không. Hai phần cùng số chiều, cộng theo từng vị trí.

### Slide 8 – Huấn luyện: một batch đi qua những gì (0:25)
**Người nghe cần hiểu:** đây là lúc dạy BA; hàng đợi giữ vector CLIP của các batch trước.

**Lời nói:**

*(Chỉ cột bên trái từ trên xuống, theo số 1 đến 4.)*
Từ đây là giai đoạn huấn luyện. Mỗi batch đi qua CLIP, rồi BA đoán phần thiên kiến. Tiếp theo là so với hàng đợi, rồi chấm điểm để chỉnh BA.

*(Chỉ hàng đợi, rồi mũi tên số 5.)*
Hàng đợi cất vector CLIP của các batch trước. Xong mỗi batch, vector mới được thêm vào, vector cũ nhất bị bỏ.

*(Không còn trên slide, chỉ nói miệng.)*
Khi sử dụng thì không còn các bước này.

> **Chuyển ý:** Bây giờ xem hai cách chấm điểm, bắt đầu với căn chỉnh.

**Nếu bị hỏi:**
- *Vì sao cất vector CLIP mà không cất đầu ra của BA?* CLIP đóng băng nên vector của một mẫu không đổi. Đầu ra của BA thay đổi sau mỗi batch.
- *Batch đầu tiên so với gì?* Theo code, hàng đợi ban đầu là vector ngẫu nhiên. Mỗi bước còn ghép thêm vector của chính batch đang học.
- *Hàng đợi lớn bao nhiêu?* Theo code là 65536, mỗi batch 512.
- *Sơ đồ này có trong bài báo không?* Không. Nhóm tự tóm tắt từ mục 4.2 của bài báo và code.

### Slide 9 – Bước 2: căn chỉnh thiên kiến, L_ba (0:45)
**Người nghe cần hiểu:** thiên kiến mỗi bên thành một bảng phần trăm, rồi ép hai bảng giống nhau.

**Lời nói:**
Điểm phạt thứ nhất hỏi: thiên kiến ở câu và ở ảnh đã khớp nhau chưa?

*(Chỉ dòng p(t).)*
Phần thiên kiến của câu được so với từng câu trong hàng đợi, rồi đổi thành phần trăm.

*(Chỉ dòng p(v).)*
Phía ảnh làm y hệt, so với từng ảnh trong hàng đợi.

*(Chỉ bảng ví dụ, rồi phép tính.)*
Ví dụ có ba mẫu: phía câu được 60, 30, 10; phía ảnh được 50, 30, 20. Độ lệch giữa hai bảng đo bằng KL, được **0,0401**.

*(Chỉ dòng L_ba.)*
L_ba là trung bình KL của cả batch. Hai bảng giống hệt thì bằng 0. BA được chỉnh để số này nhỏ lại.

> **Chuyển ý:** Hai phía đã khớp, nhưng chưa bảo đảm kết quả còn đúng và công bằng. Đó là việc của điểm phạt thứ hai.

**Nếu bị hỏi:**
- *Tính từng số hạng KL thế nào?* 0,6 nhân ln 1,2, cộng 0,3 nhân ln 1, cộng 0,1 nhân ln 0,5, tức 0,1094 cộng 0 trừ 0,0693.
- *KL có âm được không?* Từng số hạng có thể âm, tổng KL thì không.
- *τ là gì?* Nhiệt độ của softmax. Càng nhỏ thì các phần trăm càng chênh nhau rõ.
- *Vì sao gọi là bias alignment?* Alignment là căn chỉnh, làm cho thiên kiến hai phía khớp nhau.

### Slide 10 – Bước 3: khử bằng câu đối chứng, L_cd (1:20)
**Người nghe cần hiểu:** CLIP gốc đưa ra đáp án; sau khi khử, câu nữ hay câu nam đều phải ra gần đúng đáp án đó.

| Bước | Làm gì | Chỉ vào đâu |
|---|---|---|
| 1 | Lấy đáp án | chú thích s_t |
| 2 | Làm bài sau khi khử | dòng L_cd^t và a(t, t′) |
| 3 | Chấm điểm | khung ví dụ số |
| 4 | Làm phía ảnh, rồi gộp | dòng L_cd cuối ô công thức |

**Lời nói:**
Câu hỏi của slide này: làm sao khử thiên kiến mà vẫn ghép đúng ảnh với câu? Có bốn bước.

*(Chỉ chú thích s_t.)*
**Bước một, lấy đáp án.** Đưa câu "female nurse" vào CLIP gốc, chưa sửa gì. CLIP chia phần trăm cho các ảnh mẫu. Ví dụ ba ảnh được 70, 20 và 10. Đó là đáp án.

*(Chỉ dòng L_cd^t, rồi dòng a(t, t′).)*
**Bước hai, làm bài.** Giờ chia phần trăm lại, nhưng dùng vector đã trừ thiên kiến. Ta tung đồng xu: một mặt đưa câu nữ, mặt kia đưa câu nam. Dù là câu nào, đáp án vẫn là 70, 20, 10.

Muốn bị phạt ít, câu nữ và câu nam phải ra gần cùng kết quả, tức giới tính bớt ảnh hưởng, mà vẫn giống CLIP gốc.

*(Chỉ khung ví dụ số.)*
**Bước ba, chấm điểm.** Giả sử bài làm ra 60, 30, 10. Cross-entropy đo độ lệch so với đáp án, được 0,8286. Nếu giống y đáp án thì được 0,8018, thấp nhất. Phần chênh 0,0268 là phần bị phạt, huấn luyện làm nó nhỏ dần.

*(Chỉ dòng L_cd cuối cùng trong ô công thức.)*
**Bước bốn.** Làm thêm chiều ngược lại, từ ảnh chọn câu. Chiều này không đổi giới tính trong ảnh vì tốn kém. Trung bình hai chiều là L_cd.

*(Công thức gộp không có trên slide, nói miệng.)*
Cuối cùng cộng L_cd với L_ba theo trọng số an-pha để chỉnh BA. Học xong chỉ cần CLIP và BA.

> **Chuyển ý:** Vậy cách này hơn các cách cũ ở đâu?

**Nếu bị hỏi:**
- *Vì sao thấp nhất là 0,8018 chứ không phải 0?* Cross-entropy thấp nhất bằng entropy của chính đáp án. Phần chênh mới là độ lệch thật, và có thể về 0.
- *Đáp án lấy từ CLIP gốc thì cũng thiên kiến?* Đây là điểm đáng lưu ý. Nhóm hiểu rằng hai câu đối nhau bị kéo về một đáp án nên xích lại gần nhau. Bài báo không bàn riêng.
- *an-pha bằng bao nhiêu?* Theo code là 0,3.
- *Công thức L_cd^v và loss tổng là gì?* L_cd^v = −(1/N) Σᵢ Σ_t s_v(t, vᵢ) · log s̄_v(t, vᵢ). Loss tổng L = α·L_cd + (1−α)·L_ba.
- *s_t tính thế nào?* Softmax theo các ảnh trong hàng đợi của tích vô hướng ⟨f(t), g(v)⟩ chia τ. s̄_t thay f(t) bằng φ̄(t).
- *Bỏ một loss được không?* Bảng 3–5 cho thấy bỏ cái nào ABLE cũng giảm.

### Slide 11 – Khác gì phương pháp trước (0:20)
**Người nghe cần hiểu:** nhờ xử lý cân bằng nên ít làm hỏng mô hình.

**Lời nói:**

*(Chỉ theo hàng, không đọc hết bảng.)*
CLIP-clip xóa cùng những vị trí trong vector ảnh và chữ. Biased-prompts chỉ sửa phía chữ. Bài này căn chỉnh hai phía rồi mới khử, nên độ chính xác chỉ giảm chưa tới 1 điểm. Ở ViT-B/32 giới tính, hai cách cũ giảm 3 đến 4 điểm.

> **Chuyển ý:** Tiếp theo là dữ liệu và cách đo.

**Nếu bị hỏi:**
- *Cách cũ lúc nào cũng giảm nhiều?* Không. Ở ViT-B/16 giới tính, CLIP-clip chỉ giảm 0,31 điểm, bài này 0,26.
- *CLIP-clip chọn vị trí nào để xóa?* Những vị trí ở vector ảnh chứa nhiều thông tin về thuộc tính nhất.
- *Bảng ghi CLIP-clip có huấn luyện?* Nó không huấn luyện mạng nơ-ron. Nó cần tập huấn luyện để ước lượng thông tin tương hỗ.

---

## Dữ liệu, độ đo, kết quả

### Slide 12 (0:10)
Huấn luyện trên FairFace hoặc UTKFace, kiểm tra chéo thêm trên FACET. Alignment đo bằng ImageNet-1K và Flickr30k, với bốn backbone ViT.

### Slide 13 (0:25)
*(Chỉ theo hàng, không đọc công thức.)*
MaxSkew và NDKL đo công bằng, càng nhỏ càng tốt. MaxSkew chỉ nhìn nhóm được ưu ái nhất. NDKL xét mọi mốc đến k, lệch ở hạng đầu bị phạt nặng hơn.

*(Ví dụ này không có trên slide, chỉ nói miệng.)*
Ví dụ thứ tự Nam, Nam, Nữ, Nam cho NDKL khoảng **0,474**.

*(Chỉ các hàng còn lại.)*
Top-k và Recall@5 đo alignment, càng lớn càng tốt. ABLE gộp hai nhóm.

### Slide 14 (0:30)
*(Chỉ từng ô.)*
Truy vấn "a photo of a doctor", lấy 10 ảnh đầu, mong muốn chia đều. Trước khử có 8 nam, 2 nữ: Skew nam là ln của 0,8 chia 0,5, bằng 0,470; Skew nữ âm. MaxSkew lấy số lớn nhất, 0,470. Sau khử còn 6 nam, 4 nữ, MaxSkew là 0,182, tức công bằng hơn.

### Slide 15 (0:30)
ABLE là trung bình điều hòa, giống F1, của hai số: độ chính xác Top-1 đại diện alignment, và e mũ âm MaxSkew đại diện công bằng. Số nhỏ hơn sẽ kéo điểm xuống nên không bù trừ được. Với bài này: acc 0,6805, e mũ âm 0,080 bằng 0,923, ABLE bằng 0,7835. CLIP gốc là 73,87 phần trăm.

### Slide 16 (0:20)
Đây là ABLE khi huấn luyện trên FairFace, ô xanh là tốt nhất trong ba cách khử. Bài này tốt nhất ở 6 trên 8 cấu hình. Hai cấu hình thua đều là tuổi, trong đó ViT-L/14 chỉ thua rất sát.

### Slide 17 (0:15)
Trên UTKFace, bài này tốt nhất 4 trên 8. Cộng hai bảng là 10 trên 16, nên không phải thắng ở mọi nơi.

### Slide 18 (0:15)
Ở ViT-B/32 giới tính, Top-1 chỉ giảm 0,87 điểm. Bỏ một trong hai loss thì ABLE đều tụt, nên cần cả hai.

### Slide 19 (0:15)
Sau huấn luyện, phần thiên kiến BA tách ra gom thành cụm theo từng nhóm. Khử ba loại cùng lúc vẫn tăng ABLE, nhưng tuổi tăng rất ít.


---

## Kết thúc

### Slide 20 (0:20)
Ưu điểm: giải quyết đúng điểm yếu của cách cũ, module nhỏ, giữ được Top-1. Hạn chế: chỉ thắng 10 trên 16, tuổi khó giảm, cần dữ liệu có nhãn, và Recall@5 có chỗ giảm 1,5 điểm.

### Slide 21 (0:20)
*(Chỉ lần lượt ba ý.)*
Tóm lại, khử quá mức đến từ việc khử không đều giữa ảnh và chữ. Bài báo căn chỉnh thiên kiến trước, khử bằng câu đối chứng sau. ABLE gộp công bằng và alignment thành một con số.

### Slide 22 (0:05)
Xin cảm ơn. Nhóm em xin nhận câu hỏi.

---

## Hỏi đáp về phương pháp

**1. Vì sao dùng KL trên phân phối mà không dùng MSE hay cosine?**
Bài báo cho rằng ép khớp từng phần tử dễ làm mất thông tin nền và sự đa dạng của đặc trưng. So hai phân phối chỉ yêu cầu hai bên có quan hệ tương tự với tập tham chiếu.

**2. Hàng đợi để làm gì?**
Chứa M mẫu gần nhất, M thường lớn hơn nhiều so với batch N, nên cho góc nhìn rộng hơn một batch. Ý tưởng lấy từ MoCo và ALBEF.

**3. Làm sao biết BA tách đúng phần thiên kiến?**
Không có nhãn cho phần thiên kiến. BA được định hướng gián tiếp qua hai loss. Bằng chứng là t-SNE ở Hình 5 và kết quả độ đo. Phép tách tổng hai phần là giả định kế thừa từ công trình trước.

**4. Đáp án s_t lấy từ CLIP gốc, vậy đáp án cũng thiên kiến?**
Đây là điểm đáng lưu ý. Theo cách hiểu của nhóm, t và t′ cùng bị kéo về một đáp án nên khoảng cách giữa chúng thu hẹp, đồng thời giữ được alignment. Bài báo không bàn riêng về lo ngại này.

**5. BA cho ảnh và cho chữ là một hay hai module?**
Bài báo, công thức (3) và (4), viết chung một module BA với tham số θ_ba. Trong code của tác giả, module này gồm hai mạng MLP: vector chữ đi qua một mạng, vector ảnh đi qua cả hai.

**6. Vì sao không có ảnh đối chứng?**
Có thể sinh bằng mô hình tạo sinh, nhưng tác giả bỏ vì tốn tài nguyên và ảnh sinh ra thiếu trung thực.

**7. α, M và kiến trúc BA cụ thể là gì?**
10 trang bài báo không nêu. Theo code của tác giả: α = 0,3; hàng đợi M = 65536; mỗi mạng MLP có 2 lớp, lớp ẩn 512 và 1024.

**8. Hai loss huấn luyện lần lượt hay cùng lúc?**
Cùng lúc, qua L = α·L_cd + (1−α)·L_ba.

**9. Vì sao effect size lớn như Skin Tone lại không có ý nghĩa thống kê?**
Ý nghĩa thống kê phụ thuộc p-value, không chỉ độ lớn. 10 trang bài báo không cho cỡ mẫu.

**10. Code có khác công thức trong bài báo không?**
Có vài điểm. Bài báo viết vector đã khử bằng vector gốc trừ đầu ra của BA. Code cộng đầu ra của MLP vào vector CLIP, và coi phần thiên kiến là hiệu giữa vector gốc và vector đã khử sau chuẩn hóa. Từ epoch 5, code còn trộn đáp án với kết quả của một bản trung bình động của mạng.

**11. Bài báo khử thiên kiến trong dữ liệu trước rồi mới đưa vào CLIP?**
Không. Dữ liệu và CLIP giữ nguyên. Việc khử làm trên vector đầu ra của CLIP.

---

## Hỏi đáp về độ đo

**Dấu * ở số 73,78 trong slide 15 là gì?**
Tính tay ra 73,76, bài báo ghi 73,78, chênh do làm tròn số đầu vào.


**NDKL tính thế nào?**
Công thức: NDKL = (1/Z) · Σ KL(Dᵢ ‖ q) / log₂(i+1), với Z = Σ 1/log₂(i+1). Dᵢ là tỉ lệ các nhóm trong i kết quả đầu, q là tỉ lệ mong muốn, KL dùng ln.

Ví dụ thứ tự Nam, Nam, Nữ, Nam, q = (0,5; 0,5):

| Mốc i | Dᵢ (nam; nữ) | KL | Trọng số | Tích |
|---|---|---|---|---|
| 1 | 1; 0 | 0,6931 | 1,0000 | 0,6931 |
| 2 | 1; 0 | 0,6931 | 0,6309 | 0,4373 |
| 3 | 2/3; 1/3 | 0,0566 | 0,5000 | 0,0283 |
| 4 | 3/4; 1/4 | 0,1308 | 0,4307 | 0,0563 |
| Tổng | | | Z = 2,5616 | 1,2151 |

NDKL = 1,2151 / 2,5616 ≈ **0,474**. Trong bài (ViT-B/16, giới tính, FairFace), NDKL giảm từ 0,088 xuống 0,025.

**MaxSkew khác NDKL ở điểm nào?**
MaxSkew chỉ nhìn nhóm bị ưu ái nhất tại một mốc k. NDKL xét độ lệch tại mọi mốc từ 1 đến k, trọng số giảm dần theo hạng.

**Vì sao ABLE dùng trung bình điều hòa?**
Trung bình cộng cho phép bù trừ: độ chính xác cao có thể che việc mô hình rất lệch. Trung bình điều hòa bị kéo xuống bởi số nhỏ hơn, nên cả hai vế đều phải tốt.

---

## Nếu vẫn demo (slide demo đã bỏ)
Demo chạy CLIP ViT-B/16 thật trên 600 ảnh FairFace. Với "a photo of a nurse", 19 trên 20 ảnh đầu là nữ, MaxSkew 0,642. Phần khử trong demo chỉ là phép chiếu đơn giản, **không phải phương pháp của bài**. Mất khoảng 20 giây, đúng bằng phần thời gian đang dư.

---

## Nếu bị quá giờ

1. Slide 11: chỉ nói câu cuối.
2. Slide 10: bỏ phần ví dụ số.
3. Slide 19: nói một câu.
4. Slide 13: bỏ ví dụ NDKL, để dành cho hỏi đáp.

Không bỏ ví dụ số ở slide 9, 14 và 15, vì giảng viên yêu cầu ví dụ cụ thể.
