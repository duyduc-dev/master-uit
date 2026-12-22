---
name: introduction-notes
description: Vietnamese notes on the paper's Section 1 (Introduction), with a 40-second speaking script
metadata:
  type: project
---

Saved at the user's request on 2026-11-30.

## Giới thiệu (Mục 1)

- **Bối cảnh:** dữ liệu bảng có trong y tế, thị trường, tài chính. Khác ảnh và văn bản, mỗi bảng một kiểu; người dùng thông thường thêm bớt cột tùy ý nên có thể thiếu thông tin hoặc nhiễu.
- **Khó khăn:** tìm siêu tham số tốn kém; không có cách chung để chọn mô hình.
- **Mục tiêu:** một DNN "chắc ăn" cho nhiều loại bảng.

| Nhược điểm | Giải pháp |
|---|---|
| P1: thiếu tính biến đổi xoay | SPA + khởi tạo giảm tương tác |
| P2: cần nhiều dữ liệu (trở ngại chính) | Feat-Mix, Hid-Mix |
| P3: lời giải quá mượt | GLU |

- **Đóng góp tác giả tuyên bố:** vượt GBDT và DNN trên bảng nhỏ và lớn; ổn định theo số cột, kích thước, loại tác vụ; tham số cố định vẫn tốt.

## Cẩn thận

- Phần giới thiệu viết ngược chiều SPA so với công thức 2; theo công thức 2.
- Trên 21 bảng lớn, XGBoost đã tinh chỉnh (4,29) hơn bản mặc định tốt nhất (4,76).

## Bài nói khoảng 40 giây

> "Dữ liệu bảng rất phổ biến, nhưng mỗi bảng một kiểu, thường có cột thiếu hoặc nhiễu. Người dùng vì vậy khó chọn mô hình và tốn nhiều công tinh chỉnh. Nhóm tác giả muốn có một mạng nơ-ron 'chắc ăn', bằng cách giải quyết ba nhược điểm: không tận dụng ý nghĩa riêng của từng cột, cần nhiều dữ liệu, và dự đoán quá mượt."

Related: [[p1-one-sentence]], [[paper-weak-points]].
