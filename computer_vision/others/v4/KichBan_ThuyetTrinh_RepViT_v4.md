# Kịch bản thuyết trình (bản v4, 27 slide): Phân loại ảnh chó, mèo, chim bằng RepViT

Đi theo `BaoCao_RepViT_v4.pptx`. Kế hoạch 26,25 phút (gồm 3 phút demo), còn nhiều thời gian hỏi đáp trong giới hạn 40 phút.

**Cách đọc**
- Chữ thường là lời nói. Chữ trong *[ngoặc vuông nghiêng]* là thao tác, không đọc.
- Chỗ `……` là chỗ bạn tự điền.
- Đây là gợi ý, nên nói theo ý mình. Nhớ con số và ý chính quan trọng hơn nhớ nguyên câu.

**Mốc giờ cần nhìn đồng hồ**

| Hết slide | Phải ở khoảng |
|---|---|
| 5 (xong phần bài toán) | 03:00 |
| 8 (xong đường đi của một ảnh) | 06:00 |
| 15 (xong phần phương pháp) | 14:15 |
| 23 (bắt đầu demo) | 21:15 |
| Demo xong | 24:15 |
| 25 (kết luận) | 26:15 |

**Nếu bị trễ:** ở slide 14, 15, 17, 20 chỉ nói câu chốt; demo 2 ảnh thay vì 4.

---

## Mở đầu

### Slide 1 · Trang bìa (00:00 – 00:15)

Em chào thầy/cô và các bạn. Em là ……. Đề tài của em là phân loại ảnh chó, mèo, chim bằng RepViT, bài báo tại CVPR 2024. Đây là đồ án **áp dụng** RepViT, không phải tái hiện bài báo.

### Slide 2 · Thành viên và phạm vi (00:15 – 00:45)

Em làm đồ án một mình, mã số ……, mức độ hoàn thành ……. *[Chỉ ba ô]* Kiến trúc, trọng số và hàm gộp nhánh là của tác giả. MobileNetV3 và dữ liệu là có sẵn. Phần của em là huấn luyện, đánh giá, đo độ trễ, demo web, app điện thoại và mọi số liệu thực nghiệm. Em chưa cài distillation, và độ trễ so sánh đo trên Mac.

---

## Lý do và bài toán

### Slide 3 · Lý do chọn đề tài (00:45 – 01:30)

Trên điện thoại, mô hình phải vừa chính xác vừa nhanh. ViT nhẹ chính xác nhưng khó triển khai, CNN thì dễ triển khai. Bài báo hỏi: thiết kế của ViT có giúp CNN nhẹ tốt hơn không? *[Chỉ đường đỏ]* RepViT cao hơn ở cùng độ trễ.

Em chọn đề tài vì bài báo mới, có mã công khai, gắn với môn học và vừa sức một người.

### Slide 4 · Phát biểu bài toán (01:30 – 02:30)

*[Đi theo mũi tên]* **Đầu vào** là một ảnh màu bất kỳ, có một đối tượng chính là chim, mèo hoặc chó. Ảnh được đưa về tensor 3 nhân 224 nhân 224. **Đầu ra** là ba xác suất tính bằng softmax, tổng bằng 1, và nhãn là lớp có xác suất lớn nhất.

Đây là học có giám sát kết hợp học chuyển giao. Đồ án không định vị đối tượng, và không có lớp "khác", nên ảnh lạ vẫn bị gán vào một trong ba lớp.

*[Chỉ ô dưới]* Còn bài toán của bài báo là thiết kế một mạng xương sống nhẹ, vừa chính xác trên ImageNet vừa nhanh trên iPhone 12.

### Slide 5 · Hình minh họa (02:30 – 03:00)

Một ví dụ thật: ảnh test đi qua tiền xử lý và RepViT, ra xác suất chó 99,98%, đúng nhãn. Cái khó là ảnh gốc chỉ 32 nhân 32, nên mèo và chó dễ giống nhau.

---

## Phương pháp (30 điểm)

### Slide 6 · Một ảnh đi qua bốn bước (03:00 – 04:15)

Phương pháp gồm bốn bước: tiền xử lý, trích đặc trưng, phân loại và quyết định.

*[Đi theo mũi tên]* Ảnh được đưa về 224. Stem gồm hai tích chập stride 2, cho ra 48 kênh cỡ 56 nhân 56. Stage 1 giữ kích thước đó. Mỗi stage sau bắt đầu bằng một lớp giảm mẫu: 96 kênh cỡ 28, rồi 192 kênh cỡ 14, rồi 384 kênh cỡ 7. Quy luật là bản đồ nhỏ dần, số kênh tăng dần.

Cuối cùng, gộp trung bình còn 384 số, qua lớp phân loại ra 1000 xác suất. *[Chỉ ô cam]* Bước quyết định là phần em thêm cho demo.

### Slide 7 · Tiền xử lý và bản đồ đặc trưng (04:15 – 05:15)

Đây là ảnh mèo thật trong tập validation ImageNet. Cạnh ngắn đưa về 256, cắt giữa 224, rồi chuẩn hóa. Ví dụ điểm giữa có giá trị 132, kênh đỏ thành khoảng 0,14.

*[Hàng dưới, từ trái sang phải]* Đây là đầu ra thật của mô hình, em lấy bốn kênh đầu mỗi tầng, không chọn tay. Ở stem còn thấy đường lông và mắt mèo. Càng sâu, bản đồ càng thô, đến cuối chỉ còn 7 nhân 7 nhưng có 384 kênh.

### Slide 8 · Phân loại và quyết định (05:15 – 06:00)

*[Bảng trái]* Trong 1000 xác suất có 5 lớp mèo nhà: tabby gần 60%, Egyptian cat 24%, tiger cat 12%. *[Cột giữa]* Cộng lại được 96,2% cho nhóm mèo, vượt ngưỡng 50% nên trả lời là mèo. Bài báo chỉ dừng ở 1000 lớp; cộng nhóm và đặt ngưỡng là cách của đồ án.

### Slide 9 · MobileNetV3, ViT và ý tưởng (06:00 – 07:00)

Giờ em giải thích vì sao khối được thiết kế như vậy. **Token mixer** trộn thông tin theo không gian, **channel mixer** trộn giữa các kênh. *[Hai sơ đồ]* ViT tách riêng hai phần. MobileNetV3 để tích chập theo chiều sâu, gọi là DW, kẹp giữa hai tích chập 1×1, nên hai vai trò dính vào nhau.

*[Bên phải]* Tác giả xuất phát từ MobileNetV3, đổi từng bước và giữ thay đổi dựa trên độ trễ đo thật. Từ 71,5% ở 1,01 mili giây, sau tám bước thành RepViT.

### Slide 10 · Tám bước cải tiến (07:00 – 08:15)

Đây là bảng quan trọng nhất, tám bước cộng dồn. *[Đọc từ trên xuống]* Bước 1 tách hai mixer: nhanh hơn nhưng **giảm** 3,2 điểm. Bước 2 giảm tỉ lệ mở rộng, tăng độ rộng: tăng 5,2 điểm. Bước 3 và 4 đổi phần đầu mạng và lớp giảm mẫu. Bước 5 đơn giản hóa bộ phân loại, mất 0,6 điểm nhưng nhanh hơn. Bước 6 phân bố lại số khối, tăng 2,1 điểm. Bước 7, 8 chỉnh kernel và vị trí SE.

Tổng cộng **tăng 5,9 điểm và nhanh hơn 0,14 mili giây**.

### Slide 11 · Bước 1: khối RepViT (08:15 – 09:15)

*[So hình a và b]* Tác giả đưa DW lên đầu khối để làm token mixer đứng riêng, đưa lớp SE ra sau nó. Hai lớp 1×1 còn lại thành channel mixer, giống mạng truyền thẳng của ViT, có kết nối tắt. Khi huấn luyện thêm các nhánh song song, khi suy luận gộp lại.

Kết quả là khối giống cấu trúc của ViT nhưng hoàn toàn bằng tích chập. Riêng bước này làm độ chính xác tạm giảm.

### Slide 12 · Tái tham số hóa (09:15 – 10:30)

Chữ "Rep" nói về kỹ thuật này: **huấn luyện nhiều nhánh để học tốt hơn, suy luận một nhánh để chạy nhanh.**

*[Các ô kernel]* Gộp được vì tích chập là phép tuyến tính. Kernel 1×1 đệm số 0 thành 3×3. Nhánh đồng nhất là kernel có số 1 ở giữa. Cộng ba kernel lại thành một.

*[Công thức]* Có ba bước. A, gộp batch normalization vào tích chập. B, cộng ba nhánh. C, gộp lớp batch normalization sau phép cộng. Đầu ra không đổi về toán học, còn tính toán và truy cập bộ nhớ ít hơn.

### Slide 13 · Ví dụ số (10:30 – 11:30)

Em làm ví dụ trên một kênh. *[Hàng ô]* Cộng ba kernel được V, ô giữa là âm 2 cộng 2 cộng 1, bằng 1.

*[Cột trái]* Cách một, tính ba nhánh tại điểm giữa: âm 2, 6 và 3, cộng được 7, qua batch normalization được 9. *[Cột phải]* Cách hai, gộp trước: kernel bằng 2 lần V, độ lệch bằng âm 5. Một tích chập được 14, cộng độ lệch được 9.

Hai cách cùng kết quả. Em đã chạy lại bằng đúng khối của tác giả.

### Slide 14 · Bảy bước còn lại (11:30 – 13:00)

*[Đọc theo hàng]* Bước 2: mạng truyền thẳng hẹp hơn thì nhanh, phần dư dùng để mạng rộng hơn, từ 68,3 lên 73,5%. Bước 3 và 4: phần đầu mạng đơn giản hơn, lớp giảm mẫu sâu hơn để đỡ mất thông tin, lên 75,4%.

Bước 5 và 6 đi cùng nhau: bớt ở bộ phân loại, mất 0,6 điểm nhưng tiết kiệm 0,19 mili giây, rồi dồn khối vào stage 3, lên 76,9%.

Bước 7 chỉ dùng kernel 3×3. Bước 8 đặt SE xen kẽ. *[Ô dưới]* Xen kẽ cho độ chính xác gần bằng đặt ở mọi khối mà nhanh hơn. Kết quả cuối là 77,4%.

### Slide 15 · Khác biệt và số chính của bài báo (13:00 – 14:15)

*[Bảng trái]* So với MobileNetV3: tách hai mixer, token mixer nhiều nhánh, tỉ lệ mở rộng bằng 2, phần đầu và bộ phân loại đơn giản hơn, chỉ kernel 3×3.

*[Bảng phải]* Cùng mức 0,9 mili giây, không distillation, RepViT đạt 77,4%, cao hơn ba mô hình còn lại từ 1,5 đến 3,7 điểm. RepViT không dùng self-attention nhưng mượn cấu trúc của ViT.

*[Ba số lớn]* Có distillation, bản M0.9 đạt 78,7%. Làm bộ mã hóa cho Segment Anything thì chạy 44,8 mili giây, so với 482 của MobileSAM. Phần này em không chạy lại.

---

## Thực nghiệm và demo của đồ án

### Slide 16 · Dữ liệu (14:15 – 15:15)

Kết quả chính dùng CIFAR-10, lấy ba lớp chim, mèo, chó. *[Bảng trái]* Có 13.500 ảnh huấn luyện, 1.500 validation và 3.000 test, ba lớp cân bằng. Validation dùng chọn epoch, test chỉ dùng cuối.

*[Bên phải]* Thực nghiệm bổ sung dùng Imagenette, 10 lớp của ImageNet, 9.469 ảnh huấn luyện và 3.925 ảnh validation.

### Slide 17 · Độ đo (15:15 – 16:15)

*[Ma trận, lớp Mèo]* TP là mèo đoán đúng: 958. FP là không phải mèo mà đoán là mèo: 59. FN là mèo bị đoán thành lớp khác: 42.

Precision được 94,20%, recall 95,80%, F1 là trung bình điều hòa, 94,99%. Accuracy là 2.888 trên 3.000, bằng 96,27%. F1 chung lấy trung bình ba lớp.

Em đo thêm độ trễ, số tham số và thời gian huấn luyện.

### Slide 18 · Kết quả CIFAR-10 (16:15 – 17:30)

*[Bốn số lớn]* RepViT-M0.9 đạt 96,27%, MobileNetV3-L đạt 94,60%, tức RepViT sai ít hơn 50 ảnh. Sau khi gộp nhánh, độ trễ là 5,74 so với 6,63 mili giây.

*[Bảng thiết lập]* Cả hai tinh chỉnh toàn bộ tham số 10 epoch trên MacBook M3 Pro. Em lưu ý trọng số khởi đầu khác nhau: RepViT dùng trọng số tác giả huấn luyện có distillation, MobileNetV3 dùng trọng số của torchvision. Và đây là một lần chạy.

### Slide 19 · Phân tích lỗi (17:30 – 18:15)

*[Hai ma trận]* Phần lớn lỗi là nhầm giữa mèo và chó: 78 trên 112 với RepViT, 112 trên 162 với MobileNetV3. *[Ảnh ví dụ, chọn tự động]* Ba ảnh trái RepViT đoán đúng, ba ảnh phải đoán sai, có trường hợp sai mà vẫn rất tự tin.

### Slide 20 · Độ trễ và gộp nhánh (18:15 – 19:00)

Trước khi gộp, RepViT mất 14,30 mili giây, **chậm hơn** MobileNetV3. Sau khi gộp còn 5,74, giảm 59,9% và nhanh hơn, accuracy giữ nguyên. Vậy triển khai RepViT phải gộp nhánh. Kết quả chỉ đúng cho máy em dùng.

### Slide 21 · Imagenette, học từ đầu (19:00 – 20:15)

Để bỏ yếu tố trọng số có sẵn, em huấn luyện từ đầu, ba đợt, mỗi đợt 100 epoch. Đợt sau học tiếp trọng số đợt trước với learning rate khởi động lại.

*[Biểu đồ số ảnh sai]* Đợt 1, **MobileNetV3 chính xác hơn**, ít hơn 46 ảnh sai. Đợt 2 và 3 coi như hòa, chỉ chênh một và hai ảnh; đợt 3 là 94,27% và 94,22%. *[Số cam]* RepViT sau khi gộp vẫn nhanh hơn: 5,63 so với 6,66 mili giây. Vì sao khoảng cách thu hẹp thì em chưa kiểm chứng.

### Slide 22 · Demo web (20:15 – 20:30)

Demo web gồm giao diện React và backend FastAPI. Mô hình đang chạy là trọng số ImageNet của tác giả, **không phải** mô hình ba lớp em vừa đánh giá.

### Slide 23 · App điện thoại (20:30 – 21:15)

Em còn làm app iPhone. *[Chỉ sơ đồ]* Mô hình nằm ngay trong app, chạy bằng TensorFlow Lite trên CPU của điện thoại, không cần backend. Em đã kiểm tra bản chuyển đổi cho cùng kết quả đứng đầu với PyTorch.

*[Chỉ hai ảnh chụp]* Ở đây em dùng điện thoại chụp lại màn hình đang hiện ảnh mèo. Kết quả là mèo, 58,3%. Mô hình còn thấy các lớp screen, monitor, television, vì ảnh chụp có cả màn hình. Thời gian 106,77 mili giây là một lần chạy trên máy này, không so với bài báo. Bây giờ em xin chạy thử.

### Demo trực tiếp (21:15 – 24:15)

*[Chuẩn bị trước buổi báo cáo: chạy backend trong `demo_project/backend` bằng `uv run uvicorn main:app`; chạy frontend trong `demo_project/frontend` bằng `VITE_API_URL=/api npm run dev`; mở http://localhost:5173; để sẵn 4 ảnh: mèo, chó, chim, và một vật khác như quả chuối. Chạy thử một lần.]*

*[Chuyển sang trình duyệt]* Đây là trang demo. Phía trên ghi tên mô hình đang chạy và thiết bị. Em chọn ảnh hoặc kéo thả vào khung này.

*[Tải ảnh mèo]* Kết quả hiện nhãn, xác suất, thời gian dự đoán và điểm từng nhóm. Danh sách bên dưới là 20 lớp ImageNet cao nhất, ở đây là các giống mèo, đúng như phép cộng nhóm em đã trình bày.

*[Tải ảnh chó]* Với ảnh chó, các lớp đứng đầu là các giống chó.

*[Tải ảnh chim]* Ảnh chim cũng tương tự.

*[Tải ảnh quả chuối]* Cuối cùng là một ảnh ngoài các nhóm. Không nhóm nào đạt 50% nên hệ thống trả lời "không chắc chắn". Giao diện có thêm vài nhóm thử nghiệm em chưa đánh giá định lượng.

*[Nếu chiếu được màn hình điện thoại và còn giờ: mở app RepViT Studio, bấm "Chụp ảnh" hoặc chọn một ảnh trong máy. Nếu không chiếu được thì bỏ qua, đã có ảnh ở slide 23.]*

Em xin quay lại slide.

> Nếu demo lỗi: "Do sự cố kỹ thuật, em xin minh họa bằng ảnh chụp trên slide", rồi chuyển tiếp. Không sửa lỗi trước lớp.

---

## Nhận xét và kết luận

### Slide 24 · Ưu điểm và hạn chế (24:15 – 25:15)

Theo em, RepViT có ưu điểm là CNN thuần dễ triển khai, đánh đổi tốt theo bài báo, và tái tham số hóa không tốn thêm khi suy luận. Hạn chế là huấn luyện tốn kém, độ trễ chỉ đo trên thiết bị Apple, và ablation cộng dồn không tách được từng thay đổi.

Về đồ án, quan trọng nhất là trên CIFAR-10 hai mô hình khởi đầu khác nhau, nên mức hơn 1,67 điểm chưa chắc do kiến trúc. Ngoài ra dữ liệu nhỏ, mỗi thiết lập chạy một lần, và demo chưa dùng mô hình ba lớp.

### Slide 25 · Kết luận (25:15 – 26:15)

*[Bảng]* Trên CIFAR-10 RepViT cao hơn. Trên Imagenette, đợt 1 MobileNetV3 cao hơn, các đợt sau hòa. Vì vậy em không kết luận mô hình nào chính xác hơn nói chung. Điều ổn định là RepViT nhanh hơn sau khi gộp nhánh.

Hướng tiếp theo: chạy nhiều seed, so sánh công bằng hơn, và huấn luyện ImageNet đầy đủ. Em đã thử nhưng mới được 3 epoch, top-1 10,78%, thì dừng vì hết thời gian.

### Slide 26 · Tài liệu tham khảo

*[Lướt qua]* Đây là các tài liệu em tham khảo.

### Slide 27 · Cảm ơn và hỏi đáp (26:15)

Ba ý cần nhớ: RepViT là CNN thuần mượn thiết kế của ViT; nhiều nhánh khi huấn luyện, một nhánh khi suy luận; và kết quả của đồ án phụ thuộc vào thiết lập thử nghiệm. Em cảm ơn thầy/cô và các bạn. Em xin nhận câu hỏi.

---

## Hỏi đáp: câu trả lời chuẩn bị sẵn

Bản v4 không có slide dự phòng, bạn trả lời bằng lời và chỉ lại slide liên quan. Trả lời câu chính trước, sau đó mới giải thích.

**Là CNN thì vì sao tên có chữ "ViT"?**
Dạ, "ViT" nói về góc nhìn thiết kế. RepViT mượn cách tách token mixer và channel mixer, mạng truyền thẳng tỉ lệ nhỏ, phần đầu và bộ phân loại đơn giản của ViT nhẹ. Nó không dùng self-attention.

**Gộp nhánh có làm đổi kết quả không?** *(slide 12, 20)*
Dạ về toán học thì không, vì các phép được gộp đều tuyến tính khi suy luận; sai khác chỉ do làm tròn số. Em đo lại thì accuracy giữ nguyên 96,27%. Chỉ được gộp sau khi huấn luyện xong, lúc batch normalization dùng trung bình và phương sai tích lũy.

**Distillation là gì, đồ án có dùng không?**
Dạ là cho mô hình nhỏ học thêm từ dự đoán của một mô hình lớn, gọi là mô hình thầy. Bài báo dùng RegNetY-16GF làm thầy. Với M0.9, 300 epoch, top-1 là 77,4% khi không có và 78,7% khi có. Em không cài distillation, nhưng trọng số RepViT em dùng để tinh chỉnh đã được tác giả huấn luyện có distillation.

**So sánh hai mô hình có công bằng không?** *(slide 18)*
Dạ trên CIFAR-10 thì chưa hoàn toàn: dữ liệu, tiền xử lý và siêu tham số giống nhau, nhưng trọng số khởi đầu và lớp phân loại khác nhau. Imagenette huấn luyện từ đầu loại bỏ khác biệt về trọng số có sẵn, nhưng siêu tham số chung chưa chắc hợp với cả hai.

**Vì sao độ trễ khác bài báo?** *(slide 20)*
Dạ khác thiết bị và trình thực thi: bài báo dùng Core ML trên iPhone 12, được 0,9 mili giây; em dùng PyTorch trên GPU của Mac, được 5,74. Hai số không so trực tiếp được. Chi tiết hơn thì em chưa phân tích.

**Tích chập DW và SE tính thế nào?**
Dạ DW dùng mỗi kênh một bộ lọc nên số phép tính bằng k bình phương nhân C nhân H nhân W. Ví dụ 48 sang 48 kênh, tích chập 3×3 thường cần 20.736 tham số, DW cộng 1×1 cần 2.736. SE gộp trung bình mỗi kênh thành một số, qua hai lớp nhỏ và sigmoid, rồi nhân trọng số vào từng kênh.

**Đưa ảnh không phải chó, mèo, chim thì sao?**
Dạ mô hình ba lớp luôn phải chọn một trong ba, ngưỡng 0,5 chỉ lọc được khi mô hình phân vân. Demo dùng mô hình 1000 lớp nên ảnh lạ thường rơi vào nhóm khác. Em chưa đo định lượng khả năng này.

**Mô hình có bị quá khớp không?**
Dạ ở epoch cuối, train loss thấp hơn nhiều so với val loss, ví dụ RepViT là 0,0148 so với 0,0907, nên em chọn epoch theo validation: epoch 8 với RepViT và epoch 7 với MobileNetV3.

**Bài báo nói 5,1 triệu tham số, sao em ghi 4,72 triệu?**
Dạ 5,1 triệu là mô hình 1000 lớp. Của em chỉ có 3 hoặc 10 lớp nên lớp phân loại nhỏ hơn, còn khoảng 4,72 triệu.

**Vì sao chọn MobileNetV3-L để so sánh?**
Dạ vì đó là baseline mà bài báo xuất phát để cải tiến, và số tham số khá gần.

**Vì sao trên Imagenette đợt 1 RepViT thấp hơn?**
Dạ em chưa kiểm chứng nguyên nhân. Một giả thuyết là RepViT cần huấn luyện lâu hơn, nhưng em chưa có thí nghiệm riêng để xác nhận.

**Vì sao Bảng 7 (78,74%) khác Hình 2 (77,4%)?**
Dạ 78,7% trùng với kết quả có distillation ở Bảng 1, còn Hình 2 không dùng distillation. Em suy ra Bảng 7 đo trong điều kiện có distillation.

**App điện thoại chạy 106 mili giây, sao bài báo chỉ 0,9?** *(slide 23)*
Dạ khác cả thiết bị lẫn cách chạy: bài báo dùng Core ML trên iPhone 12, app của em chạy TensorFlow Lite trên CPU của iPhone 11 Pro Max, và đó chỉ là một lần đo. Em không so sánh hai con số này.

**Vì sao cùng ảnh mèo mà app ra 58,3%, web ra 96,2%?** *(slide 22, 23)*
Dạ hai đầu vào khác nhau: web dùng file ảnh gốc, còn trên điện thoại là ảnh chụp lại màn hình, có thêm khung màn hình. Ngoài ra điện thoại đổi cỡ ảnh bằng bộ lọc riêng. Em chưa tách riêng ảnh hưởng của từng yếu tố.

**Kết quả ImageNet-1K em tự huấn luyện thế nào?**
Dạ RepViT-M0.9, batch 64, không distillation, không repeated augmentation. Sau 3 epoch trên 50.000 ảnh validation, top-1 10,78%, top-5 26,22%. Em dừng vì giới hạn thời gian nên không so với kết quả 300 epoch của bài báo.

**Nếu gặp câu chưa biết:**
"Dạ phần này em chưa tìm hiểu kỹ nên không dám khẳng định. Em xin ghi nhận và tìm hiểu thêm."
