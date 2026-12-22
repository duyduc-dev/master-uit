---
layout: home
hero:
  name: ExcelFormer
  text: Ba điểm cần hiểu
  tagline: GLU (P3) · Data Augmentation (P2) · Prediction Head — trực quan hoá theo paper arXiv:2301.02819v4 (KDD ’24)
  actions:
    - theme: brand
      text: GLU (P3)
      link: /glu
    - theme: alt
      text: Data Augmentation (P2)
      link: /augmentation
    - theme: alt
      text: Prediction Head
      link: /head
features:
  - title: §3.2 GLU
    details: Thay FFN bằng cổng tanh để tránh lời giải quá trơn. Kéo thanh trượt để xem cổng bật/tắt quanh một ngưỡng.
  - title: §4 Hid-Mix và Feat-Mix
    details: Hai cách trộn mẫu tránh xung đột nhãn của Mixup. Thử hoán đổi chiều embedding và cột đầu vào, xem nhãn mới thay đổi.
  - title: §3.3 Prediction Head
    details: Hai lớp tuyến tính (theo trục đặc trưng rồi trục embedding) với P-ReLU ở giữa. Xem từng bước tính bằng số.
---

## Ví dụ xuyên suốt

Ngân hàng duyệt vay: mỗi khách có **thu nhập, tuổi, số lần trễ hạn, mã khách hàng**; nhãn là **duyệt** hoặc **từ chối**. Cả ba trang đều dùng ví dụ này.

## Vị trí trong mô hình

```
bảng → tiền xử lý → embedding (GLU) → [ SPA → GLU ] × 3 → Prediction Head → p
                     ↑ P3                    ↑ P1, P3              ↑ Eq.5
 huấn luyện: Feat-Mix (trên đầu vào) · Hid-Mix (sau embedding)  ← P2
```

| Vấn đề của DNN trên dữ liệu bảng | Cách paper giải quyết | Trang này |
|---|---|---|
| P1 bất biến phép quay | SPA + IAI | (không thuộc trang này) |
| P2 thiếu dữ liệu huấn luyện | Hid-Mix, Feat-Mix | [Data Augmentation](/augmentation) |
| P3 lời giải quá trơn | GLU thay FFN | [GLU](/glu) |
| Gộp token thành dự đoán | Prediction Head | [Head](/head) |

::: tip Cách đọc
Mỗi trang có: ý chính, công thức kèm chú thích ký hiệu, một minh hoạ tương tác, và ghi chú khác biệt giữa paper và code công bố của tác giả. Số liệu trong minh hoạ là số ví dụ, không phải kết quả huấn luyện.
:::
