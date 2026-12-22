# Lời giải CS2203 – Xử lý ảnh và Thị giác máy tính

- Phần A: Đề 01 (tháng 5/2026), đủ 8 câu.
- Phần B: các câu chụp trên màn hình (đề tháng 11/2026).
- Phần C: ví dụ LeNet và phần ôn tập trên bảng.

## Phần A – Đề 01

### Câu 1 (1,5 đ) – Ảnh số

**Ảnh số** là biểu diễn của ảnh dưới dạng ma trận các điểm ảnh (pixel). Mỗi pixel có tọa độ và giá trị là số nguyên. Ảnh số có được nhờ hai bước:

- **Lấy mẫu (sampling):** rời rạc hóa không gian, quyết định số pixel.
- **Lượng tử hóa (quantization):** rời rạc hóa giá trị, quyết định số mức xám hoặc màu.

Ví dụ độ sâu bit: 1 bit là ảnh nhị phân (0, 1); 8 bit là ảnh xám (0–255); 24 bit là ảnh màu RGB (3 kênh).

**Vai trò:** ảnh số là **dữ liệu đầu vào** để máy tính tính toán.

- Trong xử lý ảnh: ảnh vào, ảnh ra (khử nhiễu, tăng sáng, làm rõ, đổi kích thước).
- Trong thị giác máy tính: ảnh vào, thông tin về nội dung ra (phân loại, phát hiện đối tượng, phân đoạn).

**Ảnh 4×3** (kích thước ghi theo W × H: rộng 4, cao 3, tức 4 cột và 3 hàng):

| | cột 0 | cột 1 | cột 2 | cột 3 |
|---|---|---|---|---|
| **hàng 0** | 0 | 1 | 2 | 3 |
| **hàng 1** | 4 | 5 | 6 | 7 |
| **hàng 2** | 8 | 9 | 10 | 11 |

### Câu 2 (1,0 đ) – Một bài toán trong các đồ án

**Bài toán:** phân loại ảnh chó, mèo, chim (dùng RepViT).

- **Input:** một ảnh màu có một con vật.
- **Output:** nhãn (chim, mèo, chó) kèm phần trăm của từng nhãn, tổng 100%.

**Lý do thú vị:** dùng được ngay trên điện thoại, cần mô hình vừa chính xác vừa nhanh.

### Câu 3 (1,0 đ) – Tích chập

Đặt bộ lọc 3×3 lên vùng 3×3 quanh điểm cần tính, nhân từng cặp rồi cộng (không lật kernel, theo cách tính trong slide). Hàng giữa của K toàn số 0 nên:

`kết quả = (hàng dưới · [1, 3, 1]) − (hàng trên · [1, 3, 1])`

| Ô | Phép tính | Giá trị |
|---|---|---|
| A (1,1) | (40·1 + 50·3 + 60·1) − (10·1 + 20·3 + 30·1) = 250 − 100 | **150** |
| B (1,2) | (50 + 180 + 70) − (20 + 90 + 40) = 300 − 150 | **150** |
| C (2,1) | (70 + 180 + 50) − (60 + 210 + 80) = 300 − 350 | **−50 → 0** |
| D (2,2) | (60 + 150 + 40) − (70 + 240 + 90) = 250 − 400 | **−150 → 0** |

Ảnh kết quả là **ảnh mức xám** (0–255) nên giá trị âm được cắt về 0. Khi làm bài nên ghi cả hai: "C = −50, cắt về 0".

### Câu 4 (2,0 đ) – Confusion matrix

Đề ghi "3 lớp Chair, Table, Sofa" nhưng bảng là **4 lớp** Bầu, Cua, Cá, Cọp. Làm theo bảng.

**a) Confusion matrix** (hàng: nhãn thật, cột: dự đoán)

| | Bầu | Cua | Cá | Cọp | Tổng |
|---|---|---|---|---|---|
| **Bầu** | **31** | 8 | 2 | 0 | 41 |
| **Cua** | 0 | **20** | 6 | 9 | 35 |
| **Cá** | 2 | 0 | **26** | 5 | 33 |
| **Cọp** | 7 | 3 | 0 | **50** | 60 |
| **Tổng** | 40 | 31 | 34 | 64 | 169 |

Accuracy = tổng đường chéo / tổng số ảnh = (31 + 20 + 26 + 50) / 169 = **127/169 ≈ 75,15%**

**b)** Precision = TP / tổng cột. Recall = TP / tổng hàng.

| | Bầu | Cua | Cá | Cọp |
|---|---|---|---|---|
| **Precision** | 31/40 = 0,775 | 20/31 ≈ 0,645 | 26/34 ≈ 0,765 | 50/64 ≈ 0,781 |
| **Recall** | 31/41 ≈ 0,756 | 20/35 ≈ 0,571 | 26/33 ≈ 0,788 | 50/60 ≈ 0,833 |

### Câu 5 (2,0 đ) – Mạng học sâu

**Kích thước qua từng lớp**

| Lớp | Đầu ra | Số tham số |
|---|---|---|
| Input | 128×128×3 | 0 |
| conv1 (32, 5×5, same) | 128×128×32 | (5·5·3 + 1)·32 = 2.432 |
| pool1 | 64×64×32 | 0 |
| conv2 (16, 5×5, same) | 64×64×16 | (5·5·32 + 1)·16 = 12.816 |
| pool2 | 32×32×16 | 0 |
| flatten | 16.384 | 0 |
| fc1 | 128 | (16.384 + 1)·128 = 2.097.280 |
| dropout1 | 128 | 0 |
| fc2 | 64 | (128 + 1)·64 = 8.256 |
| output | 5 | (64 + 1)·5 = 325 |
| **Tổng** | | **2.121.109** |

**a) Số tham số fc2:** lớp kết nối đầy đủ có (số đầu vào × số nơron) trọng số và mỗi nơron một bias.

fc2 = 128 × 64 + 64 = **8.256**

Dropout không làm đổi số đầu vào và không có tham số.

**b) Số phép nhân của conv2**

Kích thước đầu ra × kích thước bộ lọc × số kênh đầu vào = (64 × 64 × 16) × (5 × 5 × 32) = **52.428.800** (không tính bias).

**c) Lớp output cho 2 lớp Dog, Cat**

`Dense(2, activation='softmax', name='output')` → (64 + 1)·2 = 130 tham số.

Cách khác: `Dense(1, activation='sigmoid')` → 65 tham số, dùng binary cross-entropy.

### Câu 6 (1,5 đ) – TP, FP, Precision, Recall

**Quy tắc:** xếp các dự đoán theo confidence giảm dần. Mỗi dự đoán lấy GT có IoU cao nhất. Là **TP** nếu IoU ≥ 0,5 và GT đó chưa được ghép, ngược lại là **FP**.

Tổng số GT = 5 (G1 đến G5).

| Pi | Ảnh | Confidence | IoU cao nhất với GT | TP/FP | Precision | Recall |
|---|---|---|---|---|---|---|
| P1 | A | 0,95 | 0,83 (G1) | TP | 1/1 = 1,00 | 1/5 = 0,20 |
| P6 | C | 0,90 | 0,75 (G5) | TP | 2/2 = 1,00 | 2/5 = 0,40 |
| P2 | A | 0,88 | 0,65 (G2) | TP | 3/3 = 1,00 | 3/5 = 0,60 |
| P3 | A | 0,85 | 0,55 (G2) | FP (G2 đã ghép) | 3/4 = 0,75 | 3/5 = 0,60 |
| P4 | B | 0,80 | 0,45 (G4) | FP (IoU < 0,5) | 3/5 = 0,60 | 3/5 = 0,60 |
| P5 | C | 0,70 | 0,65 (G5) | FP (G5 đã ghép) | 3/6 = 0,50 | 3/5 = 0,60 |

Kết quả cuối: TP = 3, FP = 3, FN = 2 (G3, G4). **Precision = 0,5; Recall = 0,6.**

Nếu hỏi thêm AP: diện tích dưới đường P–R = 0,6; nội suy 11 điểm = 7/11 ≈ 0,636.

### Câu 7 (0,5 đ) – Mô tả bounding box

| Chuẩn | Giá trị | Đơn vị | Ví dụ (ảnh 640×480) |
|---|---|---|---|
| Pascal VOC | xmin, ymin, xmax, ymax | pixel | 98, 345, 420, 462 |
| COCO | xmin, ymin, width, height | pixel | 98, 345, 322, 117 |
| YOLO | x_center, y_center, width, height | chia cho kích thước ảnh (0–1) | 0,4047; 0,8406; 0,5031; 0,2438 |

### Câu 8 (0,5 đ) – PSNR

- **Đo gì:** chất lượng ảnh đã xử lý (khử nhiễu, nén, khôi phục) so với ảnh gốc, là tỉ số giữa tín hiệu cực đại và nhiễu.
- **Công thức:** MSE = (1/n) Σ (Yi − Ŷi)²; PSNR = 10·log10(MAX² / MSE), đơn vị dB, MAX = 255 với ảnh 8 bit.
- **Càng cao càng tốt.**
- **Miền giá trị (ảnh 8 bit):** từ 0 đến +∞. PSNR = +∞ khi hai ảnh giống hệt (MSE = 0).
- **Nhỏ nhất = 0 dB** khi MSE = 255², tức mọi pixel lệch 255 (ví dụ ảnh toàn đen so với ảnh toàn trắng).

## Phần B – Câu trên màn hình (đề tháng 11/2026)

### a) Truy vấn ảnh: Precision@k, Recall@k, FN@k

Đúng ở vị trí 1, 2, 6. Ngoài top 10 còn 2 ảnh liên quan, nên tổng số ảnh liên quan = 3 + 2 = **5**.

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Đúng? | ✓ | ✓ | | | | ✓ | | | | |
| Precision@k | 1/1 | 2/2 | 2/3 | 2/4 | 2/5 | 3/6 | 3/7 | 3/8 | 3/9 | 3/10 |
| Recall@k | 1/5 | 2/5 | 2/5 | 2/5 | 2/5 | 3/5 | 3/5 | 3/5 | 3/5 | 3/5 |
| FN@k | 4 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |

**AP@k** = trung bình Precision tại các **vị trí đúng** trong top k (cách thầy chốt, chữ đỏ trên màn hình):

- AP@5 = (1/1 + 2/2) / 2 = **1**
- AP@6 = (1/1 + 2/2 + 3/6) / 3 ≈ **0,833** (mẫu số trên màn hình chưa ghi, suy theo cách tính AP@5)

Lưu ý: một số tài liệu chia cho tổng số ảnh liên quan, khi đó kết quả khác. Trong bài nên ghi rõ công thức.

### c) Vì sao mAP@50 lớn hơn mAP@95?

mAP@50 coi dự đoán là đúng khi IoU ≥ 0,5; mAP@95 đòi IoU ≥ 0,95, tức khung gần như trùng khít.

Ngưỡng cao hơn thì nhiều dự đoán từ TP thành FP, nên Precision và Recall giảm, AP giảm theo. Vì tập TP ở ngưỡng 0,95 luôn nằm trong tập TP ở ngưỡng 0,5 nên **mAP@50 ≥ mAP@95** (bằng nhau khi mọi TP đều có IoU ≥ 0,95).

### d) Cosine và Euclid

x = (0,1; 0,5; 0,2; 0,4), y = (0,3; 1,5; 0,6; 1,2). Nhận xét: **y = 3x**.

- x·y = 0,03 + 0,75 + 0,12 + 0,48 = 1,38
- ‖x‖ = √0,46 ≈ 0,6782; ‖y‖ = √4,14 ≈ 2,0347
- **Sim(x, y)** = 1,38 / (0,6782 × 2,0347) = **1** (hai vector cùng hướng)
- y − x = (0,2; 1,0; 0,4; 0,8)
- **Dist(x, y)** = √(0,04 + 1 + 0,16 + 0,64) = √1,84 ≈ **1,356**

Cosine chỉ xét hướng, Euclid xét cả độ lớn. Nếu chuẩn hóa hai vector về độ dài 1 thì khoảng cách Euclid bằng 0.

### e) Mạng học sâu

**Mạng học sâu (deep neural network)** là mạng nơron có nhiều lớp ẩn nối tiếp, tự học đặc trưng từ dữ liệu: lớp đầu học cạnh, màu; lớp sau học bộ phận và đối tượng.

```
Ảnh ──► [Conv + ReLU] ──► [Pooling] ──► [Conv + ReLU] ──► [Pooling] ──► [Flatten] ──► [Dense] ──► [Softmax] ──► Nhãn
        └──────────────── trích đặc trưng ─────────────────┘            └──────── phân loại ────────┘
```

**Hai mô hình:** VGG16, ResNet. Khác: LeNet-5, MobileNetV3, RepViT, YOLO.

## Phần C – Ôn thêm từ ảnh trên bảng

### Ví dụ LeNet-5 (input 28×28×1)

| Lớp | Đầu ra | Số tham số | Số phép nhân |
|---|---|---|---|
| Conv 6 (5×5, same) | 28×28×6 | (5·5·1 + 1)·6 = 156 | 28·28·6 × 5·5·1 = 117.600 |
| Pool 2×2 | 14×14×6 | 0 | |
| Conv 16 (5×5, không padding) | 10×10×16 | (5·5·6 + 1)·16 = 2.416 | 10·10·16 × 5·5·6 = 240.000 |
| Pool 2×2 | 5×5×16 | 0 | |
| Flatten | 400 | 0 | |
| Dense 120 | 120 | 400·120 + 120 = 48.120 | 48.000 |
| Dense 84 | 84 | 120·84 + 84 = 10.164 | 10.080 |
| Dense 10 | 10 | 84·10 + 10 = 850 | 840 |
| **Tổng** | | **61.706** | |

### Công thức nhanh

- Kích thước sau tích chập: O = (I − F + P_trái + P_phải) / S + 1
- Tham số Conv: (F·F·C + 1)·K. Tham số Dense: (N_vào + 1)·N_ra.
- Precision = TP/(TP + FP); Recall = TP/(TP + FN); F1 = 2PR/(P + R)

### Xử lý ảnh và Thị giác máy tính

- **Xử lý ảnh:** ảnh → ảnh cùng nội dung (nhiễu → ít nhiễu, tối → sáng, mờ → rõ, đổi kích thước).
- **Thị giác máy tính** (thuộc AI): ảnh → nội dung.

| Bài toán | Đầu ra ở mức | Độ đo |
|---|---|---|
| Classification / Recognition | toàn bộ ảnh | Accuracy, Precision, Recall, F1, confusion matrix |
| Object Detection | bounding box | mAP |
| Segmentation | pixel | mAP, mIoU |
