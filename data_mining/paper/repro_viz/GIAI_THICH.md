# Giải thích từng tab của explainer.html

Các số trong hình là số ví dụ, không phải trọng số đã huấn luyện. Nguồn: báo cáo tái hiện ExcelFormer (§3.3–3.5, Table 3–4).

## 1. GLU

**Việc nó làm:** thay lớp FFN của Transformer bằng một "cổng".

```
z′ = tanh(Linear₁(z)) ⊙ Linear₂(z)
      └── cổng (−1..1) ┘   └─ giá trị ─┘
```

- **Cổng** là tanh. Gần 0 thì chặn, gần ±1 thì cho qua.
- **Giá trị** là một phép tuyến tính bình thường.
- Đầu ra = cổng × giá trị.

**Trong HTML:**

- **Đồ thị:** kéo w₁ lên cao thì cổng dốc, đường xanh (GLU) nhảy đột ngột tại một ngưỡng, giống một lần chia của cây quyết định.
- **Đường cam (ReLU):** chỉ gấp khúc, không nhảy.
- **Điều tab muốn nói:** GLU khớp được ranh giới bất quy tắc (vấn đề P3), còn FFN thì quá trơn.
- **Phần 2 (Eq. 6):** một giá trị cột, ví dụ thu nhập = 1.0, được biến thành token 4 chiều. Bạn thấy cổng, giá trị và token cuối.
- **Hộp vàng:** nhắc rằng trong thí nghiệm của nhóm, GLU không cải thiện kết quả (Table 3: +GLU xếp 4.06 so với baseline 3.55 trên 48 bộ nhỏ).

## 2. Prediction Head

**Việc nó làm:** sau 3 khối SPA+GLU còn một ma trận 4 đặc trưng × 4 chiều. Head biến nó thành **một dự đoán**.

```
z (4×4) → ① Linear_f (trộn 4 đặc trưng) → 1×4
        → ② P-ReLU (số âm × a)
        → ③ Linear_d (4 chiều → C)
        → ④ sigmoid / softmax → p
```

**Trong HTML:**

- **Thanh trượt w_f:** mức đóng góp của từng đặc trưng (thu nhập, tuổi, trễ hạn, nợ). Kéo là thấy p đổi.
- **Thanh a:** độ dốc phần âm của P-ReLU.
- **Nút nhị phân / đa lớp:** nhị phân ra một xác suất duyệt/từ chối, đa lớp ra 3 xác suất có tổng bằng 1.

**Lưu ý:** demo tính f→1 rồi d→C như code công bố của tác giả. Eq. 10 trong báo cáo không nêu kích thước trung gian.

## 3. Hid-Mix

**Việc nó làm:** tạo mẫu huấn luyện mới bằng cách trộn **hai mẫu** sau lớp embedding.

- Hai ma trận 4×4: mẫu 1 (nhãn 1, màu xanh) và mẫu 2 (nhãn 0, màu cam).
- **S_H** là dải 0/1 chọn cột chiều nào lấy từ mẫu 1. Có ⌊λ·4⌋ số 1.
- **Mẫu trộn z_m** gồm vài cột của mẫu 1 và phần còn lại của mẫu 2.
- **Nhãn mới:** y_m = λ·1 + (1−λ)·0. Ví dụ λ = 0.5 cho nhãn 0.5.

**Trong HTML:**

- Kéo λ thì số cột lấy từ mẫu 1 đổi theo.
- Nút "Lấy λ ~ Beta" bốc λ ngẫu nhiên như lúc huấn luyện thật.
- Nút "Chọn lại chiều" đổi cột nào được lấy.

## 4. Feat-Mix

**Việc nó làm:** trộn hai mẫu **ở đầu vào**, theo cột (thu nhập, tuổi, trễ hạn, nợ), và chia nhãn theo độ quan trọng của cột.

| Cột | Thu nhập | Tuổi | Trễ hạn | Nợ |
|---|---|---|---|---|
| I (độ quan trọng) | 0.60 | 0.05 | 0.20 | 0.15 |

- Lấy 2 cột đầu (thu nhập, tuổi) từ mẫu 1: **Λ = 0.60 + 0.05 = 0.65**.
- CutMix chia theo số cột, cho 2/4 = 0.50.

**Trong HTML:**

- **Bấm tên cột:** đổi cột đó giữa mẫu 1 và mẫu 2. Λ và CutMix cập nhật ngay.
- **Thử bỏ cột "thu nhập":** Λ tụt mạnh dù vẫn lấy 3/4 cột. Nhãn mới phản ánh cột quan trọng nhất còn lại hay mất.
- **Bảng cuối (Table 4):** so Mixup, CutMix, Feat-Mix, Hid-Mix trong thí nghiệm của nhóm. Điểm lệch: Mixup trên FTT tốt hơn không dùng DA (2.91 so với 3.35), paper báo ngược lại (3.80 so với 3.28).

## Slides VitePress (slides/)

Bộ slide trong `slides/` có cùng nội dung theo thứ tự: GLU (4 slide), Head (2), Hid-Mix (1), Feat-Mix (1), bảng kết quả và tóm tắt. Các hình tương tác trên slide giống hệt trong HTML.

---

# Giải thích theo slide của nhóm (`reports/Nhom12-Slide_ExcelFormer.pdf`, slide 14–21)

Đây là phần của Đặng Duy Đức: GLU, Prediction Head, Hid-Mix, Feat-Mix. Các phép tính ở slide 15, 17, 19, 21 đã được tính lại và khớp.

## Slide 14: GLU thay FFN

```
FFN:  z′ = Linear₁( ReLU( Linear₂(z) ) )
GLU:  z′ = tanh( Linear₁(z) ) ⊙ Linear₂(z)
```

- Nhánh tanh là **cổng** trong (−1, 1). Gần 0 thì chặn, gần ±1 thì cho qua.
- ⊙ là nhân từng phần tử. GLU vẫn có 2 lớp tuyến tính nên chi phí gần bằng FFN.
- **Vì sao cần:** FFN cho lời giải quá trơn (P3), khó bám ranh giới bất thường của dữ liệu bảng.
- **Eq. 5 (bên phải slide):** GLU còn dùng để tạo token từ giá trị cột: z_i = tanh(f_i·W₁+b₁) ⊙ (f_i·W₂+b₂). Mỗi cột có W, b riêng, xếp f token lại thành z⁽⁰⁾ ∈ ℝ^(f×d).
- **Code công bố:** dùng một Linear d→2d, tách thành (a, b), tính a ⊙ tanh(b). Đó là cùng một đơn vị, chỉ gộp hai lớp thành một.

## Vì sao GLU thay FFN

**Ngắn gọn:** bảng dữ liệu hay có ranh giới dạng **bậc thang** (đổi đột ngột tại một ngưỡng), còn FFN với ReLU chỉ tạo được đường **gấp khúc, trơn**. Tanh gate cho phép bật hoặc tắt hẳn một đơn vị tại một ngưỡng, giống một lần chia của cây quyết định.

**Ví dụ duyệt vay theo tuổi (slide 15).** Đích cần khớp:

| Tuổi | 15 | 40 | 70 |
|---|---|---|---|
| Khả năng duyệt | 0,20 | 0,80 | 0,30 |

FFN, 2 đơn vị ReLU:

- Mỗi ReLU là một đoạn dốc bắt đầu tại một điểm, rồi cứ thẳng mãi.
- Hai đơn vị chỉ gấp được 2 chỗ, nên đường ra là "đi lên rồi phẳng".
- Nó không kéo ngược xuống được ở tuổi 70, nên sai ở tuổi cao.
- Muốn bước nhảy ở tuổi 22 thật dốc thì phải dùng trọng số rất lớn hoặc thêm nhiều đơn vị.

GLU, mỗi ngưỡng một cổng:

```
kết quả = 0,25 + 0,3·tanh(1,3·(tuổi−22)) − 0,25·tanh(1,3·(tuổi−60))
```

- Cổng₁ lật từ −1 sang +1 quanh tuổi 22. Cổng₂ lật quanh tuổi 60.
- Hai cổng cho đúng 3 mức: 0,20 → 0,80 → 0,30.
- Tanh bị chặn trong (−1, 1), nên bước nhảy dốc mà đầu ra không bùng nổ.

**Vì sao điều này quan trọng với dữ liệu bảng:**

- Cột trong bảng thường có ý nghĩa kiểu "trên hay dưới một ngưỡng" (tuổi ≥ 22, trễ hạn ≥ 3 lần).
- Cây quyết định (GBDT) rất giỏi việc này, còn DNN thường quá mượt. Đây là vấn đề **P3**.
- GLU cho DNN một cơ chế "bật/tắt tại ngưỡng" mà không đổi cỡ mô hình. Nó vẫn có 2 lớp tuyến tính, như FFN.

**Lưu ý:** đó là lập luận của paper. Trong thí nghiệm của nhóm, GLU không cho kết quả tốt hơn:

| | Baseline | + GLU riêng |
|---|---|---|
| 48 bộ nhỏ | 3,55 | 4,06 (kém hơn) |
| 5 bộ lớn | 4,20 | 5,80 (kém hơn) |

Paper báo 4,31 → 3,71 (tốt hơn). Khi thuyết trình, nên nói: lý do thiết kế có cơ sở, nhưng nhóm chưa tái lập được lợi ích.

## Slide 15: ví dụ duyệt vay theo tuổi

Khả năng được duyệt là một **hình bậc thang hai nấc**: dưới 22 thấp, 22–60 cao, trên 60 lại thấp.

```
kết quả = 0,25 + 0,3·tanh(1,3·(tuổi−22)) − 0,25·tanh(1,3·(tuổi−60))
```

| Tuổi | cổng₁ | cổng₂ | Kết quả |
|---|---|---|---|
| 15 | −1 | −1 | 0,25 − 0,3 + 0,25 = **0,20** |
| 40 | +1 | −1 | 0,25 + 0,3 + 0,25 = **0,80** |
| 70 | +1 | +1 | 0,25 + 0,3 − 0,25 = **0,30** |

- Mỗi cổng bật tại một ngưỡng (22 và 60), như một lần chia của cây quyết định.
- FFN chỉ có 2 đơn vị ReLU thì chỉ gấp được 2 chỗ, "đi lên rồi phẳng", nên sai ở tuổi cao.
- Tham số do nhóm chọn tay, không phải mô hình đã huấn luyện.

## Slide 16: Prediction head (công thức)

```
p = φ( Linear_d( P-ReLU( Linear_f( z⁽ᴸ⁾ ) ) ) )
```

Luồng: z⁽ᴸ⁾ (f×d) → gộp f đặc trưng → số âm × a → gộp d chiều → softmax hoặc sigmoid.

- **Linear_f:** trộn các đặc trưng (trục f).
- **P-ReLU:** số âm nhân với a, và a học được.
- **Linear_d:** gộp các chiều embedding (trục d).
- **φ:** softmax cho đa lớp, sigmoid cho còn lại.
- **Code công bố khác thứ tự:** Linear f→1 trước (mỗi đặc trưng một trọng số), rồi LayerNorm, P-ReLU, Linear d→C. Code trả logit thô và hồi quy không qua sigmoid.

## Slide 17: ví dụ khách A

z⁽ᴸ⁾ có 4 thông tin × 3 "góc nhìn" (GK1–GK3), và W_f = (0,9; 0,2; 0,8; 0,02). Mã KH có trọng số 0,02, tức mô hình coi nó gần như vô nghĩa.

| Bước | Phép tính | Kết quả |
|---|---|---|
| ① Linear_f | Σ W_f·z + 0,1, mỗi cột | h = [1,57; −0,32; 1,47] |
| ② P-ReLU (a=0,25) | số âm × 0,25 | [1,57; −0,08; 1,47] |
| ③ Linear_d | 1·1,57 − 0,8·(−0,08) + 0,7·1,47 + 0,05 | logit = 2,72 |
| ④ sigmoid | 1/(1+e^−2,72) | p = 94% (duyệt) |

Khách A thực tế được duyệt, nên dự đoán đúng. Bài toán đa lớp thì bước ④ dùng softmax.

## Slide 18: Hid-Mix (công thức)

```
z_m = S_H ⊙ z₁ + (1_H − S_H) ⊙ z₂      y_m = λ_H·y₁ + (1−λ_H)·y₂
```

1. Rút λ_H ~ Beta(α, α), với α = 0,5 trong paper.
2. Chọn ngẫu nhiên ⌊λ_H·d⌋ chiều lấy từ mẫu 1 (vector s_H), phần còn lại lấy từ mẫu 2.
3. Lặp s_H cho cả f hàng thành S_H, ghép z_m, nhãn trộn cùng tỉ lệ λ_H.

- **Ý nghĩa:** mỗi chiều embedding như một "góc nhìn", nên trộn giống bagging và giảm nhiễu.
- **Code:** chọn từng chiều độc lập (Bernoulli), nên số chiều chỉ xấp xỉ ⌊λ·d⌋.

## Slide 19: Hid-Mix với hai hồ sơ vay

- A: thu nhập 25 triệu, 35 tuổi, trễ hạn 0 lần, nhãn 1 (duyệt).
- B: 8 triệu, 52 tuổi, trễ hạn 4 lần, nhãn 0 (từ chối).
- λ_H = 0,67, d = 6 nên k = ⌊0,67×6⌋ = **4 cột** lấy từ A, còn 2 cột lấy từ B.
- y_m = 0,67·1 + 0,33·0 = **0,67**.
- Cách đọc: mỗi hàng là một thông tin của khách, mỗi cột GK là một góc nhìn.

## Slide 20: Feat-Mix (công thức)

```
x_m = s_F ⊙ x₁ + (1_F − s_F) ⊙ x₂      y_m = Λ·y₁ + (1−Λ)·y₂
Λ = Σ(cột lấy từ x₁) I(f_i) / Σ(mọi cột) I(f_i)
```

- Hoán đổi **cột** trên bảng gốc, trước embedding.
- Nhãn trộn theo **độ quan trọng** I (mutual information), không đếm số cột.
- Bỏ I thì Λ = λ_F, và nó thành kiểu CutMix.
- Ít tương tác đặc trưng hơn nên cùng tinh thần với IAI.
- **Lưu ý ở chân slide:** Hình 4(b) của paper chia cho 3, không khớp Eq. 8. Nhóm dùng Eq. 8.

## Slide 21: Feat-Mix với hai hồ sơ vay

| | Thu nhập | Tuổi | Trễ hạn | Mã KH | Nhãn |
|---|---|---|---|---|---|
| I | 0,35 | 0,15 | 0,45 | 0,05 | |
| A | 25 tr | 35 | 0 | 1021 | 1 |
| B | 8 tr | 52 | 4 | 2047 | 0 |
| Lai | 8 tr (B) | 35 (A) | 4 (B) | 1021 (A) | ? |

| Feat-Mix | Kiểu CutMix |
|---|---|
| Λ = (0,15 + 0,05)/1,00 = **0,20** | λ_F = 2/4 = **0,50** |
| y_m = 0,20 → gần "từ chối" | y_m = 0,50 (vô lý) |

Hồ sơ lai có thu nhập thấp và trễ hạn 4 lần, nên đúng ra nhãn phải nghiêng về "từ chối". Feat-Mix cho 0,20, hợp lý. CutMix cho 0,50, tức nửa duyệt nửa từ chối, không hợp lý.

## Khác biệt giữa deck của nhóm và bản HTML/slide VitePress

| Điểm | Deck nhóm | HTML và slide VitePress |
|---|---|---|
| Số thứ tự công thức | Head là Eq. 9, GLU là Eq. 4–5 | Eq. 10 và 5–6 (theo PDF báo cáo) |
| α của Hid-Mix | 0,5 (như paper) | 1 |
| Độ quan trọng Feat-Mix | 0,35 / 0,15 / 0,45 / 0,05 | 0,60 / 0,05 / 0,20 / 0,15 |
| Ví dụ GLU | 2 bậc thang theo tuổi | Cổng một biến, đường cong chung |
| Ví dụ Head | 3 góc nhìn, W_f ∈ ℝ^(f×C) | Ma trận 4×4, f→1 như code |
