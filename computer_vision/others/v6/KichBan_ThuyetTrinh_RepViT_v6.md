# Kịch bản thuyết trình (bản v6, 25 slide): Phân loại ảnh chó, mèo, chim bằng RepViT

Đi theo `BaoCao_RepViT_v6.pptx`. Kế hoạch khoảng 18 phút, gồm 3 phút demo. Đọc thẳng lời nói mất khoảng 8–11 phút (ước lượng theo số tiếng), chưa kể demo; phần dư là để chỉ hình và giải thích. Nên tập thử một lần có bấm giờ.

**Cách đọc**
- Chữ thường là lời nói. Chữ trong *[ngoặc vuông nghiêng]* là thao tác, không đọc.
- Chỗ `……` là chỗ bạn tự điền.
- Phần ghi chú trong PowerPoint có thêm số liệu chi tiết để trả lời câu hỏi.

| Hết slide | Phải ở khoảng |
|---|---|
| 5 (xong bài toán) | 02:00 |
| 14 (xong phương pháp) | 09:30 |
| 22 (bắt đầu demo) | 14:15 |
| Demo xong | 17:15 |
| 23 (kết luận) | 18:15 |

**Nếu bị trễ:** ở slide 13 chỉ nói câu đầu, bước 1, bước 8; slide 14 chỉ nói câu chốt; demo 2 ảnh thay vì 4.

---

## Mở đầu

### Slide 1 · Trang bìa (00:00 – 00:15)

Em chào thầy cô và các bạn. Em là ……. Đề tài của em là phân loại ảnh chó, mèo, chim bằng phương pháp RepViT, công bố tại CVPR 2024. Em làm một mình, mức độ hoàn thành ……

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

### Slide 10 · Khối RepViT (05:00 – 05:45)

*[Chỉ hình a]* Đây là khối của MobileNetV3. *[Chỉ hình b]* Ở khối RepViT, tích chập 3 nhân 3 theo chiều sâu được đưa lên đầu để trộn thông tin theo không gian. Hai lớp 1 nhân 1 phía sau trộn thông tin giữa các kênh. Khi huấn luyện, khối có thêm nhánh song song, đến khi suy luận thì gộp lại.

### Slide 11 · Tái tham số hóa (05:45 – 06:30)

Chữ Rep trong tên chính là kỹ thuật này. Khi huấn luyện, có ba nhánh: tích chập 3 nhân 3, tích chập 1 nhân 1 và đường nối tắt, giúp mô hình học tốt hơn. Vì tích chập là phép tuyến tính, ta đệm kernel 1 nhân 1 và đường nối tắt thành 3 nhân 3 rồi cộng cả ba lại. Khi suy luận chỉ còn một tích chập, cho cùng kết quả mà chạy nhanh hơn.

### Slide 12 · Ví dụ số (06:30 – 07:30)

Em lấy ví dụ một kênh. *[Hàng trên]* Có ảnh vào, kernel 3 nhân 3, kernel 1 nhân 1 và đường nối tắt. Cộng ba kernel được kernel tổng, ô giữa là âm 2 cộng 2 cộng 1 bằng 1. *[Ô trái]* Cách một, tính ba nhánh tại điểm giữa được âm 2, 6 và 3, cộng lại là 7, qua chuẩn hóa được 9. *[Ô phải]* Cách hai, gộp trước rồi chỉ tính một tích chập được 14, cộng độ lệch âm 5 cũng được 9. Hai cách cho cùng kết quả.

### Slide 13 · Tám bước cải tiến (07:30 – 08:30)

Tác giả bắt đầu từ MobileNetV3-L, đạt 71,5 phần trăm với 1,01 mili giây, rồi đổi từng bước.

Một, tách bộ trộn không gian và bộ trộn kênh: đưa tích chập theo chiều sâu 3 nhân 3 và lớp SE lên trước hai lớp 1 nhân 1. Độ trễ giảm còn 0,81 nhưng độ chính xác tạm giảm còn 68,3.
Hai, giảm tỉ lệ mở rộng còn 2 và tăng số kênh: lên 73,5.
Ba, phần đầu mạng chỉ còn hai tích chập 3 nhân 3: 73,9 và nhanh hơn một chút.
Bốn, làm lớp giảm mẫu sâu hơn để đỡ mất thông tin: 75,4.
Năm, bộ phân loại chỉ còn gộp trung bình và một lớp tuyến tính: độ trễ còn 0,77, độ chính xác 74,8.
Sáu, đổi số khối thành tỉ lệ 2, 2, 14, 2, dồn tính toán vào giai đoạn 3: 76,9.
Bảy, chỉ dùng kernel 3 nhân 3: giữ 76,9 và nhanh hơn một chút.
Tám, đặt lớp SE, tức lớp chú ý theo kênh, xen kẽ ở khối 1, 3, 5: 77,4 phần trăm và 0,87 mili giây.

Đây là số của bài báo, đo trên ImageNet và iPhone 12.

### Slide 14 · Điểm khác biệt (08:30 – 09:30)

*[Đọc theo hàng]* So với MobileNetV3, RepViT tách riêng hai bộ trộn, dùng nhiều nhánh khi huấn luyện rồi gộp lại, dùng tỉ lệ mở rộng bằng 2 và chỉ dùng kernel 3 nhân 3. So với các mô hình khác cũng khoảng 0,9 mili giây trong bài báo, là MobileOne, FastViT và EfficientFormerV2, RepViT đạt 77,4 phần trăm, còn ba mô hình kia từ 73,7 đến 75,9. Em nói rõ: kiến trúc và trọng số huấn luyện sẵn là của tác giả. Phần em làm là huấn luyện lại trên dữ liệu của đồ án, đánh giá, đo độ trễ và làm demo.

---

## Thực nghiệm

### Slide 15 · Dữ liệu (09:30 – 10:00)

Em dùng hai bộ dữ liệu. Bộ chính là CIFAR-10, lấy ba lớp chim, mèo, chó, gồm 13.500 ảnh huấn luyện, 1.500 ảnh validation và 3.000 ảnh test. Bộ bổ sung là Imagenette, mười lớp lấy từ ImageNet, gồm 9.469 ảnh huấn luyện và 3.925 ảnh validation.

### Slide 16 · Độ đo (10:00 – 10:45)

Về chất lượng, em dùng bốn độ đo. Accuracy là tỉ lệ ảnh đoán đúng. Precision: trong các ảnh đoán là mèo, bao nhiêu ảnh đúng là mèo. Recall: trong các ảnh mèo thật, tìm được bao nhiêu. F1 gộp hai số này. Về chi phí, em đo độ trễ cho một ảnh, số tham số và thời gian huấn luyện. Ví dụ trên tập test, đúng 2.888 trên 3.000 ảnh, accuracy là 96,27 phần trăm.

### Slide 17 · Kết quả CIFAR-10 (10:45 – 11:45)

*[Bốn số lớn]* RepViT đạt 96,27 phần trăm, MobileNetV3 đạt 94,60 phần trăm. Sau khi gộp nhánh, RepViT mất 5,74 mili giây một ảnh, MobileNetV3 mất 6,63. *[Bảng]* Precision, recall và F1 của RepViT cũng cao hơn, nhưng số tham số nhiều hơn một chút. Cả hai được tinh chỉnh 10 epoch bằng PyTorch trên MacBook M3 Pro. Em lưu ý: đây là một lần chạy, và hai mô hình khởi đầu từ hai bộ trọng số khác nhau, nên mức chênh này chưa chắc hoàn toàn do kiến trúc.

### Slide 18 · Phân tích lỗi (11:45 – 12:15)

*[Ma trận]* Hai ô tô màu là nơi sai nhiều nhất: 78 trên 112 lỗi là nhầm giữa mèo và chó. *[Ảnh bên phải]* Hàng trên là ba ảnh đoán đúng, hàng dưới là ba ảnh đoán sai, được chọn tự động. Ảnh nhỏ nên một số trường hợp khó nhìn.

### Slide 19 · Độ trễ (12:15 – 12:45)

Khi chưa gộp nhánh, RepViT mất 14,30 mili giây, chậm hơn MobileNetV3. Gộp xong còn 5,74 và nhanh hơn, độ chính xác giữ nguyên. Vì vậy khi triển khai phải gộp nhánh. Số này đo trên máy Mac của em, không phải điện thoại.

### Slide 20 · Imagenette, học từ đầu (12:45 – 13:30)

Ở thí nghiệm này cả hai mô hình học từ đầu, không dùng trọng số có sẵn, ba đợt, mỗi đợt 100 epoch. Đợt 1, MobileNetV3 chính xác hơn. Đợt 2 và đợt 3 coi như hòa, chỉ chênh một vài ảnh. Về tốc độ, RepViT sau khi gộp vẫn nhanh hơn: 5,63 so với 6,66 mili giây.

### Slide 21 · Demo web (13:30 – 13:45)

Đây là demo web: chọn một ảnh, xem nhãn và xác suất. Demo dùng mô hình 1000 lớp của tác giả, cộng xác suất theo nhóm, chưa dùng mô hình ba lớp em vừa đánh giá.

### Slide 22 · Demo điện thoại (13:45 – 14:15)

Em còn làm app iPhone, mô hình chạy ngay trong máy, không cần máy chủ. Ở đây em dùng điện thoại chụp lại màn hình đang hiện ảnh mèo, kết quả là mèo, 58,3 phần trăm. Ảnh chụp có cả màn hình nên mô hình còn thấy các lớp như screen và monitor. Bây giờ em xin chạy thử.

### Demo trực tiếp (14:15 – 17:15)

*[Chuẩn bị trước buổi báo cáo: chạy backend trong `demo_project/backend` bằng `uv run uvicorn main:app`; chạy frontend trong `demo_project/frontend` bằng `VITE_API_URL=/api npm run dev`; mở http://localhost:5173; để sẵn 4 ảnh: mèo, chó, chim và một vật khác như quả chuối. Chạy thử một lần.]*

*[Tải ảnh mèo]* Kết quả hiện nhãn, xác suất và thời gian dự đoán. *[Tải ảnh chó, rồi ảnh chim]* Với chó và chim cũng tương tự. *[Tải ảnh quả chuối]* Với một vật ngoài các nhóm, không nhóm nào đạt 50 phần trăm nên hệ thống trả lời không chắc chắn. Em xin quay lại slide.

> Nếu demo lỗi: "Do sự cố kỹ thuật, em xin minh họa bằng ảnh chụp trên slide", rồi chuyển tiếp. Không sửa lỗi trước lớp.

---

## Kết luận

### Slide 23 · Kết luận (17:15 – 18:15)

Tóm lại, trên CIFAR-10 RepViT chính xác hơn. Trên Imagenette, đợt 1 MobileNetV3 hơn, hai đợt sau hòa. Vì vậy em không kết luận mô hình nào chính xác hơn trong mọi trường hợp. Điều ổn định là sau khi gộp nhánh, RepViT nhanh hơn trên máy em đo, và là CNN thuần nên dễ đưa lên điện thoại.

Về hạn chế: đây là áp dụng RepViT chứ không tái hiện bài báo, mỗi thí nghiệm chạy một lần, trọng số khởi đầu khác nhau. Em có thử huấn luyện ImageNet từ đầu nhưng mới được 3 epoch, top-1 10,78 phần trăm, thì dừng vì hết thời gian. Hướng tiếp theo là chạy nhiều lần và đưa mô hình ba lớp vào demo.

### Slide 24 · Tài liệu tham khảo (18:15)

*[Lướt qua]* Đây là các tài liệu em tham khảo.

### Slide 25 · Cảm ơn và hỏi đáp (18:15)

Em cảm ơn thầy cô và các bạn đã lắng nghe. Em xin nhận câu hỏi.

---

## Hỏi đáp

**Là CNN thì sao tên có chữ "ViT"?**
Dạ vì nó mượn cách thiết kế của ViT nhẹ: tách riêng bộ trộn không gian và bộ trộn kênh, phần đầu và bộ phân loại đơn giản. Nó không dùng self-attention.

**Gộp nhánh có làm đổi kết quả không?**
Dạ về toán học thì không, sai khác chỉ do làm tròn số. Em đo lại, accuracy giữ nguyên 96,27 phần trăm.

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

**Gặp câu chưa biết:**
Dạ phần này em chưa tìm hiểu kỹ nên không dám khẳng định, em xin ghi nhận và tìm hiểu thêm.
