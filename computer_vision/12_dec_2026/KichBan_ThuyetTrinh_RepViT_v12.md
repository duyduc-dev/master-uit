# Kịch bản thuyết trình RepViT (v12, 30 slide)

Lấy từ ghi chú của từng slide trong `BaoCao_RepViT_v12.pptx`. Phần trong [ngoặc vuông] là thao tác, không đọc.

## Slide 1 · RepViT: Revisiting Mobile CNN From ViT Perspective

Em chào thầy cô và các bạn. Em là Đặng Duy Đức, mã số sinh viên 26848039. Đề tài của em là phân loại ảnh chó, mèo, chim bằng phương pháp RepViT, công bố tại CVPR 2024. Em làm một mình, mức độ hoàn thành ……

## Slide 2 · Nội dung trình bày

Bài của em gồm năm phần: lý do thực hiện, bài toán, phương pháp, thực nghiệm và kết luận.

## Slide 3 · Introduction

Nhận dạng ảnh ngay trên điện thoại thì mô hình phải vừa chính xác vừa nhanh, vì điện thoại yếu hơn máy chủ. RepViT là một mạng tích chập học cách thiết kế của Vision Transformer, gọi tắt là ViT, và tác giả công khai mã cùng trọng số. Mục tiêu của em là dùng RepViT để phân loại chó, mèo, chim và làm chương trình demo.

## Slide 4 · Mô hình nhận ảnh, trả về phần trăm từng lớp

Em nói rõ đầu vào và đầu ra của mô hình. Đầu vào là một ảnh màu đã tiền xử lý, dạng tensor 3 kênh, 224 nhân 224 điểm. Đầu ra là phần trăm của từng lớp chim, mèo, chó, tổng bằng 100 phần trăm, do softmax tạo ra. Trong demo thì mô hình gốc có 1.000 lớp ImageNet. Khi đưa vào web hoặc app, người dùng chọn hoặc chụp ảnh, phần mềm tiền xử lý rồi đưa vào mô hình. Việc chọn lớp có phần trăm cao nhất để hiển thị là của phần mềm, và trong demo nếu dưới 50 phần trăm thì báo không chắc chắn. Giới hạn: mỗi ảnh một nhãn, không khoanh vị trí, và ảnh con vật khác vẫn bị gán vào ba lớp.

## Slide 5 · Một ảnh được nhận đúng là chó

Đây là một ví dụ thật. Ảnh test này được mô hình của em dự đoán là chó với xác suất 99,98 phần trăm, đúng nhãn. Cái khó là ảnh gốc rất nhỏ, chỉ 32 nhân 32 điểm ảnh.

## Slide 6 · Bốn bước tổng quát

Phương pháp gồm bốn bước. Một, tiền xử lý: đưa ảnh về 224 nhân 224 và chuẩn hóa. Hai, trích đặc trưng bằng mạng RepViT. Ba, phân loại: tính xác suất cho từng lớp. Bốn, quyết định nhãn. Riêng trong demo, em thêm quy tắc: nếu điểm cao nhất chưa đến 50 phần trăm thì trả lời không chắc chắn.

## Slide 7 · Network architecture

[Đi theo mũi tên] Ảnh vào được đổi kích thước và chuẩn hóa thành 3 kênh cỡ 224. Phần đầu mạng, gọi là stem, gồm hai tích chập 3 nhân 3, cho ra 48 kênh cỡ 56. Tiếp theo là bốn giai đoạn gồm các khối RepViT. Qua mỗi giai đoạn, bản đồ nhỏ dần còn số kênh tăng dần, cuối cùng là 384 kênh cỡ 7 nhân 7. Gộp trung bình thì mỗi kênh còn một số, được 384 số. Lớp phân loại biến 384 số đó thành xác suất và cho ra nhãn.

## Slide 8 · Đổi cỡ rồi cắt giữa

Demo đổi cỡ sao cho cạnh ngắn bằng 256, giữ nguyên tỉ lệ nên ảnh không méo: 600 nhân 397 thành 386 nhân 256. Sau đó cắt hình vuông 224 ở chính giữa, bỏ 81 điểm mỗi bên trái phải và 16 điểm trên dưới, rồi chuẩn hóa. Khi huấn luyện trên CIFAR-10 thì không cắt giữa, vì ảnh vốn đã vuông.

## Slide 9 · Càng sâu, bản đồ đặc trưng càng nhỏ

[Hàng trên] Ảnh con mèo được đổi cỡ, cắt phần giữa 224 nhân 224 và chuẩn hóa. [Hàng dưới, trái sang phải] Đây là đầu ra thật của mô hình qua từng tầng. Ở tầng đầu còn thấy đường lông và mắt mèo. Càng sâu, bản đồ càng thô, đến cuối chỉ còn 7 nhân 7, nhưng số kênh nhiều hơn.

## Slide 10 · Gộp trung bình và softmax

Gộp trung bình toàn cục: mỗi kênh cỡ 7 nhân 7 lấy trung bình 49 số còn một số, nên được 384 số. Lớp tuyến tính đổi 384 số thành điểm cho từng lớp. Softmax ở đây là softmax đa lớp thông thường: lấy e mũ điểm của lớp đó chia cho tổng e mũ điểm của tất cả các lớp, để được các phần trăm dương có tổng 100.

## Slide 11 · Revisiting Mobile CNN From ViT Perspective

Tác giả bắt đầu từ MobileNetV3, một mạng tích chập nhẹ. Trong khối của nó, việc trộn thông tin theo không gian và trộn giữa các kênh dính vào nhau. ViT thì tách riêng hai việc này. Tác giả đem ý đó sang mạng tích chập, và kết quả là RepViT: vẫn hoàn toàn là CNN, không dùng self-attention, nhưng cấu trúc giống ViT.

## Slide 12 · Separate token mixer and channel mixer

[Chỉ hình a] Đây là khối của MobileNetV3. [Chỉ hình b] Ở khối RepViT, tích chập 3 nhân 3 theo chiều sâu được đưa lên đầu để trộn thông tin theo không gian. Hai lớp 1 nhân 1 phía sau trộn thông tin giữa các kênh. Khi huấn luyện, khối có thêm nhánh song song, đến khi suy luận thì gộp lại.

## Slide 13 · Structural re-parameterization

Chữ Rep trong tên chính là kỹ thuật này. Khi huấn luyện, có ba nhánh: tích chập 3 nhân 3, tích chập 1 nhân 1 và đường nối tắt, giúp mô hình học tốt hơn. Vì tích chập là phép tuyến tính, ta đệm kernel 1 nhân 1 và đường nối tắt thành 3 nhân 3 rồi cộng cả ba lại. Khi suy luận chỉ còn một tích chập, cho cùng kết quả mà chạy nhanh hơn.

## Slide 14 · Block, macro and micro design

Từ MobileNetV3 đến RepViT, tác giả đi tám bước: tách hai bộ trộn, đặt tỉ lệ mở rộng bằng 2, đơn giản phần đầu mạng, làm lớp giảm mẫu sâu hơn, đơn giản bộ phân loại, dồn nhiều khối vào giai đoạn 3, chỉ dùng kernel 3 nhân 3, và đặt lớp chú ý theo kênh, gọi là SE, xen kẽ. Có bước làm độ chính xác giảm tạm thời để đổi lấy tốc độ. Tổng cộng, độ chính xác tăng từ 71,5 lên 77,4 phần trăm, độ trễ giảm từ 1,01 xuống 0,87 mili giây. Đây là số của bài báo, đo trên ImageNet và iPhone 12.

## Slide 15 · RepViT-M0.9 khác MobileNetV3-L ở đâu?

[Đọc theo hàng] So với MobileNetV3, RepViT tách riêng hai bộ trộn, dùng nhiều nhánh khi huấn luyện rồi gộp lại, dùng tỉ lệ mở rộng bằng 2 và chỉ dùng kernel 3 nhân 3. So với các mô hình khác cũng khoảng 0,9 mili giây trong bài báo, là MobileOne, FastViT và EfficientFormerV2, RepViT đạt 77,4 phần trăm, còn ba mô hình kia từ 73,7 đến 75,9. Em nói rõ: kiến trúc và trọng số huấn luyện sẵn là của tác giả. Phần em làm là huấn luyện lại trên dữ liệu của đồ án, đánh giá, đo độ trễ và làm demo.

## Slide 16 · Dataset: bài báo và đồ án

Bài báo huấn luyện trên ImageNet-1K, một nghìn lớp, hơn 1,28 triệu ảnh. Đồ án dùng CIFAR-10, lấy ba lớp chim, mèo, chó: 13.500 ảnh huấn luyện, 1.500 validation, 3.000 test, ba lớp bằng nhau. Vì dữ liệu khác nhau nên số của đồ án không so trực tiếp với bài báo.

## Slide 17 · Đo cả độ chính xác lẫn tốc độ

Về chất lượng, em dùng bốn độ đo. Accuracy là tỉ lệ ảnh đoán đúng. Precision: trong các ảnh đoán là mèo, bao nhiêu ảnh đúng là mèo. Recall: trong các ảnh mèo thật, tìm được bao nhiêu. F1 gộp hai số này. Về chi phí, em đo độ trễ cho một ảnh, số tham số và thời gian huấn luyện.

## Slide 18 · Cách huấn luyện và môi trường đo

Em nêu rõ ba điểm khác. Bài báo huấn luyện từ đầu 300 epoch, em tinh chỉnh 10 epoch từ trọng số có sẵn. Bài báo đo độ trễ trên iPhone 12 bằng Core ML, em đo trên máy Mac bằng PyTorch. Vì vậy em chỉ so xu hướng giữa hai mô hình, không so con số tuyệt đối.

## Slide 19 · Kết quả: bài báo và đồ án

Trong bài báo, trên ImageNet, RepViT đạt 77,4 phần trăm so với 71,5 của MobileNetV3, và nhanh hơn. Trên dữ liệu của em, RepViT cũng chính xác hơn, 96,27 so với 94,60, và nhanh hơn. Tức là cùng xu hướng, nhưng mức chênh nhỏ hơn. Ngoài ra em chạy trọng số của tác giả trên 50.000 ảnh ImageNet, được 78,73 phần trăm, khớp con số công bố 78,7.

## Slide 20 · Image Classification: CIFAR-10

[Bốn số lớn] RepViT đạt 96,27 phần trăm, MobileNetV3 đạt 94,60 phần trăm. Sau khi gộp nhánh, RepViT mất 5,74 mili giây một ảnh, MobileNetV3 mất 6,63. [Bảng] Precision, recall và F1 của RepViT cũng cao hơn, nhưng số tham số nhiều hơn một chút. Cả hai được tinh chỉnh 10 epoch bằng PyTorch trên MacBook M3 Pro. Em lưu ý: đây là một lần chạy, và hai mô hình khởi đầu từ hai bộ trọng số khác nhau, nên mức chênh này chưa chắc hoàn toàn do kiến trúc.

## Slide 21 · Trọng số của tác giả và mô hình fine-tune

Đến đây em so sánh trên cùng dữ liệu. [Chỉ hai dòng đầu] Em lấy trọng số gốc của tác giả, huấn luyện trên ImageNet, chưa tinh chỉnh gì, rồi chạy trên đúng 3.000 ảnh test của đồ án. Điểm mỗi nhóm chim, mèo, chó là tổng xác suất các lớp ImageNet tương ứng, rồi chọn nhóm cao nhất. Kết quả chỉ được 67,7 đến 69,5 phần trăm. [Dòng cuối] Sau khi tinh chỉnh 10 epoch, mô hình đạt 96,27 phần trăm, tăng khoảng 27 điểm. Mô hình gốc sai chủ yếu ở mèo: khoảng 700 trên 1.000 ảnh mèo bị nhận thành chó. Em lưu ý: cách gộp lớp là do em tự làm, ảnh gốc chỉ 32 nhân 32 nên mô hình gốc bị thiệt, và đây là một lần chạy.

## Slide 22 · Lỗi chủ yếu là nhầm mèo với chó

[Ma trận] Hai ô tô màu là nơi sai nhiều nhất: 78 trên 112 lỗi là nhầm giữa mèo và chó. [Ảnh bên phải] Hàng trên là ba ảnh đoán đúng, hàng dưới là ba ảnh đoán sai, được chọn tự động. Ảnh nhỏ nên một số trường hợp khó nhìn.

## Slide 23 · Latency

Khi chưa gộp nhánh, RepViT mất 14,30 mili giây, chậm hơn MobileNetV3. Gộp xong còn 5,74 và nhanh hơn, độ chính xác giữ nguyên. Vì vậy khi triển khai phải gộp nhánh. Số này đo trên máy Mac của em, không phải điện thoại.

## Slide 24 · Vai trò từng thành phần

Bài báo cho thấy huấn luyện với nhiều nhánh tăng 0,27 điểm, và đặt SE xen kẽ đạt gần bằng đặt ở mọi khối mà nhanh hơn. Phần em đo được là tác dụng lúc suy luận: gộp nhánh giữ nguyên accuracy 96,27 phần trăm, độ trễ giảm từ 14,30 còn 5,74 mili giây. Em chưa huấn luyện các bản bỏ SE hay bỏ nhánh.

## Slide 25 · Chương trình demo trên web

Đây là demo web: chọn một ảnh, xem nhãn và xác suất. Demo dùng mô hình 1000 lớp của tác giả, cộng xác suất theo nhóm, chưa dùng mô hình ba lớp em vừa đánh giá.

## Slide 26 · Demo: tiền xử lý và trích đặc trưng

Nếu cần minh họa mà không chạy trực tiếp: bước 1 đưa ảnh về 224 nhân 224 và chuẩn hóa từng kênh màu. Bước 2 là bản đồ đặc trưng thật qua stem và bốn giai đoạn, nhỏ dần từ 56 xuống 7.

## Slide 27 · Demo: phân loại và quyết định

Bước 3: gộp trung bình còn 384 số, lớp tuyến tính và softmax cho xác suất 1000 lớp. Bước 4: cộng 5 lớp mèo được 96,2 phần trăm, vượt ngưỡng 50 phần trăm nên trả lời là mèo.

## Slide 28 · App iPhone chạy ngay trên máy

Em còn làm app iPhone, mô hình chạy ngay trong máy, không cần máy chủ. Ở đây em dùng điện thoại chụp lại màn hình đang hiện ảnh mèo, kết quả là mèo, 58,3 phần trăm. Ảnh chụp có cả màn hình nên mô hình còn thấy các lớp như screen và monitor. Bây giờ em xin chạy thử.

## Slide 29 · Conclusion

Tóm lại, trên CIFAR-10 RepViT chính xác hơn MobileNetV3, 96,27 so với 94,60 phần trăm. Sau khi gộp nhánh, RepViT cũng nhanh hơn trên máy em đo, và là CNN thuần nên dễ đưa lên điện thoại.

Về hạn chế: đây là áp dụng RepViT chứ không tái hiện bài báo, chạy một lần, trọng số khởi đầu khác nhau, và chỉ đánh giá trên một bộ dữ liệu ảnh nhỏ. Hướng tiếp theo là chạy nhiều lần và đưa mô hình ba lớp vào demo.

## Slide 30 · References

[Lướt qua] Đây là các tài liệu em tham khảo.
