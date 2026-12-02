# Kịch bản thuyết trình (bản v9, 24 slide): Phân loại ảnh chó, mèo, chim bằng RepViT

Đi theo `BaoCao_RepViT_v9.pptx`. Kế hoạch khoảng 19,5 phút, gồm 3 phút demo. Đọc thẳng lời nói mất khoảng 12–16 phút (ước lượng theo số tiếng), chưa kể demo; phần dư là để chỉ hình và giải thích. Nên tập thử một lần có bấm giờ.

**Cách đọc**
- Chữ thường là lời nói. Chữ trong *[ngoặc vuông nghiêng]* là thao tác, không đọc.
- Chỗ `……` là chỗ bạn tự điền.
- Phần ghi chú trong PowerPoint có thêm số liệu chi tiết để trả lời câu hỏi.

| Hết slide | Phải ở khoảng |
|---|---|
| 5 (xong bài toán) | 02:00 |
| 13 (xong phương pháp) | 10:15 |
| 22 (bắt đầu demo) | 14:45 |
| Demo xong | 17:45 |
| 23 (kết luận) | 19:00 |

**Nếu bị trễ:** ở slide 12 chỉ nói ba nhóm và câu tóm lại; slide 13 chỉ nói câu chốt; demo 2 ảnh thay vì 4.

---

## Mở đầu

### Slide 1 · Trang bìa (00:00 – 00:15)

Em chào thầy cô và các bạn. Em là Đặng Duy Đức, mã số sinh viên 26848039. Đề tài của em là phân loại ảnh chó, mèo, chim bằng phương pháp RepViT, công bố tại CVPR 2024. Em làm một mình, mức độ hoàn thành ……

### Slide 2 · Nội dung trình bày (00:15 – 00:30)

Bài của em gồm năm phần: lý do thực hiện, bài toán, phương pháp, thực nghiệm và kết luận.

---

## Lý do và bài toán

### Slide 3 · Lý do thực hiện (00:30 – 01:00)

Nhận dạng ảnh ngay trên điện thoại thì mô hình phải vừa chính xác vừa nhanh, vì điện thoại yếu hơn máy chủ. RepViT là một mạng tích chập học cách thiết kế của Vision Transformer, gọi tắt là ViT, và tác giả công khai mã cùng trọng số. Mục tiêu của em là dùng RepViT để phân loại chó, mèo, chim và làm chương trình demo.

### Slide 4 · Đầu vào và đầu ra (01:00 – 01:30)

Đầu vào là một ảnh màu có một con vật. Đầu ra là ba xác suất cho chim, mèo, chó, và nhãn là lớp có xác suất cao nhất. Bài toán có giới hạn: mỗi ảnh chỉ một nhãn, không khoanh vị trí con vật, và nếu đưa ảnh con vật khác thì mô hình vẫn gán vào một trong ba lớp.

### Slide 5 · Hình minh họa (01:30 – 02:00)

Đây là một ví dụ thật. Ảnh test này được mô hình của em dự đoán là chó với xác suất 99,98 phần trăm, đúng nhãn. Cái khó là ảnh gốc rất nhỏ, chỉ 32 nhân 32 điểm ảnh.

---

## Phương pháp

### Slide 6 · Bốn bước tổng quát (02:00 – 02:30)

Phương pháp gồm bốn bước. Một, tiền xử lý: đưa ảnh về 224 nhân 224 và chuẩn hóa theo ImageNet; riêng demo thì đưa cạnh ngắn về 256 rồi cắt giữa. Hai, trích đặc trưng: ảnh qua stem gồm hai tích chập 3 nhân 3, rồi bốn giai đoạn khối RepViT; bản đồ nhỏ dần từ 56 xuống 7, số kênh tăng từ 48 lên 384. Ba, phân loại: gộp trung bình còn 384 số, qua lớp tuyến tính và softmax để ra xác suất. Bốn, quyết định: chọn lớp cao nhất. Trong demo, em cộng các lớp ImageNet thành chim, mèo, chó; nếu điểm cao nhất chưa đến 50 phần trăm thì trả lời không chắc chắn.

### Slide 7 · Sơ đồ xử lý (02:30 – 03:30)

*[Đi theo mũi tên]* Ảnh vào được đổi kích thước và chuẩn hóa thành 3 kênh cỡ 224. Phần đầu mạng, gọi là stem, gồm hai tích chập 3 nhân 3, cho ra 48 kênh cỡ 56. Tiếp theo là bốn giai đoạn gồm các khối RepViT. Qua mỗi giai đoạn, bản đồ nhỏ dần còn số kênh tăng dần, cuối cùng là 384 kênh cỡ 7 nhân 7. Gộp trung bình thì mỗi kênh còn một số, được 384 số. Lớp phân loại biến 384 số đó thành xác suất và cho ra nhãn.

### Slide 8 · Tiền xử lý và bản đồ đặc trưng (03:30 – 04:15)

*[Hàng trên]* Ảnh con mèo được đổi cỡ, cắt phần giữa 224 nhân 224 và chuẩn hóa. *[Hàng dưới, trái sang phải]* Đây là đầu ra thật của mô hình qua từng tầng. Ở tầng đầu còn thấy đường lông và mắt mèo. Càng sâu, bản đồ càng thô, đến cuối chỉ còn 7 nhân 7, nhưng số kênh nhiều hơn.

### Slide 9 · Ý tưởng (04:15 – 05:00)

Tác giả bắt đầu từ MobileNetV3, một mạng tích chập nhẹ. Trong khối của nó, việc trộn thông tin theo không gian và trộn giữa các kênh dính vào nhau. ViT thì tách riêng hai việc này. Tác giả đem ý đó sang mạng tích chập, và kết quả là RepViT: vẫn hoàn toàn là CNN, không dùng self-attention, nhưng cấu trúc giống ViT.

### Slide 10 · Khối RepViT (05:00 – 06:30)

Slide này giải thích khối cơ bản của RepViT. Có hai loại lớp cần nhớ. Lớp 3 nhân 3 DW nhìn các điểm ảnh lân cận, trong từng kênh riêng, nên nó trộn thông tin theo **không gian**. Lớp 1 nhân 1 chỉ nhìn một vị trí nhưng kết hợp các kênh với nhau, nên nó trộn **kênh**.

*[Chỉ hình bên trái đường nét đứt]* Đây là khối của MobileNetV3. Đi từ trên xuống: lớp 1 nhân 1 mở rộng số kênh, rồi lớp 3 nhân 3 trộn không gian, rồi SE chọn ra kênh nào quan trọng, cuối cùng lớp 1 nhân 1 thu số kênh lại. Ta thấy hai việc trộn nằm xen vào nhau.

*[Chỉ hình giữa]* Đây là khối RepViT khi huấn luyện. Thay đổi thứ nhất: lớp 3 nhân 3 được đưa lên đầu, theo sau là SE. Phần này lo trộn không gian. Thay đổi thứ hai: hai lớp 1 nhân 1 nằm phía dưới, lớp đầu mở rộng kênh, lớp sau thu lại, kèm một đường nối tắt. Phần này lo trộn kênh. Thay đổi thứ ba: cạnh lớp 3 nhân 3 có thêm nhánh 1 nhân 1 và đường nối tắt, giúp mô hình học tốt hơn.

*[Đi theo mũi tên Inference sang hình bên phải]* Khi suy luận, tức là lúc dùng thật, ba nhánh đó được gộp thành một lớp 3 nhân 3 duy nhất. Kết quả không đổi nhưng chạy nhanh hơn. Đường nối tắt của phần trộn kênh thì vẫn giữ.

Tóm lại, khối RepViT trộn không gian trước, trộn kênh sau, tách thành hai phần rõ ràng giống cách ViT tổ chức khối. Cách gộp ba nhánh em giải thích ở slide tiếp theo.

### Slide 11 · Tái tham số hóa (06:30 – 07:15)

Chữ Rep trong tên chính là kỹ thuật này. Khi huấn luyện, có ba nhánh: tích chập 3 nhân 3, tích chập 1 nhân 1 và đường nối tắt, giúp mô hình học tốt hơn. Vì tích chập là phép tuyến tính, ta đệm kernel 1 nhân 1 và đường nối tắt thành 3 nhân 3 rồi cộng cả ba lại. Khi suy luận chỉ còn một tích chập, cho cùng kết quả mà chạy nhanh hơn.

*[Chỉ công thức, đọc ngắn]* Dòng đầu là lúc huấn luyện: ba nhánh cộng lại rồi chuẩn hóa. Dòng hai cộng ba bảng trọng số và độ lệch. Dòng ba gộp luôn lớp chuẩn hóa. Dòng cuối là lúc suy luận: chỉ một tích chập.

### Slide 12 · Tám bước cải tiến (07:15 – 09:15)

Slide này trả lời câu hỏi: từ MobileNetV3-L làm sao ra RepViT? Tác giả sửa lần lượt tám bước, chia ba nhóm đúng như tên slide: khối, cấu trúc tổng thể và chi tiết nhỏ. Điểm xuất phát là 71,5 phần trăm với 1,01 mili giây. Số trong mỗi ô là kết quả sau bước đó, cộng dồn các bước trước.

**Nhóm một, thiết kế khối.** *[Chỉ ô 1]* Bước một, tách bộ trộn không gian và bộ trộn kênh, như khối ở slide 10. Mạng nhanh hơn, còn 0,81, nhưng độ chính xác tạm giảm còn 68,3. *[Ô 2]* Bước hai, phần trộn kênh trước đây mở rộng số kênh từ 2,3 đến 6 lần, nay chỉ còn 2 lần nên đỡ tốn tính toán. Phần tiết kiệm được dùng để tăng số kênh của cả mạng. Độ chính xác lên 73,5.

**Nhóm hai, cấu trúc tổng thể.** *[Ô 3]* Bước ba, phần đầu mạng xử lý ảnh to nhất nên dễ chậm, được thay bằng hai tích chập 3 nhân 3 đơn giản: 73,9 và nhanh hơn. *[Ô 4]* Bước bốn, lớp thu nhỏ ảnh được làm sâu hơn để đỡ mất thông tin: 75,4, đổi lại chậm hơn một chút. *[Ô 5]* Bước năm, phần phân loại cuối mạng chỉ còn gộp trung bình và một lớp tuyến tính: độ chính xác giảm nhẹ còn 74,8, nhưng nhanh hơn nhiều, còn 0,77. *[Ô 6]* Bước sáu, tăng số khối và dồn vào giai đoạn 3, theo tỉ lệ 2, 2, 14, 2: lên 76,9.

**Nhóm ba, chi tiết nhỏ.** *[Ô 7]* Bước bảy, đổi các kernel 5 nhân 5 thành 3 nhân 3, vì 3 nhân 3 được điện thoại tối ưu tốt hơn: giữ 76,9 và nhanh hơn. *[Ô 8]* Bước tám, SE là lớp chọn kênh quan trọng, có ích nhưng tốn thời gian, nên chỉ đặt xen kẽ ở khối 1, 3, 5: được 77,4 và 0,87.

Tóm lại, so với điểm xuất phát, độ chính xác tăng gần 6 điểm và độ trễ vẫn giảm. Có bước phải đánh đổi, nhưng cộng lại thì lợi cả hai. Đây là số của bài báo, đo trên ImageNet và iPhone 12.

### Slide 13 · Điểm khác biệt (09:15 – 10:15)

*[Đọc theo hàng]* So với MobileNetV3, RepViT tách riêng hai bộ trộn, dùng nhiều nhánh khi huấn luyện rồi gộp lại, dùng tỉ lệ mở rộng bằng 2 và chỉ dùng kernel 3 nhân 3. So với các mô hình khác cũng khoảng 0,9 mili giây trong bài báo, là MobileOne, FastViT và EfficientFormerV2, RepViT đạt 77,4 phần trăm, còn ba mô hình kia từ 73,7 đến 75,9. Em nói rõ: kiến trúc và trọng số huấn luyện sẵn là của tác giả. Phần em làm là huấn luyện lại trên dữ liệu của đồ án, đánh giá, đo độ trễ và làm demo.

---

## Thực nghiệm

### Slide 14 · Dữ liệu (10:15 – 10:45)

Em dùng ba bộ dữ liệu. Bộ chính là CIFAR-10, lấy ba lớp chim, mèo, chó, gồm 13.500 ảnh huấn luyện, 1.500 ảnh validation và 3.000 ảnh test. Bộ thứ hai là Imagenette, mười lớp lấy từ ImageNet, gồm 9.469 ảnh huấn luyện và 3.925 ảnh validation. Bộ thứ ba là ImageNet-1K, một nghìn lớp, hơn 1,28 triệu ảnh huấn luyện và 50.000 ảnh validation. Em đánh giá mô hình đã huấn luyện của tác giả trên 50.000 ảnh này, được 78,73 phần trăm, khớp với con số 78,7 tác giả công bố. Em cũng thử huấn luyện từ đầu, nhưng mới được 3 epoch thì dừng vì hết thời gian, đạt 10,78 phần trăm.

### Slide 15 · Độ đo (10:45 – 11:30)

Về chất lượng, em dùng bốn độ đo. Accuracy là tỉ lệ ảnh đoán đúng. Precision: trong các ảnh đoán là mèo, bao nhiêu ảnh đúng là mèo. Recall: trong các ảnh mèo thật, tìm được bao nhiêu. F1 gộp hai số này. Trên slide, TP là ảnh đoán đúng lớp đang xét, FP là ảnh lớp khác bị nhận nhầm, FN là ảnh bị bỏ sót. Ba số sau tính cho từng lớp rồi lấy trung bình. Về chi phí, em đo độ trễ cho một ảnh, số tham số và thời gian huấn luyện.

### Slide 16 · Kết quả CIFAR-10 (11:30 – 12:30)

*[Bốn số lớn]* RepViT đạt 96,27 phần trăm, MobileNetV3 đạt 94,60 phần trăm. Sau khi gộp nhánh, RepViT mất 5,74 mili giây một ảnh, MobileNetV3 mất 6,63. *[Bảng]* Precision, recall và F1 của RepViT cũng cao hơn, nhưng số tham số nhiều hơn một chút. Cả hai được tinh chỉnh 10 epoch bằng PyTorch trên MacBook M3 Pro. Em lưu ý: đây là một lần chạy, và hai mô hình khởi đầu từ hai bộ trọng số khác nhau, nên mức chênh này chưa chắc hoàn toàn do kiến trúc.

### Slide 17 · Phân tích lỗi (12:30 – 13:00)

*[Ma trận]* Hai ô tô màu là nơi sai nhiều nhất: 78 trên 112 lỗi là nhầm giữa mèo và chó. *[Ảnh bên phải]* Hàng trên là ba ảnh đoán đúng, hàng dưới là ba ảnh đoán sai, được chọn tự động. Ảnh nhỏ nên một số trường hợp khó nhìn.

### Slide 18 · Độ trễ (13:00 – 13:30)

Khi chưa gộp nhánh, RepViT mất 14,30 mili giây, chậm hơn MobileNetV3. Gộp xong còn 5,74 và nhanh hơn, độ chính xác giữ nguyên. Vì vậy khi triển khai phải gộp nhánh. Số này đo trên máy Mac của em, không phải điện thoại.

### Slide 19 · Demo web (13:30 – 13:45)

Đây là demo web: chọn một ảnh, xem nhãn và xác suất. Demo dùng mô hình 1000 lớp của tác giả, cộng xác suất theo nhóm, chưa dùng mô hình ba lớp em vừa đánh giá.

### Slide 20 · Demo bước 1–2 (13:45 – 14:00)

*[Nói ngắn, vì lát nữa chạy trực tiếp]* Demo hiển thị từng bước. Đây là bước 1, tiền xử lý, và bước 2, bản đồ đặc trưng thật của ảnh con mèo.

### Slide 21 · Demo bước 3–4 (14:00 – 14:15)

Bước 3 cho ra xác suất của 1000 lớp. Bước 4 cộng các lớp mèo được 96,2 phần trăm, vượt ngưỡng 50 phần trăm.

### Slide 22 · Demo điện thoại (14:15 – 14:45)

Em còn làm app iPhone, mô hình chạy ngay trong máy, không cần máy chủ. Ở đây em dùng điện thoại chụp lại màn hình đang hiện ảnh mèo, kết quả là mèo, 58,3 phần trăm. Ảnh chụp có cả màn hình nên mô hình còn thấy các lớp như screen và monitor. Bây giờ em xin chạy thử.

### Demo trực tiếp (14:45 – 17:45)

*[Chuẩn bị trước buổi báo cáo: chạy backend trong `demo_project/backend` bằng `uv run uvicorn main:app`; chạy frontend trong `demo_project/frontend` bằng `VITE_API_URL=/api npm run dev`; mở http://localhost:5173; để sẵn 4 ảnh trong `demo_project/demo/anh_demo/`: mèo, chó, chim, chuối. Chạy thử một lần.]*

*[Tải ảnh mèo, cuộn đến mục "Từng bước xử lý"]* Demo cho xem đúng bốn bước ở slide 6, trên chính ảnh này.

*[Bước 1]* Tiền xử lý: ảnh được đưa cạnh ngắn về 256, cắt giữa 224 nhân 224, rồi chuẩn hóa từng kênh đỏ, lục, lam. Bên dưới là phép tính cho điểm ở giữa.

*[Bấm "Bước tiếp"]* Bước 2, trích đặc trưng: đây là bản đồ thật của mô hình qua phần đầu mạng và bốn giai đoạn. Bản đồ nhỏ dần từ 56 xuống 7, số kênh tăng từ 48 lên 384.

*[Bước tiếp]* Bước 3, phân loại: mỗi bản đồ còn một số, được 384 số. Lớp tuyến tính cho ra 1000 điểm, softmax đổi thành xác suất. Cao nhất là tabby, một loại mèo.

*[Bước tiếp]* Bước 4, quyết định: cộng các lớp mèo được 96,2 phần trăm, vượt vạch 50 phần trăm, nên trả lời là mèo.

*[Tải ảnh chó, rồi ảnh chim, chỉ vào mục Kết quả]* Với chó và chim cũng tương tự.

*[Tải ảnh quả chuối, mở bước 4]* Với vật ngoài các nhóm, không nhóm nào đạt 50 phần trăm nên hệ thống trả lời không chắc chắn. Em xin quay lại slide.

> Nếu demo lỗi: "Do sự cố kỹ thuật, em xin minh họa bằng ảnh chụp trên slide", rồi chuyển tiếp. Không sửa lỗi trước lớp.

---

## Kết luận

### Slide 23 · Kết luận (17:45 – 19:00)

Tóm lại, trên CIFAR-10 RepViT chính xác hơn. Trên Imagenette, em cho cả hai mô hình học từ đầu, ba đợt, mỗi đợt 100 epoch: đợt 1 MobileNetV3 hơn, 92,05 so với 90,88 phần trăm; hai đợt sau hòa, đợt 3 là 94,27 và 94,22. Vì vậy em không kết luận mô hình nào chính xác hơn trong mọi trường hợp. Điều ổn định là sau khi gộp nhánh, RepViT nhanh hơn trên máy em đo, và là CNN thuần nên dễ đưa lên điện thoại.

Về hạn chế: đây là áp dụng RepViT chứ không tái hiện bài báo, mỗi thí nghiệm chạy một lần, trọng số khởi đầu khác nhau. Em có thử huấn luyện ImageNet từ đầu nhưng mới được 3 epoch, top-1 10,78 phần trăm, thì dừng vì hết thời gian. Hướng tiếp theo là chạy nhiều lần và đưa mô hình ba lớp vào demo.

### Slide 24 · Tài liệu tham khảo và hỏi đáp (19:00)

*[Lướt qua]* Đây là các tài liệu em tham khảo. Em cảm ơn thầy cô và các bạn đã lắng nghe. Em xin nhận câu hỏi.

---

## Hỏi đáp

**Là CNN thì sao tên có chữ "ViT"?**
Dạ vì nó mượn cách thiết kế của ViT nhẹ: tách riêng bộ trộn không gian và bộ trộn kênh, phần đầu và bộ phân loại đơn giản. Nó không dùng self-attention.

**Gộp nhánh có làm đổi kết quả không?**
Dạ về toán học thì không, sai khác chỉ do làm tròn số. Em đo lại, accuracy giữ nguyên 96,27 phần trăm.

**Cho ví dụ số được không?**
Dạ xét một kênh tại một điểm. Ba nhánh 3×3, 1×1 và nối tắt cho âm 2, 6 và 3, cộng được 7; qua chuẩn hóa 4·(7−3)/2+1 được 9. Gộp trước: một tích chập được 14, cộng độ lệch âm 5 cũng được 9. Các số này em đặt để minh họa.

**So sánh hai mô hình có công bằng không?**
Dạ trên CIFAR-10 chưa hoàn toàn: dữ liệu và siêu tham số giống nhau, nhưng trọng số khởi đầu khác nhau, trọng số RepViT được tác giả huấn luyện có distillation. Imagenette học từ đầu bỏ được khác biệt này.

**Distillation là gì, đồ án có dùng không?**
Dạ là cho mô hình nhỏ học thêm từ dự đoán của một mô hình lớn. Em không cài; chỉ trọng số huấn luyện sẵn của tác giả có dùng. Trong bài báo, M0.9 đạt 77,4 phần trăm khi không có và 78,7 phần trăm khi có.

**Vì sao độ trễ khác bài báo?**
Dạ khác thiết bị và cách chạy: bài báo dùng Core ML trên iPhone 12, em dùng PyTorch trên GPU của Mac. Hai số không so trực tiếp được.

**Vì sao app ra 58,3 mà web ra 96,2 phần trăm?**
Dạ hai đầu vào khác nhau: web dùng file ảnh gốc, còn điện thoại chụp lại màn hình, và hai bên đổi cỡ ảnh bằng bộ lọc khác nhau. Em chưa tách riêng ảnh hưởng của từng yếu tố.

**Vì sao trên Imagenette đợt 1 RepViT thấp hơn?**
Dạ em chưa kiểm chứng nguyên nhân. Một giả thuyết là RepViT cần huấn luyện lâu hơn, nhưng em chưa có thí nghiệm để xác nhận.

**Đưa ảnh không phải chó, mèo, chim thì sao?**
Dạ mô hình ba lớp vẫn phải chọn một trong ba. Demo dùng mô hình 1000 lớp nên ảnh lạ thường rơi vào nhóm khác. Em chưa đo định lượng khả năng này.

**Mô hình có bị quá khớp không?**
Dạ ở epoch cuối, train loss thấp hơn val loss nhiều, ví dụ RepViT là 0,0148 so với 0,0907, nên em chọn epoch theo validation.

**Bài báo ghi 5,1 triệu tham số, sao em ghi 4,72 triệu?**
Dạ 5,1 triệu là mô hình 1000 lớp. Mô hình của em ít lớp hơn nên lớp phân loại nhỏ hơn.

**Vì sao so với MobileNetV3-L?**
Dạ vì đó là mô hình bài báo xuất phát để cải tiến, và số tham số khá gần.

**Kết quả Imagenette cụ thể thế nào?**
Dạ accuracy của RepViT và MobileNetV3 lần lượt: đợt 1 là 90,88 và 92,05; đợt 2 là 93,35 và 93,32; đợt 3 là 94,27 và 94,22 phần trăm. Độ trễ đợt 3: RepViT đã gộp nhánh 5,63, MobileNetV3 6,66 mili giây.

**Gặp câu chưa biết:**
Dạ phần này em chưa tìm hiểu kỹ nên không dám khẳng định, em xin ghi nhận và tìm hiểu thêm.
