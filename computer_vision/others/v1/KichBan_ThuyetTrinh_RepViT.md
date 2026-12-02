# Kịch bản thuyết trình: Phân loại ảnh chó, mèo, chim bằng RepViT

Đi theo `BaoCao_RepViT.pptx`. Tổng 35,5 phút (gồm 3,5 phút demo), còn khoảng 4,5 phút hỏi đáp.

**Cách đọc**
- Chữ thường là lời nói. Chữ trong *[ngoặc vuông nghiêng]* là thao tác, không đọc.
- Chỗ `……` là chỗ bạn tự điền.
- Đây là gợi ý, nên nói theo ý mình. Nhớ con số và ý chính quan trọng hơn nhớ nguyên câu.

**Mốc giờ cần nhìn đồng hồ**

| Hết slide | Phải ở khoảng |
|---|---|
| 7 (xong phần bài toán) | 05:45 |
| 19 (xong phần phương pháp) | 18:45 |
| 21 (xong phần bài báo) | 20:45 |
| 33 (bắt đầu demo) | 29:45 |
| Demo xong | 33:15 |
| 36 (kết luận) | 35:30 |

**Nếu bị trễ:** rút ngắn slide 19, 21, 26, 28, 30 (mỗi slide chỉ nói câu chốt), và demo 3 ảnh thay vì 4.

---

## Mở đầu

### Slide 1 · Trang bìa (00:00 – 00:15)

Em chào thầy/cô và các bạn. Em là ……. Đề tài của em là phân loại ảnh chó, mèo, chim bằng RepViT, dựa trên bài báo RepViT tại CVPR 2024. Em xin nói trước: đây là đồ án **áp dụng** RepViT, không phải tái hiện lại bài báo.

### Slide 2 · Thành viên và nội dung (00:15 – 00:45)

Em làm đồ án một mình, mã số sinh viên ……, mức độ hoàn thành ……. Bài trình bày gồm sáu phần: lý do chọn đề tài, bài toán, phương pháp, kết quả của bài báo, thực nghiệm và demo của em, cuối cùng là nhận xét và kết luận. Ở góc phải nhiều slide có nhãn cho biết nội dung đó là của tác giả hay của em.

---

## Phần 1 · Lý do và cơ sở

### Slide 3 · Vì sao cần mô hình thị giác nhẹ (00:45 – 01:45)

Muốn đưa mô hình thị giác lên điện thoại hay thiết bị biên thì mô hình phải vừa chính xác vừa nhanh, trong khi tài nguyên rất hạn chế.

Hiện nay Vision Transformer bản nhẹ, gọi tắt là ViT nhẹ, cho độ chính xác và độ trễ tốt. Nhưng phần cứng và thư viện hỗ trợ cho chúng còn hạn chế, và độ trễ tăng nhanh khi ảnh có độ phân giải lớn. Ngược lại, CNN dùng phép tích chập, vốn được tối ưu rất kỹ, nên dễ triển khai hơn.

*[Chỉ khối "Lý do chọn đề tài"]* Em chọn đề tài này vì bài báo mới, có mã nguồn và trọng số công khai nên em kiểm chứng được. Nội dung gắn trực tiếp với môn học. Bài toán chó, mèo, chim đủ gọn để một người huấn luyện trên laptop và làm demo.

### Slide 4 · Câu hỏi nghiên cứu (01:45 – 02:45)

Bài báo đặt một câu hỏi: **các thiết kế kiến trúc của ViT nhẹ có giúp CNN nhẹ tốt hơn không?**

Tác giả quan sát rằng cả CNN và ViT nhẹ đều dùng tích chập để học đặc trưng cục bộ, nhưng sự khác nhau về cấu trúc khối và thiết kế tổng thể chưa được xem xét kỹ.

*[Chỉ vào Hình 1]* Trục ngang là độ trễ đo trên iPhone 12, trục dọc là độ chính xác top-1 trên ImageNet. Càng lên cao và sang trái càng tốt. Đường của RepViT nằm trên các mô hình khác ở cùng mức độ trễ. Mốc đáng chú ý là bản M1.0 đạt trên 80% top-1 với độ trễ khoảng 1 mili giây, trong điều kiện huấn luyện có distillation.

---

## Phần 2 · Phát biểu bài toán

### Slide 5 · Bài toán của bài báo (02:45 – 03:30)

Bài toán của bài báo là **thiết kế một mạng xương sống nhẹ**. Đầu vào là ảnh màu 224 nhân 224, đầu ra là điểm số cho 1000 lớp của ImageNet.

Có hai mục tiêu đối nghịch: chính xác cao và độ trễ thấp. Độ trễ được đo thật trên iPhone 12, vì số phép tính hay số tham số không phản ánh đúng tốc độ. Ngoài ra mạng phải dùng lại được cho các bài toán khác như phát hiện vật thể và phân đoạn.

### Slide 6 · Bài toán của đồ án (03:30 – 05:00)

Còn đây là bài toán của em.

**Đầu vào** là một ảnh màu RGB kích thước bất kỳ, trong đó có một đối tượng chính là chim, mèo hoặc chó. Ảnh được tiền xử lý thành tensor 3 nhân 224 nhân 224.

**Đầu ra** là một vector ba xác suất, tính bằng softmax, có tổng bằng 1. Nhãn dự đoán là lớp có xác suất lớn nhất. Riêng ở chương trình demo, nếu xác suất lớn nhất dưới 0,5 thì hệ thống trả lời "không chắc chắn".

Đây là học có giám sát kết hợp học chuyển giao, đánh giá trên tập kiểm tra tách riêng.

Em cũng nói rõ phần ngoài phạm vi. Đồ án không định vị đối tượng, tức không phải phát hiện vật thể. Mô hình ba lớp không có lớp "khác", nên một ảnh lạ vẫn bị gán vào một trong ba lớp. Và ảnh có nhiều đối tượng cũng chỉ nhận một nhãn.

### Slide 7 · Hình minh họa (05:00 – 05:45)

*[Đi theo mũi tên từ trái sang phải]* Đây là một ví dụ thật. Ảnh test đi qua tiền xử lý, vào RepViT-M0.9, ra ba xác suất: chó 99,98%, chim và mèo gần bằng 0. Dự đoán là chó, đúng với nhãn thật.

*[Chỉ các ảnh mẫu bên dưới]* Cái khó là ảnh gốc chỉ 32 nhân 32 điểm ảnh nên mất nhiều chi tiết, tư thế và nền rất đa dạng, và mèo với chó dễ giống nhau. Phần kết quả sẽ cho thấy đúng điều này.

---

## Phần 3 · Phương pháp (phần quan trọng nhất, 30 điểm)

### Slide 8 · Kiến thức nền (05:45 – 07:00)

Trước khi vào RepViT, em nhắc hai khái niệm. **Token mixer** trộn thông tin theo không gian, giữa các vị trí trong ảnh. **Channel mixer** trộn thông tin giữa các kênh tại từng vị trí.

Khối ViT tách riêng hai phần này: self-attention là token mixer, mạng truyền thẳng FFN là channel mixer, mỗi phần có kết nối tắt riêng.

*[Chỉ khối MobileNetV3]* Khối MobileNetV3 thì khác. Nó dùng tích chập 1×1 để mở rộng kênh, rồi tích chập 3×3 theo chiều sâu, viết tắt là DW, rồi 1×1 thu hẹp kênh. DW dùng mỗi kênh một bộ lọc nên chỉ trộn không gian. Như vậy phép trộn không gian bị kẹp giữa hai phép trộn kênh, hai vai trò dính vào nhau. Ngoài ra có khối Squeeze-and-Excitation, gọi là SE, gán trọng số cho từng kênh theo ảnh đầu vào.

Vì sao DW nhẹ? Ví dụ từ 48 kênh sang 48 kênh, tích chập 3×3 thường cần 20.736 tham số, còn DW cộng 1×1 chỉ cần 2.736, ít hơn khoảng 7,6 lần.

### Slide 9 · Ý tưởng (07:00 – 08:00)

Ý tưởng của bài báo: lấy một CNN nhẹ chuẩn là MobileNetV3-L, rồi "hiện đại hóa" dần theo thiết kế của ViT nhẹ.

Baseline đạt 71,5% với độ trễ 1,01 mili giây. Tác giả thay đổi ở ba mức: thiết kế khối, thiết kế vĩ mô và thiết kế vi mô. Kết quả cuối là RepViT-M0.9 đạt 77,4% với 0,87 mili giây.

Về cách làm có ba điểm. Một, mọi quyết định dựa trên độ trễ đo thật trên iPhone 12. Hai, công thức huấn luyện được đồng bộ trước, theo DeiT, 300 epoch trên ImageNet, và ở giai đoạn này chưa dùng distillation. Ba, thay đổi từng bước, đo lại, giữ thay đổi rồi mới sang bước sau.

### Slide 10 · Bảng ablation (08:00 – 09:15)

Đây là bảng quan trọng nhất của phương pháp: tám bước sau baseline, cộng dồn. Cột chênh lệch là em tính từ số của bài báo.

*[Đọc bảng từ trên xuống]* Bước 1, tách token mixer và channel mixer: độ trễ giảm từ 1,01 xuống 0,81, nhưng độ chính xác **giảm** 3,2 điểm. Bước 2, giảm tỉ lệ mở rộng và tăng độ rộng: tăng 5,2 điểm, bù lại hoàn toàn.

Bước 3 và 4 thay stem và lớp giảm mẫu, tăng thêm gần 2 điểm. Bước 5 đơn giản hóa bộ phân loại: mất 0,6 điểm nhưng nhanh hơn đáng kể. Bước 6 phân bố lại số khối ở các stage: tăng 2,1 điểm. Bước 7 và 8 chỉnh kernel và vị trí SE.

Tổng cộng, so với baseline: **tăng 5,9 điểm và nhanh hơn 0,14 mili giây**. Có những bước một mình nó làm xấu đi một chỉ số, nhưng cả chuỗi thì cả hai chỉ số đều tốt hơn. Bây giờ em đi vào từng bước.

### Slide 11 · Bước 1: khối RepViT (09:15 – 10:30)

*[So hình (a) với hình (b)]* Bên trái là khối MobileNetV3, bên phải là khối RepViT. Có bốn thay đổi.

Thứ nhất, đưa tích chập 3×3 DW lên đầu khối, để nó thành token mixer đứng riêng. Thứ hai, đưa lớp SE ra sau DW, vì SE phụ thuộc vào tương tác không gian. Thứ ba, hai lớp 1×1 còn lại thành channel mixer, đóng vai trò giống FFN của ViT, có kết nối tắt. Thứ tư, khi huấn luyện thêm các nhánh song song: 1×1 DW và nhánh đồng nhất, đến khi suy luận thì gộp lại.

Kết quả là một khối có cấu trúc giống MetaFormer nhưng hoàn toàn bằng tích chập. Em lưu ý: riêng bước này làm độ trễ giảm còn 0,81 mili giây nhưng độ chính xác tạm xuống 68,3%.

### Slide 12 · Tái tham số hóa (10:30 – 12:00)

Đây là kỹ thuật mà chữ "Rep" trong tên RepViT nhắc tới, gốc từ RepVGG.

Ý tưởng: **khi huấn luyện dùng nhiều nhánh để học tốt hơn, khi suy luận gộp thành một nhánh để chạy nhanh.**

*[Chỉ các ô kernel]* Vì sao gộp được? Vì tích chập là phép tuyến tính. Tổng đầu ra của nhiều nhánh bằng đầu ra của một tích chập có kernel là tổng các kernel. Nhánh 3×3 giữ nguyên. Kernel 1×1 được đệm thêm số 0 thành 3×3, giá trị nằm ở giữa. Nhánh đồng nhất cũng viết được thành kernel 3×3 có số 1 ở giữa. Cộng ba kernel lại, ô giữa là w cộng u cộng 1.

*[Chỉ công thức A, B, C]* Cụ thể có ba bước. Bước A, gộp batch normalization vào tích chập: nhân trọng số với gamma chia cho độ lệch chuẩn, và điều chỉnh lại độ lệch. Bước B, cộng ba nhánh thành một kernel và một độ lệch. Bước C, gộp tiếp lớp batch normalization nằm sau phép cộng.

Sau đó không còn kết nối tắt và batch normalization khi suy luận, nên bớt tính toán và bớt truy cập bộ nhớ, còn đầu ra về mặt toán học không đổi. Hàm gộp là của tác giả, em gọi lại trong đồ án.

### Slide 13 · Bước 2: tỉ lệ mở rộng (12:00 – 12:45)

FFN của ViT thường mở rộng 4 lần, MobileNetV3 mở rộng từ 2,3 đến 6 lần, khá tốn thời gian. RepViT dùng tỉ lệ 2 ở mọi stage, độ trễ giảm còn 0,65. Phần ngân sách tiết kiệm được dùng để làm mạng rộng hơn: 48, 96, 192, 384 kênh. Kết quả 73,5% ở 0,89 mili giây.

*[Chỉ bảng đối chứng]* Nếu chỉ đổi tỉ lệ và độ rộng trên khối cũ thì được 73,0%, thấp hơn và chậm hơn. Vậy cách tách khối ở bước 1 thực sự có ích.

### Slide 14 · Bước 3, 4: stem và giảm mẫu (12:45 – 13:45)

Stem là phần đầu mạng, xử lý ảnh ở độ phân giải cao nhất nên cần đơn giản. Tác giả thay stem phức tạp của MobileNetV3 bằng hai tích chập 3×3, stride 2, với 24 rồi 48 kênh. Kết quả vừa chính xác hơn vừa nhanh hơn: 73,9% và 0,86 mili giây.

*[Chỉ hình bên phải]* Với lớp giảm mẫu, tác giả tách việc giảm kích thước không gian, dùng DW stride 2, khỏi việc đổi số kênh, dùng 1×1. Đồng thời thêm một khối RepViT phía trước và một FFN phía sau để mạng sâu hơn, đỡ mất thông tin. Đổi thêm 0,1 mili giây lấy 1,5 điểm, đạt 75,4%.

### Slide 15 · Bước 5, 6: bộ phân loại và tỉ lệ stage (13:45 – 14:45)

MobileNetV3 có bộ phân loại khá nặng. RepViT bỏ bớt, chỉ còn global average pooling và một lớp tuyến tính. Làm được vì stage cuối đã nhiều kênh hơn sau bước 2. Độ chính xác giảm 0,6 điểm nhưng tiết kiệm 0,19 mili giây.

Khoản tiết kiệm này được dùng để tăng độ sâu. *[Chỉ biểu đồ]* Học theo ViT nhẹ và các ConvNet hiện đại, nhiều khối được dồn vào stage 3, theo tỉ lệ 2, 2, 14, 2. Độ chính xác tăng 2,1 điểm, lên 76,9%.

### Slide 16 · Bước 7, 8: kernel 3×3 và SE (14:45 – 15:45)

Bước 7: thay các tích chập 5×5 bằng 3×3, vì kernel lớn tốn tính toán, tốn truy cập bộ nhớ và ít được trình biên dịch tối ưu. Độ chính xác giữ nguyên, độ trễ giảm nhẹ.

Bước 8: lớp SE giúp mô hình thích nghi theo từng ảnh nhưng làm chậm. RepViT đặt SE xen kẽ, ở các khối thứ 1, 3, 5 trong mỗi stage.

*[Chỉ Bảng 7]* Bảng này cho thấy lợi ích rất rõ. Với bản M0.9, đặt xen kẽ đạt 78,74%, gần bằng đặt ở mọi khối là 78,75%, nhưng nhanh hơn 0,05 mili giây. Các con số ở bảng này cao hơn bảng trước, có vẻ do khác cách huấn luyện.

### Slide 17 · Kiến trúc tổng thể (15:45 – 16:45)

*[Đi từ trái sang phải]* Ảnh 224 nhân 224 qua stem còn 56 nhân 56 với 48 kênh. Sau đó là bốn stage: độ phân giải giảm dần đến 7 nhân 7, số kênh tăng dần đến 384. Stage 3 có nhiều khối nhất. Cuối cùng là global average pooling và một lớp tuyến tính, 1000 lớp trong bài báo, 3 lớp trong đồ án.

*[Chỉ bảng biến thể]* Con số trong tên cho biết độ trễ xấp xỉ trên iPhone 12: M0.9 khoảng 0,9 mili giây, M2.3 khoảng 2,3. Em dùng M0.9, bản nhỏ nhất trong bảng này.

### Slide 18 · Khác biệt so với MobileNetV3-L (16:45 – 17:45)

Slide này tóm tắt các điểm khác biệt. Ba điểm chính:

Một, về cấu trúc khối: MobileNetV3 để token mixer và channel mixer gắn liền, RepViT tách riêng. Hai, token mixer của RepViT có nhiều nhánh khi huấn luyện và gộp lại khi suy luận. Ba, tỉ lệ mở rộng đồng nhất bằng 2.

Các hàng còn lại là stem, giảm mẫu, bộ phân loại đơn giản hơn, dồn khối vào stage 3, chỉ dùng kernel 3×3 và đặt SE xen kẽ. Mỗi thay đổi đều có lý do từ ViT nhẹ hoặc từ phép đo độ trễ. Kết quả từ 71,5% lên 77,4% và nhanh hơn.

### Slide 19 · Khác biệt so với các phương pháp khác (17:45 – 18:45)

Bảng này so các mô hình cùng mức độ trễ 0,9 mili giây, không dùng distillation. MobileOne là CNN đạt 75,9. EfficientFormerV2 và FastViT là mô hình lai, đạt 73,7 và 75,6. RepViT-M0.9 đạt 77,4, cao hơn từ 1,5 đến 3,7 điểm.

So với ViT nhẹ, RepViT không dùng self-attention nhưng vẫn mượn cấu trúc của ViT. So với các CNN nhẹ trước đó, nó thiết kế lại đồng thời cả khối, vĩ mô và vi mô.

Tóm lại, RepViT là **CNN thuần được hiện đại hóa bằng thiết kế của ViT**.

---

## Kết quả của bài báo

### Slide 20 · Phân loại ImageNet (18:45 – 19:45)

Đây là kết quả của **bài báo**, huấn luyện có distillation. *[Đọc theo nhóm độ trễ, hàng đậm là RepViT]*

Ở mức 0,9 mili giây, RepViT-M0.9 đạt 78,7% sau 300 epoch, cao hơn EfficientFormerV2-S0 3 điểm và cao hơn FastViT-T8 2 điểm. Các bản lớn hơn cũng giữ lợi thế, M2.3 đạt 83,7% sau 450 epoch.

Cần lưu ý: ưu thế nằm ở độ chính xác và độ trễ, không phải ở kích thước. M0.9 có nhiều tham số và phép tính hơn EfficientFormerV2-S0.

### Slide 21 · Tái tham số hóa và chuyển giao (19:45 – 20:45)

*[Bảng 6]* Có tái tham số hóa thì top-1 tăng từ 0,20 đến 0,27 điểm. Lợi ích nhất quán nhưng không lớn.

*[Bảng 5]* Làm backbone cho phát hiện vật thể và phân đoạn, RepViT-M1.5 tương đương hoặc cao hơn EfficientFormer-L3 mà nhanh gần gấp đôi.

*[Bảng 3]* Khi thay bộ mã hóa ảnh của Segment Anything, RepViT-SAM chạy trên MacBook M1 Pro trong 44,8 mili giây, so với 482 của MobileSAM, tức nhanh hơn khoảng mười lần. Đồ án của em không chạy lại phần này.

---

## Phần 4 · Thực nghiệm và demo của đồ án

### Slide 22 · Phạm vi và đóng góp (20:45 – 21:15)

Từ đây là phần của em. *[Chỉ ba cột]* Kiến trúc, trọng số huấn luyện sẵn và hàm tái tham số hóa là của tác giả. MobileNetV3 và dữ liệu là có sẵn. Phần của em là mã huấn luyện, đánh giá, đo độ trễ và chương trình demo.

*[Đọc ý trong khung cam]* Đây là áp dụng RepViT, không phải tái hiện bài báo. Em chưa cài distillation, chưa làm lại chuỗi cải tiến, và độ trễ đo trên Mac chứ không phải iPhone.

### Slide 23 · Dữ liệu (21:15 – 22:15)

Dữ liệu chính là CIFAR-10, gồm 60.000 ảnh màu 32 nhân 32 thuộc 10 lớp. Em lấy ba lớp chim, mèo, chó.

*[Chỉ bảng]* Có 13.500 ảnh huấn luyện, 1.500 ảnh validation và 3.000 ảnh test. Validation tách 10% từ tập huấn luyện, chia phân tầng với seed 42, dùng để chọn epoch tốt nhất. Tập test là tập chính thức, chỉ dùng cho đánh giá cuối.

Ba lớp cân bằng nên accuracy không bị lệch. Điểm hạn chế là ảnh rất nhỏ.

### Slide 24 · Tiền xử lý, huấn luyện, môi trường (22:15 – 23:15)

Ảnh được lật ngang ngẫu nhiên và dịch tối đa 4 điểm ảnh khi huấn luyện, rồi phóng lên 224 bằng nội suy bilinear và chuẩn hóa theo ImageNet. Phóng to không thêm thông tin, chỉ để khớp kích thước mà trọng số sẵn đã học.

*[Chỉ bảng thiết lập]* Cả hai mô hình tinh chỉnh toàn bộ tham số trong 10 epoch, batch 64, AdamW, lịch học cosine. Chạy trên MacBook M3 Pro bằng GPU của Apple.

Một điểm khác nhau cần nói rõ: RepViT khởi đầu từ trọng số tác giả huấn luyện có distillation, lớp phân loại mới hoàn toàn. MobileNetV3 dùng trọng số của torchvision, chỉ thay lớp cuối.

### Slide 25 · Độ đo chất lượng (23:15 – 24:15)

*[Chỉ ma trận, xét lớp Mèo]* Em giải thích bằng số thật. TP là mèo đoán đúng là mèo: 958 ảnh. FP là ảnh không phải mèo nhưng đoán là mèo: 59. FN là mèo bị đoán thành lớp khác: 42.

Precision bằng TP chia TP cộng FP, được 94,20%. Recall bằng TP chia TP cộng FN, được 95,80%. F1 là trung bình điều hòa của hai số này, được 94,99%.

Accuracy là tổng số ảnh đoán đúng chia tổng số ảnh: 2.888 trên 3.000, bằng 96,27%. Precision, recall và F1 chung lấy trung bình macro, tức ba lớp có trọng số như nhau.

### Slide 26 · Độ đo hiệu năng và quy trình (24:15 – 24:45)

Em đo thêm độ trễ một ảnh, lấy trung vị của 100 lượt, cùng với số tham số và thời gian huấn luyện. *[Chỉ sơ đồ]* Mô hình được chọn theo validation, sau đó mới đánh giá trên test. Độ trễ đo trên Mac nên không so được với số trên iPhone của bài báo.

### Slide 27 · Kết quả CIFAR-10 (24:45 – 25:45)

*[Chỉ bảng]* RepViT-M0.9 đạt accuracy 96,27%, F1 96,27%. MobileNetV3-L đạt 94,60% và 94,61%. RepViT cao hơn 1,67 điểm, tương đương 50 ảnh trên 3.000. Đổi lại RepViT nhiều tham số hơn một chút và huấn luyện lâu hơn: 18,6 phút so với 12.

*[Chỉ biểu đồ]* Ở cả ba lớp RepViT đều sai ít hơn. Em lưu ý đây là một lần chạy, một seed, và trọng số khởi đầu của hai mô hình khác nhau, em sẽ quay lại điểm này ở phần hạn chế.

### Slide 28 · Quá trình học (25:45 – 26:15)

Cả hai hội tụ nhanh nhờ trọng số huấn luyện sẵn. Epoch được chọn là 8 với RepViT và 7 với MobileNetV3. Cuối quá trình, train loss thấp hơn nhiều so với val loss, là dấu hiệu bắt đầu quá khớp, nên chọn theo validation là cần thiết.

### Slide 29 · Ma trận nhầm lẫn (26:15 – 27:00)

*[Chỉ ô mèo–chó ở cả hai ma trận]* Phần lớn lỗi nằm ở cặp mèo và chó. Với RepViT là 78 trong 112 lỗi, với MobileNetV3 là 112 trong 162 lỗi. Chim tách biệt rõ hơn. Điều này hợp lý: ở độ phân giải 32 nhân 32, hai loài bốn chân rất khó phân biệt.

### Slide 30 · Ví dụ đúng và sai (27:00 – 27:30)

Hàng trên là các ảnh RepViT đoán đúng, hàng dưới là các ảnh RepViT đoán sai. Em chọn tự động, ảnh đầu tiên của mỗi lớp trong tập test, không chọn tay. Có trường hợp mô hình sai nhưng vẫn rất tự tin, nên xác suất này không phải độ chắc chắn thật sự.

### Slide 31 · Độ trễ và gộp nhánh (27:30 – 28:15)

Đây là thực nghiệm bài báo không có: đo trên Mac, trước và sau khi gộp nhánh.

*[Chỉ biểu đồ]* Trước khi gộp, RepViT mất 14,30 mili giây, **chậm hơn** MobileNetV3 là 6,63. Sau khi gộp còn 5,74, giảm 59,9% và nhanh hơn MobileNetV3. Accuracy giữ nguyên 96,27%. Vậy khi triển khai RepViT bắt buộc phải gộp nhánh. Kết quả này chỉ đúng cho máy và thư viện em dùng.

### Slide 32 · Imagenette (28:15 – 29:30)

Để so sánh khi cả hai không dùng trọng số sẵn, em huấn luyện từ đầu trên Imagenette, tập con 10 lớp của ImageNet. Có ba đợt, mỗi đợt 100 epoch. Đợt sau khởi tạo từ trọng số đợt trước và khởi động lại learning rate, nên không phải một lần huấn luyện 300 epoch.

*[Chỉ bảng từng đợt]* Đợt 1, **MobileNetV3 chính xác hơn**: 92,05% so với 90,88%. Đợt 2 và đợt 3 coi như hòa, chỉ chênh một và hai ảnh trên 3.925. Đợt 3 là 94,27% và 94,22%.

Về độ trễ, RepViT sau khi gộp là 5,63 mili giây so với 6,66; chưa gộp là 13,22. Như vậy trên dữ liệu này em không thấy RepViT hơn về độ chính xác, chỉ hơn về độ trễ sau khi gộp. Nguyên nhân khoảng cách thu hẹp dần em chưa kiểm chứng.

### Slide 33 · Demo (29:30 – 29:45)

Demo gồm giao diện React và backend FastAPI. Mô hình đang chạy là trọng số ImageNet-1K của tác giả, **không phải** mô hình ba lớp em vừa đánh giá. Điểm của mỗi nhóm bằng tổng xác suất các lớp ImageNet tương ứng. Giao diện hiện tại đã được làm mới so với ảnh chụp trên slide. Em xin chạy thử.

### Demo trực tiếp (29:45 – 33:15)

*[Chuẩn bị trước buổi báo cáo: chạy backend trong `demo_project/backend` bằng `uv run uvicorn main:app`; chạy frontend trong `demo_project/frontend` bằng `VITE_API_URL=/api npm run dev`; mở http://localhost:5173; để sẵn 4 ảnh: chim, mèo, chó, và một vật khác như quả chuối. Chạy thử một lần.]*

*[Chuyển sang trình duyệt]* Đây là trang demo. Phía trên ghi tên mô hình đang chạy và thiết bị. Em chọn ảnh hoặc kéo thả vào khung này.

*[Tải ảnh chim]* Ảnh đầu tiên là chim. Kết quả hiện nhãn, xác suất, thời gian dự đoán và thanh điểm của từng nhóm.

*[Tải ảnh mèo]* Tiếp theo là mèo. Danh sách bên dưới cho thấy 20 lớp ImageNet có xác suất cao nhất, nên thấy được mô hình đang nghĩ đến giống mèo nào.

*[Tải ảnh chó]* Với ảnh chó, các lớp đứng đầu là các giống chó, cộng lại thành điểm của nhóm chó.

*[Tải ảnh quả chuối]* Cuối cùng là một ảnh ngoài các nhóm. Không nhóm nào đạt ngưỡng 50% nên hệ thống trả lời "không chắc chắn". Ngoài ba loài, giao diện có thêm vài nhóm thử nghiệm mà em chưa đánh giá định lượng.

Em xin quay lại slide.

> Nếu demo lỗi: "Do sự cố kỹ thuật, em xin minh họa bằng ảnh chụp trên slide", rồi chuyển tiếp. Không sửa lỗi trước lớp.

---

## Phần 5 · Nhận xét và kết luận

### Slide 34 · Ưu điểm và hạn chế của RepViT (33:15 – 34:00)

Theo em, RepViT có ba ưu điểm chính: là CNN thuần nên dễ triển khai; theo bài báo, đánh đổi độ chính xác và độ trễ tốt; và tái tham số hóa giúp học tốt hơn mà không tốn thêm khi suy luận.

Về hạn chế: độ trễ chỉ đo trên thiết bị Apple; ablation cộng dồn theo một thứ tự nên không tách được đóng góp riêng của từng thay đổi; huấn luyện tốn kém. Và trong thí nghiệm Imagenette của em, ưu thế về độ chính xác chưa xuất hiện. Đây là nhận xét của em, bài báo không tự liệt kê.

### Slide 35 · Hạn chế của đồ án (34:00 – 34:45)

Em cũng nêu hạn chế của chính mình. Quan trọng nhất: trên CIFAR-10, hai mô hình khởi đầu từ trọng số khác nhau và lớp phân loại khác nhau, nên mức hơn 1,67 điểm chưa chắc do kiến trúc. Ngoài ra dữ liệu nhỏ, mỗi thiết lập chỉ chạy một lần, độ trễ chỉ đo trên một máy, và demo chưa dùng mô hình ba lớp.

### Slide 36 · Kết luận (34:45 – 35:30)

*[Chỉ bảng]* Tóm lại: trên CIFAR-10 RepViT cao hơn; trên Imagenette, đợt 1 MobileNetV3 cao hơn, đợt 2 và 3 hòa; sau khi gộp nhánh RepViT nhanh hơn. Vì vậy em không kết luận mô hình nào chính xác hơn nói chung.

Hướng tiếp theo: chạy nhiều seed, so sánh công bằng hơn, và huấn luyện ImageNet-1K đầy đủ. Em đã thử nhưng mới được 3 epoch, top-1 10,78%, thì dừng vì hết thời gian.

### Slide 37 · Tài liệu tham khảo

*[Lướt qua]* Đây là các tài liệu em tham khảo.

### Slide 38 · Cảm ơn và hỏi đáp (35:30)

Ba ý cần nhớ: RepViT là CNN thuần mượn thiết kế của ViT; nhiều nhánh khi huấn luyện, một nhánh khi suy luận; và kết quả của đồ án phụ thuộc vào thiết lập thử nghiệm. Em cảm ơn thầy/cô và các bạn đã lắng nghe. Em xin nhận câu hỏi.

---

## Hỏi đáp: câu trả lời chuẩn bị sẵn

Slide 39 là mục lục. Trả lời câu chính trước, sau đó mới giải thích.

**Là CNN thì vì sao tên có chữ "ViT"? (slide 40)**
Dạ, "ViT" nói về góc nhìn thiết kế. RepViT mượn cách tách token mixer và channel mixer, FFN tỉ lệ nhỏ, stem và bộ phân loại đơn giản của ViT nhẹ. Nó không dùng self-attention.

**Gộp nhánh có làm đổi kết quả không? (slide 41)**
Dạ về toán học thì không, vì các phép được gộp đều tuyến tính khi suy luận; sai khác chỉ do làm tròn số. Em đo lại thì accuracy giữ nguyên 96,27%. Chỉ được gộp sau khi huấn luyện xong.

**Distillation là gì, đồ án có dùng không? (slide 42)**
Dạ là cho mô hình nhỏ học thêm từ dự đoán của một mô hình lớn, gọi là mô hình thầy. Bài báo dùng RegNetY-16GF làm thầy. Em không cài distillation, nhưng trọng số RepViT em dùng để tinh chỉnh đã được tác giả huấn luyện có distillation.

**So sánh hai mô hình có công bằng không? (slide 43)**
Dạ trên CIFAR-10 thì chưa hoàn toàn: dữ liệu và siêu tham số giống nhau nhưng trọng số khởi đầu và lớp phân loại khác nhau. Imagenette huấn luyện từ đầu loại bỏ khác biệt về trọng số có sẵn, nhưng siêu tham số chung chưa chắc hợp với cả hai.

**Vì sao độ trễ khác bài báo? (slide 44)**
Dạ khác thiết bị và trình thực thi: bài báo dùng Core ML trên iPhone 12, em dùng PyTorch trên GPU của Mac. Hai số không so trực tiếp được. Giải thích chi tiết hơn thì em chưa phân tích.

**Tích chập DW và SE tính thế nào? (slide 45)**
Dạ DW dùng mỗi kênh một bộ lọc nên số phép tính bằng k bình phương nhân C nhân H nhân W. SE gộp trung bình mỗi kênh thành một số, qua hai lớp nhỏ và sigmoid, rồi nhân trọng số vào từng kênh.

**Đưa ảnh không phải chó, mèo, chim thì sao? (slide 46)**
Dạ mô hình ba lớp luôn phải chọn một trong ba, ngưỡng 0,5 chỉ lọc được khi mô hình phân vân. Demo hiện tại dùng mô hình 1000 lớp nên ảnh lạ thường rơi vào nhóm khác.
*Lưu ý: slide 46 ghi chim gồm lớp 7–24. Demo hiện tại dùng 9–24, vì lớp 7 và 8 (gà) đã tách thành nhóm riêng.*

### Câu hỏi thêm có thể gặp

**Số tham số ở slide 17 là 5,1 triệu, sao slide 27 là 4,72 triệu?**
Dạ 5,1 triệu là mô hình 1000 lớp trong bài báo. Của em chỉ có 3 hoặc 10 lớp nên lớp phân loại nhỏ hơn, còn khoảng 4,72 triệu.

**Vì sao chọn MobileNetV3-L để so sánh?**
Dạ vì đó là baseline mà bài báo xuất phát để cải tiến, và số tham số khá gần.

**Vì sao trên Imagenette đợt 1 RepViT thấp hơn?**
Dạ em chưa kiểm chứng nguyên nhân. Một giả thuyết là RepViT cần huấn luyện lâu hơn, nhưng em chưa có thí nghiệm riêng để xác nhận.

**Vì sao Bảng 7 (78,74%) khác Hình 2 (77,4%)?**
Dạ 78,7% trùng với kết quả có distillation ở Bảng 1, còn Hình 2 không dùng distillation. Em suy ra Bảng 7 đo trong điều kiện có distillation.

**Kết quả ImageNet-1K em tự huấn luyện thế nào?**
Dạ RepViT-M0.9, batch 64, không distillation, không repeated augmentation. Sau 3 epoch trên 50.000 ảnh validation, top-1 10,78%, top-5 26,22%. Em dừng vì giới hạn thời gian nên không so với kết quả 300 epoch của bài báo.

**Nếu gặp câu chưa biết:**
"Dạ phần này em chưa tìm hiểu kỹ nên không dám khẳng định. Em xin ghi nhận và tìm hiểu thêm."
