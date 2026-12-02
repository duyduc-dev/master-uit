# ExcelFormer: Bố cục tóm tắt theo phiếu đánh giá

**Căn cứ:** `PhieudanhgiaMonhoc.pdf` (tổng 100 điểm, chấm từng thành viên)
**Ngày lập:** 2026-11-30

- Cột **Lấy từ** là số mục trong `ExcelFormer_notes_vi.md`.
- Cột **Slide** là số trang trong `ExcelFormer_BaoCao.pptx`.
- Mục nhiều điểm thì viết kỹ.

## Bố cục

| Mục chấm | Điểm | Nội dung cần có | Lấy từ | Slide |
|---|---|---|---|---|
| **1. Lý do, cơ sở thực hiện** | **5** | Dữ liệu bảng phổ biến; khó chọn mô hình, tốn công tinh chỉnh | 0, 3 | 3–4 |
| **2.1 Phát biểu bài toán** | **15** | Đầu vào, đầu ra, 3 loại tác vụ, mục tiêu, phạm vi, 3 thách thức P1–P3 | 2, 4–6 | 5, 7 |
| **2.2 Hình minh họa** | **5** | Bảng mẫu → mô hình → nhãn; một hình cho mỗi P | 2, Hình 1 và 3 của bài báo | 6 |
| **3. Phương pháp giải quyết** | **30** | Dễ hiểu và làm nổi bật điểm khác biệt (gồm 3.1–3.6) | 7–10 | 8–15 |
| ↳ 3.1 Tổng quan | | Sơ đồ Hình 2: tiền xử lý → embedding → (SPA → GLU) × 3 → đầu dự đoán | 8 | 8 |
| ↳ 3.2 SPA và IAI (giải P1) | | Mặt nạ theo mutual information; khởi tạo giảm tương tác (γ = 10⁻⁴); ví dụ tính | 8 | 9–10 |
| ↳ 3.3 Hid-Mix, Feat-Mix (giải P2) | | Công thức và ví dụ trộn; nhãn theo độ quan trọng | 9 | 12–13 |
| ↳ 3.4 GLU (giải P3) | | So sánh với FFN; GLU ở lớp embedding | 8 | 11 |
| ↳ 3.5 Phần còn lại | | Quantile, CatBoost Encoder, đầu dự đoán, hàm mất mát, tham số mặc định | 8, 10, 11 | 15 |
| ↳ 3.6 Điểm khác biệt | | Bảng so sánh với GBDT, FT-Transformer, Mixup, CutMix, TabPFN | 7 | 14 |
| **4.1 Mô tả dataset** | **10** | Số tập, kích thước, loại bài toán, chia dữ liệu, tiền xử lý, ví dụ | 11, bảng bổ sung bên dưới | 16 |
| **4.2 Độ đo** | **10** | AUC, Accuracy, −RMSE, hạng trung bình: công thức và ví dụ tính | 11, 13 (phụ lục E) | 17 |
| **4.3 Kết quả các phương pháp** | **5** | Bảng 1, 2, 4, 5 của bài báo | 11, 13 | 18–20 |
| **4.4 Demo, thực nghiệm khác** | **5** | Demo; bỏ tập trùng rồi tính lại hạng; thêm cột nhiễu | Chưa có | 21 |
| **5. Nhận xét, kết luận** | **5** | Ý kiến của nhóm: điểm mạnh, hạn chế, chỗ code khác bài báo | 12, 14 | 22–23 |
| **6. Slide trình bày** | **5** | Đầy đủ, dễ hiểu, có đánh số trang | Không cần trong bản tóm tắt | Tất cả |
| **7. Hỏi đáp** | **5** | Câu hỏi dự kiến và trả lời | 14, 16 | 24 |

## Bổ sung cho mục 4.1

| Nhóm | Số tập | Kích thước | Loại bài toán |
|---|---|---|---|
| Bảng nhỏ | 96 | 97 đến 1.000 mẫu (trung vị 372), 2–108 cột | 49 phân loại nhị phân, 47 hồi quy |
| Bảng lớn | 21 | 10.081 đến 581.835 mẫu (Bảng 13) | 11 hồi quy, 6 nhị phân, 4 đa lớp |

- **Nguồn:** huggingface.co/datasets/jyansir/excelformer
- **Dữ liệu bảng nhỏ đã tiền xử lý sẵn:** cột số đã chuẩn hóa, cột chữ là mã số nguyên, nhãn hồi quy đã chuẩn hóa, không có giá trị thiếu.
- **Tập trùng** (cùng nhãn, cùng giá trị từng cột; chưa ghép từng dòng): Audit Data; Estonia Passenger List; `boston` và `Boston-house-price-data`; `forest_fires` và `Forest-Fire-Area`; `Diabetes-Data-Set` và `Pima-Indians-Diabetes`.
- **Gần trùng:** Pima bản Kaggle; `auto_price` và `autoPrice`.
- Số liệu bảng nhỏ lấy từ dữ liệu thật; phần bảng lớn lấy từ bài báo, chưa mở dữ liệu.

## Đính chính cần đưa vào mục 3.5 và 5

| Điểm | Bài báo | Code chính thức |
|---|---|---|
| CatBoost Encoder | Không nói chi tiết | Gọi `fit(...).transform(X)` không truyền nhãn: dòng huấn luyện dùng thống kê toàn tập train, gồm cả nhãn của chính nó (nguy cơ rò rỉ). Cách "chỉ nhìn các dòng phía trên" trong ghi chú **không đúng với code này** |
| Đầu dự đoán | Gộp f cột thành C, rồi d thành 1 | Gộp f thành 1, rồi d thành C; thêm LayerNorm |
| Hồi quy | Sigmoid | Không có sigmoid |
| IAI | Áp cho tham số SPA | Áp cho Wq, Wk, Wv và cả lớp GLU; `W_out` không thu nhỏ |
| Feat-Mix, Hid-Mix | Chọn đúng ⌊λ × n⌋ phần tử | Chọn ngẫu nhiên từng phần tử |
| Dừng sớm | 32 | Script mặc định 200; script tinh chỉnh 32 |

## Phân bổ slide

| Phần | Điểm | Slide hiện tại | Đề xuất |
|---|---|---|---|
| Dataset | 10 | 1 | **2** |
| Độ đo | 10 | 1 | **2** |
| Kết quả | 5 | 3 | Giữ hoặc rút còn 2 |

## Để ở phụ lục (ôn hỏi đáp)

Khái niệm nền (mục 1), lỗi bản dịch (mục 15) và các giải thích chi tiết (mục 16).

## Việc còn lại

- [ ] Slide 1: điền tên thành viên và ngày báo cáo
- [ ] Mục 4.1: thêm slide mô tả dataset
- [ ] Mục 4.2: viết công thức và ví dụ cho Accuracy, RMSE, AUC
- [ ] Mục 4.4: chạy demo và thực nghiệm khác, điền slide 21
- [ ] Mục 3.5: sửa phần CatBoost Encoder trong `ExcelFormer_notes_vi.md` và bản tiếng Anh
- [ ] Mục 5: viết nhận xét riêng của nhóm
- [ ] Mục 6: kiểm tra số trang
