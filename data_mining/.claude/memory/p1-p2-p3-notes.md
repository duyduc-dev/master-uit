---
name: p1-p2-p3-notes
description: Vietnamese study notes on P1, P2, P3 with examples, solutions, speaking lines and Q&A
metadata:
  type: project
---

Saved at the user's request on 2026-11-30. Example numbers are made up for illustration unless a paper table or figure is named.

## Tóm tắt

| | Vấn đề | Giải pháp |
|---|---|---|
| P1 | Thiếu tính biến đổi xoay: trộn cột, dễ bị cột ít thông tin làm nhiễu | SPA + khởi tạo giảm tương tác |
| P2 | Cần nhiều dữ liệu | Hid-Mix, Feat-Mix |
| P3 | Lời giải quá mượt | GLU |

## P1: Thiếu tính biến đổi xoay

Câu nói: xem [[p1-one-sentence]].

Quy tắc: Toán ≥ 5 thì đậu. Xoay: c1 = Toán + Văn, c2 = Văn − Toán.

| Học sinh | Toán | Văn | c1 | c2 | Kết quả |
|---|---|---|---|---|---|
| An | 3 | 5 | 8 | 2 | Rớt |
| Bình | 6 | 9 | 15 | 3 | Đậu |
| Chi | 4 | 9 | 13 | 5 | Rớt |
| Dũng | 7 | 6 | 13 | −1 | Đậu |

- Cây, một câu hỏi: bảng gốc 4/4, bảng xoay 3/4.
- DNN: tính (c1 − c2) / 2 lấy lại được Toán, nên 4/4 cả hai.

## P2: Cần nhiều dữ liệu

DNN có không gian giả thuyết lớn: nhiều quy tắc cùng khớp tập huấn luyện nhỏ.

| Học sinh | Toán | SBD | Kết quả |
|---|---|---|---|
| An | 3 | 100 | Rớt |
| Bình | 6 | 201 | Đậu |
| Chi | 4 | 102 | Rớt |
| Dũng | 7 | 203 | Đậu |

"Toán ≥ 5" và "SBD lẻ" đều đúng 4/4. Bạn mới (Toán 8, SBD 104, đậu): chỉ quy tắc đầu đúng.

Bằng chứng: Hình 1, ít dữ liệu thì GBDT thường tốt hơn.

Câu nói: "DNN có thể học ra rất nhiều quy tắc, nên cần nhiều dữ liệu mới chọn đúng; khi dữ liệu ít, nó thường thua các mô hình cây."

## P3: Lời giải quá mượt

Quy tắc: phù hợp khi tuổi từ 18 đến 60.

| Tuổi | Đáp án | Cây | DNN quá mượt (xác suất) |
|---|---|---|---|
| 17 | 0 | 0 | 0,55 (sai) |
| 19 | 1 | 1 | 0,64 |
| 59 | 1 | 1 | 0,62 |
| 61 | 0 | 0 | 0,53 (sai) |

GLU: z' = tanh(Linear1(z)) ⊙ Linear2(z). Bảng 4: riêng GLU cải thiện hạng từ 4,31 xuống 3,71.

Câu nói: "DNN có xu hướng dự đoán thay đổi từ từ, nên khó bắt được các ranh giới đột ngột và bất thường của dữ liệu bảng."

## Hỏi đáp

- **Xoay để làm gì?** Chỉ là thí nghiệm kiểm chứng mô hình có dựa vào từng cột không (Phụ lục B). Khi sử dụng thì không xoay.
- **Sao không bỏ cột vô ích từ đầu?** Cột rõ ràng vô ích thì nên bỏ, nhưng không phải lúc nào cũng biết; có cột chỉ hữu ích khi đi cùng cột khác.
- **Cột chữ thì sao?** Đổi thành số trước; ExcelFormer dùng CatBoost Encoder. Văn bản dài không được đề cập.

Related: [[introduction-notes]], [[paper-weak-points]].
