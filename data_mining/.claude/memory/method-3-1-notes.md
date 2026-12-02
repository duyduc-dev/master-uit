---
name: method-3-1-notes
description: Vietnamese notes on Section 3 overview and 3.1 (SPA and interaction-attenuated initialization), with examples
metadata:
  type: project
---

Saved at the user's request on 2026-11-30. Example numbers are made up for illustration unless a paper table is named.

## Mục 3: Tổng quan (Hình 2)

Bảng → tiền xử lý → embedding (mỗi cột một vector) → [SPA → GLU] × L (L = 3) → đầu dự đoán → p

- SPA giải quyết P1; GLU giải quyết P3.

## 3.1 A. SPA

`z' = softmax(((z·Wq)(z·Wk)ᵀ ⊕ M) / √d) (z·Wv)`

- M cố định: −∞ (cài đặt dùng −10⁵) nếu I(cột nhận) > I(cột gửi), ngược lại 0.
- I(·) đo bằng mutual information. Wq, Wk, Wv học được. Mặc định 32 đầu attention.

Độ quan trọng Toán 0,6 > Văn 0,3 > SBD 0,05; giá trị Toán [6, 0], Văn [2, 4], SBD [10, 10]:

| Cột nhận | Điểm (Toán, Văn, SBD) | Sau softmax có mặt nạ | Đầu ra |
|---|---|---|---|
| Toán | 0, 1, 2 | 1; 0; 0 | [6, 0] |
| Văn | 1, 1, 2 | 0,5; 0,5; 0 | [4, 2] |
| SBD | 1, 0, 0 | 0,58; 0,21; 0,21 | [6; 2,97] |

## 3.1 B. Khởi tạo giảm tương tác (IAI)

`Var(w) = γ · Var_prev(w)`, γ = 10⁻⁴, trung bình 0; Var_prev theo He hoặc Xavier; áp dụng cho mọi tham số trong SPA.

Khác ReZero, LayerScale: làm nhỏ trực tiếp trọng số, không nhân cả nhánh với một hệ số học được.

### Vì sao cần IAI?

- SPA chỉ chặn một chiều; các đường còn lại lúc đầu trộn theo trọng số ngẫu nhiên.
- Ví dụ Văn = 5: chỉ SPA thì F = +3,2 ra 8,2; thêm IAI thì F = +0,032 ra 5,032.
- Tương tác có ích lớn dần theo dữ liệu. Không bỏ hẳn vì tương tác vẫn cần thiết.

| Bảng 4 | Hạng (thấp hơn là tốt hơn) |
|---|---|
| Gốc | 4,31 |
| + IAI | 3,87 |
| + SPA | 3,73 |
| + SPA + IAI | 2,45 |

## Câu để nói

> "SPA chặn cột kém quan trọng truyền thông tin sang cột quan trọng hơn. SPA chỉ chặn một chiều, nên cần thêm IAI để lúc đầu các cột gần như không trộn với nhau; mô hình chỉ tăng tương tác khi dữ liệu cho thấy có ích."

Related: [[p1-p2-p3-notes]], [[related-work-notes]], [[paper-weak-points]].
