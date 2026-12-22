---
name: method-3-2-notes
description: Vietnamese notes on Section 3.2 (GLU layer solving P3), including what the FFN does and why it is replaced
metadata:
  type: project
---

Saved at the user's request on 2026-11-30. Example numbers are made up for illustration unless a paper table is named.

## 3.2: Giải quyết P3 bằng lớp GLU

Dữ liệu bảng có ranh giới bất thường; FFN trong Transformer khớp phi tuyến kém hơn nên được thay bằng GLU.

| | Công thức |
|---|---|
| FFN thường | z' = Linear1(ReLU(Linear2(z))) |
| GLU | z' = tanh(Linear1(z)) ⊙ Linear2(z) |

- Đều 2 lớp kết nối đầy đủ nên chi phí tương đương.
- GLU chuẩn dùng sigmoid; bài này dùng tanh vì dễ tối ưu hơn.
- Lớp embedding cũng dùng GLU: zᵢ = tanh(fᵢ·Wᵢ,₁ + bᵢ,₁) ⊙ (fᵢ·Wᵢ,₂ + bᵢ,₂).
- SPA và GLU xếp xen kẽ.

## FFN làm gì?

Attention trộn giữa các cột; FFN biến đổi vector của từng cột, không trộn cột.

Với z = [2; −1], các lớp tuyến tính giữ nguyên số:

| | Kết quả |
|---|---|
| FFN: ReLU(z) | [2; 0] |
| GLU: tanh(z) ⊙ z | [1,93; 0,76] |

## Ví dụ sức uốn

tanh(x − 5) × (x − 8): x = 3 ra 4,82; x = 6,5 ra −1,36; x = 10 ra 2,00. Đổi dấu hai lần; FFN một nơ-ron ẩn đổi dấu nhiều nhất một lần (FFN nhiều nơ-ron vẫn làm được).

## Bằng chứng và lưu ý

| Bảng 4 | Hạng (thấp hơn là tốt hơn) |
|---|---|
| Gốc | 4,31 |
| + GLU | 3,71 |
| + SPA + IAI | 2,45 |
| + SPA + IAI + GLU | 2,31 |

Bài không chứng minh bằng lý thuyết rằng GLU khớp ranh giới bất thường tốt hơn, chỉ có thực nghiệm. GLU không phải ý mới của tác giả.

## Câu để nói

> "FFN xử lý riêng vector của từng cột sau attention. Tác giả thay nó bằng GLU vì phép nhân hai nhánh giúp mô hình linh hoạt hơn, kết quả tốt hơn mà chi phí gần như không đổi."

Related: [[method-3-1-notes]], [[p1-p2-p3-notes]].
