# ExcelFormer: Bố cục slide

**Căn cứ:** `ExcelFormer_tomtat_theo_phieu.md` và bộ `ExcelFormer_BaoCao.pptx` hiện có (24 slide)
**Ngày lập:** 2026-11-30
**Đề xuất:** 26 slide chính, 40 phút, thêm slide phụ lục cho phần hỏi đáp

- Số phần (0–7) theo mục của phiếu đánh giá; **Slide** là số trang theo bố cục mới.
- Số trong ví dụ là **giả định**, trừ khi ghi rõ lấy từ bảng hoặc hình của bài báo.
- Mọi slide đều có **số trang** (mục 6).

## Bố cục

| Phần và phần con | Điểm | Nội dung | Slide | Phút |
|---|---|---|---|---|
| **0. Mở đầu** | | | **1–2** | **1** |
| ↳ 0.1 Trang bìa | | Tên đề tài, bài báo, thành viên, ngày | 1 | 0,5 |
| ↳ 0.2 Nội dung trình bày | | Các phần và thời lượng | 2 | 0,5 |
| **1. Lý do, cơ sở thực hiện** | **5** | | **3–4** | **3** |
| ↳ 1.1 Tầm quan trọng của dữ liệu bảng | | Ứng dụng, đặc điểm | 3 | 1,5 |
| ↳ 1.2 Động lực | | GBDT hay DNN, khó khăn của người dùng | 4 | 1,5 |
| **2.1 Phát biểu bài toán** | **15** | | **5, 7** | **3** |
| ↳ 2.1.1 Bài toán | | Đầu vào, đầu ra, mục tiêu, phạm vi | 5 | 1,5 |
| ↳ 2.1.2 Ba thách thức | | P1, P2, P3 | 7 | 1,5 |
| **2.2 Hình minh họa** | **5** | | **6** | **1** |
| ↳ 2.2.1 Minh họa bài toán | | Bảng mẫu → mô hình → nhãn | 6 | 1 |
| **3. Phương pháp giải quyết** | **30** | | **8–15** | **14** |
| ↳ 3.1 Tổng quan | | Sơ đồ ExcelFormer | 8 | 1,5 |
| ↳ 3.2 SPA và IAI (P1) | | Mặt nạ, khởi tạo giảm tương tác | 9–10 | 4 |
| ↳ 3.3 Hid-Mix, Feat-Mix (P2) | | Công thức, ví dụ trộn | 11–12 | 3,5 |
| ↳ 3.4 GLU (P3) | | So sánh với FFN | 13 | 2 |
| ↳ 3.5 Phần còn lại | | Tiền xử lý, đầu dự đoán, huấn luyện | 14 | 1,5 |
| ↳ 3.6 Điểm khác biệt | | So sánh với phương pháp khác | 15 | 1,5 |
| **4. Thực nghiệm** | **30** | | **16–23** | **12** |
| ↳ 4.1 Mô tả dataset | 10 | Tổng quan; tiền xử lý và chất lượng | 16–17 | 3 |
| ↳ 4.2 Độ đo | 10 | Accuracy, AUC; −RMSE, hạng trung bình | 18–19 | 3 |
| ↳ 4.3 Kết quả | 5 | Bảng nhỏ, bảng lớn, ablation | 20–22 | 3,5 |
| ↳ 4.4 Demo, thực nghiệm khác | 5 | Demo, bỏ tập trùng, thêm nhiễu | 23 | 2,5 |
| **5. Nhận xét, kết luận** | **5** | | **24–25** | **3** |
| ↳ 5.1 Nhận xét của nhóm | | Điểm mạnh, hạn chế | 24 | 2 |
| ↳ 5.2 Kết luận | | P1–P3 và giải pháp | 25 | 1 |
| **6. Slide trình bày** | **5** | Đầy đủ, dễ hiểu, đánh số trang | Tất cả | |
| **7. Hỏi đáp** | **5** | | **26** | **3** |
| ↳ 7.1 Hỏi đáp | | Cảm ơn, mã nguồn, bài báo | 26 | 3 |
| **Phụ lục** (không tính giờ) | | | **P1–P6** | |
| ↳ P1–P2 Phép xoay | | Ví dụ, kết quả Hình 5a | P1–P2 | |
| ↳ P3 Mã nguồn | | Code khác bài báo | P3 | |
| ↳ P4–P5 Kết quả thêm | | Theo nhóm tập, thời gian | P4–P5 | |
| ↳ P6 CatBoost Encoder | | Ví dụ tính | P6 | |
| **Tổng** | **100** | | **26** | **40** |

---

## Nội dung từng slide

### Mở đầu

#### Slide 1: Trang bìa
- Môn Khai thác dữ liệu, tên đề tài, thông tin bài báo.
- **Cần điền:** tên thành viên, ngày báo cáo.

#### Slide 2: Nội dung trình bày
- 5 phần kèm số slide và thời lượng theo bảng tổng quan.

### Lý do và bài toán

#### Slide 3: Vì sao dữ liệu dạng bảng quan trọng?
- Ứng dụng: y tế, thị trường, tài chính.
- Mỗi bảng một kiểu; cột do người dùng định nghĩa, có thể thiếu hoặc nhiễu.
- **Hình:** ba biểu tượng ứng dụng.

#### Slide 4: Động lực: GBDT hay DNN?
- GBDT (XGBoost, CatBoost): mạnh trên dữ liệu nhỏ.
- DNN: cạnh tranh khi dữ liệu lớn, thường kém khi ít dữ liệu.
- Người dùng khó chọn mô hình và tốn công tìm siêu tham số.

#### Slide 5: Phát biểu bài toán
- **Đầu vào:** một hàng gồm f cột (số hoặc phân loại).
- **Đầu ra:** lớp (nhị phân, đa lớp) hoặc số thực (hồi quy).
- **Mục tiêu:** mô hình "chắc ăn", tốt trên nhiều loại bảng, không cần tinh chỉnh nặng.
- **Phạm vi:** không xét văn bản dài.

#### Slide 6: Minh họa bài toán
- **Hình:** bảng mẫu (Tuổi, Huyết áp, Mã hồ sơ, Giới tính) → mô hình F → Phù hợp / Không.
- Tô xám cột ít thông tin.

#### Slide 7: Ba nhược điểm của DNN

| | Vấn đề | Bằng chứng | Giải pháp |
|---|---|---|---|
| P1 | Không tận dụng ý nghĩa riêng của từng cột | Hình 5 (phụ lục) | SPA và IAI |
| P2 | Cần nhiều dữ liệu | Hình 1 | Hid-Mix, Feat-Mix |
| P3 | Lời giải quá mượt | Hình 3 | GLU |

- Ghi đúng: số mẫu cần, **trong trường hợp xấu nhất**, tăng **ít nhất** tuyến tính theo số cột vô ích.

### Phương pháp

#### Slide 8: Tổng quan ExcelFormer
- **Hình:** Hình 2 của bài báo.
- Tiền xử lý → embedding → (SPA → GLU) × 3 → đầu dự đoán.
- Đánh dấu phần nào giải P1, P2, P3.

#### Slide 9: SPA
- Công thức: `z' = softmax(((zWq)(zWk)ᵀ ⊕ M) / √d)(zWv)`
- Cột quan trọng hơn truyền cho cột kém hơn; chiều ngược bị chặn.
- Độ quan trọng đo bằng mutual information.
- **Hình:** mặt nạ 4 × 4.
- Lưu ý: phần giới thiệu của bài viết ngược chiều; theo Công thức 2.

#### Slide 10: IAI
- `Var(w) = γ · Var_prev(w)`, γ = 10⁻⁴.
- Lúc đầu các cột gần như xử lý riêng; tương tác tăng khi dữ liệu cần.
- Bảng 4: gốc 4,31; + IAI 3,87; + SPA 3,73; cả hai 2,45.

#### Slide 11: Hid-Mix
- Tráo một số **chiều embedding** giữa hai mẫu; nhãn trộn theo λ.
- **Ví dụ** (λ = 0,75, nhãn 0 và 1): [0,2; 0,8; 0,5; 0,1] và [0,9; 0,3; 0,7; 0,6] → [0,2; 0,8; 0,5; 0,6], nhãn **0,25**.

#### Slide 12: Feat-Mix
- Tráo **cột**; nhãn trộn theo tổng độ quan trọng Λ.
- **Ví dụ:** lấy Toán (0,6) và SBD (0,05) từ mẫu nhãn 0, còn lại từ mẫu nhãn 1: Λ = 0,65, nhãn **0,35**.
- So với CutMix: nhãn 0,5 vì chỉ đếm số cột. So với Mixup: không lấy trung bình giá trị.

#### Slide 13: GLU
- FFN: `Linear1(ReLU(Linear2(z)))`; GLU: `tanh(Linear1(z)) ⊙ Linear2(z)`.
- Chi phí tương đương; dùng cả ở lớp embedding.
- Bảng 4: gốc 4,31; + GLU 3,71.
- Bằng chứng là thực nghiệm, không phải chứng minh lý thuyết.

#### Slide 14: Tiền xử lý, đầu dự đoán, huấn luyện
- Cột số: quantile transformation. Cột phân loại: CatBoost Encoder.
- Đầu dự đoán: gộp thông tin giữa các cột, nén chiều vector.
- Hàm mất mát: cross-entropy (phân loại), MSE (hồi quy).
- Mặc định: L = 3, d = 256, 32 đầu, dropout 0,3, AdamW 10⁻⁴.

#### Slide 15: Điểm khác biệt

| Phương pháp | Cách làm | ExcelFormer khác ở |
|---|---|---|
| XGBoost, CatBoost | Cây tăng cường | Là mạng nơ-ron; dùng được tham số mặc định |
| FT-Transformer | Attention đầy đủ, FFN | SPA, IAI, GLU |
| Mixup | Trung bình hai mẫu | Tráo cột hoặc chiều |
| CutMix | Tráo cột, nhãn theo số cột | Nhãn theo độ quan trọng |
| TabPFN | Huấn luyện trước, chỉ phân loại | Xử lý cả hồi quy và bảng lớn |

### Thực nghiệm

#### Slide 16: Dataset: tổng quan

| Nhóm | Số tập | Số mẫu | Loại bài toán |
|---|---|---|---|
| Nhỏ | 96 | 97–1.000 | 49 nhị phân, 47 hồi quy |
| Lớn | 21 | 10.081–581.835 | 11 hồi quy, 6 nhị phân, 4 đa lớp |

- Số cột bảng nhỏ: 2–108.
- Chia 80% train, 20% test; 20% của train làm validation.

#### Slide 17: Dataset: tiền xử lý và chất lượng
- **Ví dụ:** Analytics Vidhya Loan Prediction (392 / 99 / 123; 5 cột số, 6 cột chữ).
- Bản công bố đã chuẩn hóa cột số, mã hóa cột chữ thành số nguyên, không thiếu giá trị.
- **Phát hiện của nhóm:** 5 nhóm tập trùng (cùng nhãn và giá trị từng cột), thêm 2 cặp gần trùng.

#### Slide 18: Accuracy và AUC
- **Accuracy** = số đoán đúng / tổng số. Ví dụ 8/10 = **0,80**.
- **AUC** = xác suất mẫu dương được chấm cao hơn mẫu âm.
- Ví dụ: dương {0,9; 0,4}, âm {0,6; 0,2}: đúng 3 trong 4 cặp → **0,75**.

#### Slide 19: −RMSE và hạng trung bình
- `RMSE = √(trung bình của (đoán − thật)²)`. Sai số 1 và −2 → √2,5 = 1,58 → nRMSE = **−1,58**.
- Cả ba độ đo: càng cao càng tốt.
- Hạng trung bình: **càng thấp càng tốt**. Mô hình hạng 1 và 2 trên hai tập → **1,5**.
- Mỗi tập chạy 5 lần.

#### Slide 20: Kết quả trên 96 bảng nhỏ (Bảng 1)

| Cấu hình | ExcelFormer | XGBoost đã tinh chỉnh |
|---|---|---|
| Không tăng cường | 4,11 | 4,20 |
| Feat-Mix mặc định | 3,91 | 4,21 |
| Hid-Mix mặc định | 3,62 | 4,29 |
| Mix Tuned | 3,20 | 4,34 |
| Fully Tuned | 3,41 | 4,28 |

#### Slide 21: Kết quả trên 21 bảng lớn (Bảng 2)

| Mô hình | Mặc định | Tinh chỉnh |
|---|---|---|
| XGBoost | 8,52 | 4,29 |
| CatBoost | 7,52 | 6,24 |
| FT-Transformer | 6,71 | 5,19 |
| ExcelFormer | Feat-Mix 6,62; Hid-Mix 4,76 | Mix 2,38; Fully 2,05 |

- Nói rõ: bản mặc định tốt nhất (4,76) **thua** XGBoost đã tinh chỉnh (4,29).

#### Slide 22: Phân tích loại bỏ thành phần (Bảng 4, 5)
- Kiến trúc: 4,31 → SPA + IAI 2,45 → thêm GLU **2,31**.
- Tăng cường trên ExcelFormer: không 3,68; Mixup 3,46; CutMix 2,88; Feat-Mix 2,38; Hid-Mix 2,36.

#### Slide 23: Demo và thực nghiệm mở rộng
- **Demo:** chạy mã chính thức trên một bảng nhỏ; so với XGBoost.
- **Thí nghiệm A:** bỏ tập trùng (96 → 91), tính lại hạng từ Bảng 14.
- **Thí nghiệm B:** thêm cột nhiễu 0×, 1×, 3×.
- **Kết quả:** *[điền sau khi chạy]*

### Kết luận và hỏi đáp

#### Slide 24: Nhận xét của nhóm

| Điểm mạnh | Hạn chế |
|---|---|
| Đứng đầu trên bảng nhỏ | Bảng lớn: mặc định thua XGBoost đã tinh chỉnh |
| Mix Tuned đứng đầu mọi nhóm | Vẫn phải chọn Hid-Mix hay Feat-Mix |
| Chi phí tương đương Transformer cho bảng | Có tập dữ liệu trùng |
| | Code khác bài báo ở đầu dự đoán, IAI, cách trộn; nguy cơ rò rỉ nhãn khi mã hóa |

#### Slide 25: Kết luận
- P1 → SPA và IAI; P2 → Hid-Mix, Feat-Mix; P3 → GLU.
- Theo bài báo, ExcelFormer là lựa chọn mạnh cho nhiều loại bảng; mức "không cần tinh chỉnh" rõ nhất ở bảng nhỏ.

#### Slide 26: Hỏi đáp
- Lời cảm ơn, đường dẫn mã nguồn và bài báo.

---

## Slide phụ lục (không tính thời gian)

| # | Nội dung | Dùng khi được hỏi |
|---|---|---|
| P1 | Ví dụ xoay bảng Toán, Văn | "Xoay để làm gì?" |
| P2 | Kết quả thử xoay (Hình 5a, ước lượng) | "SPA có thật sự giúp không?" |
| P3 | Bảng so sánh code và bài báo | "Nhóm có kiểm tra mã nguồn không?" |
| P4 | Kết quả theo nhóm tập (Bảng 3) | "Có loại dữ liệu nào mô hình yếu?" |
| P5 | Thời gian phát triển (Bảng 7) | "Chi phí chạy thế nào?" |
| P6 | CatBoost Encoder: ví dụ tính | "Cột chữ xử lý ra sao?" |

## Việc cần làm trên file pptx

- [ ] Đổi thứ tự: đưa slide GLU (cũ 11) ra sau Hid-Mix và Feat-Mix
- [ ] Đổi thứ tự: slide huấn luyện (cũ 15) lên trước slide điểm khác biệt (cũ 14)
- [ ] Tạo slide 17 và 19
- [ ] Điền slide 1 và slide 23
- [ ] Sửa nhận xét ở slide 24 cho khớp bảng trên
- [ ] Thêm slide phụ lục P1–P6
- [ ] Kiểm tra số trang
