# Prediction Head – gộp token thành một dự đoán

::: tip Ví dụ xuyên suốt: ngân hàng duyệt vay
- **Việc cần làm:** sau khối cuối, mỗi thông tin của khách (thu nhập, tuổi, trễ hạn, mã KH) có một hàng số. Cần **một** câu trả lời: xác suất duyệt vay.
- **Cách làm:** lớp 1 **gộp 4 thông tin**, P-ReLU, lớp 2 **gộp các "giám khảo"**, rồi sigmoid.
:::

## Chạy từng bước trên khách A

Bấm **Tiếp →**. Hình dung mỗi cột số là ý kiến của một "giám khảo" (chỉ là phép so sánh cho dễ hiểu).

<HeadSteps />

## Công thức (Eq. 5)

$$
p=\phi\Big(\mathrm{Linear}_d\big(\text{P-ReLU}(\mathrm{Linear}_f(z^{(L)}))\big)\Big)
$$

| Ký hiệu | Trong ví dụ trên |
|---|---|
| $\mathrm{Linear}_f$ | bước 1: gộp 4 thông tin, $W_f\in\mathbb{R}^{f\times C}$ |
| $\text{P-ReLU}$ | bước 2: số âm nhân $a$ |
| $\mathrm{Linear}_d$ | bước 3: gộp các cột (giám khảo) thành 1 số |
| $\phi$ | bước 4: sigmoid (đa lớp: softmax) |

$C$ là số đầu ra: $C=1$ cho nhị phân và hồi quy, $C=$ số lớp cho đa lớp.

::: warning Khác biệt giữa paper và code
- Code gộp **đặc trưng trước** bằng Linear $f\to1$ (mỗi đặc trưng một trọng số chung cho mọi chiều), rồi LayerNorm, P-ReLU, Linear $d\to C$. Ở trên là thứ tự theo paper.
- Code trả về **logits thô**, không có sigmoid/softmax ở cuối; loss lo phần đó. Hồi quy trong code **không** qua sigmoid.
:::
