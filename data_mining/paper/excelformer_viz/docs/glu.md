# GLU – thay FFN bằng "cổng" (giải quyết P3)

::: tip Ví dụ xuyên suốt: ngân hàng duyệt vay
Mỗi khách hàng có 4 thông tin: **thu nhập, tuổi, số lần trễ hạn, mã khách hàng**. Mô hình dự đoán **duyệt** hay **từ chối**.
:::

## FFN là gì? (cái mà GLU thay thế)

**FFN** (*Feed-Forward Network*) là khối nhỏ sau attention trong Transformer, **xử lý từng token riêng lẻ**: attention cho các cột (thu nhập, tuổi, trễ hạn…) trao đổi thông tin, còn FFN biến đổi phi tuyến từng cột.

$$
\mathrm{FFN}(z)=\mathrm{Linear}_1\big(\mathrm{ReLU}(\mathrm{Linear}_2(z))\big)
$$

| Bước | Việc làm |
|---|---|
| $\mathrm{Linear}_2$ | nhân ma trận, cộng bias |
| ReLU | số âm → 0, số dương giữ nguyên (đây là chỗ duy nhất tạo phi tuyến) |
| $\mathrm{Linear}_1$ | nhân ma trận lần nữa |

ReLU chỉ tạo đường **thẳng rồi gấp**, nên khó bám sát "bậc thang". GLU cũng có hai lớp tuyến tính nên chi phí gần như nhau (paper §3.2).

## Vấn đề (P3): quan hệ không đều

Lấy riêng **tuổi**. Khả năng được duyệt vay **không** tăng hoặc giảm đều theo tuổi: dưới 22 tuổi thấp, 22–60 cao, trên 60 lại thấp. Có hai "bậc thang" ở tuổi 22 và 60. Cây quyết định xử lý dễ vì chỉ cần hai nhát chẻ. Mạng nơ-ron với FFN thường cho đường **trơn**, nên khó bám sát bậc thang.

## Cách giải: mỗi đơn vị có một cổng

Bấm **Tiếp →**, kéo thanh tuổi và xem đường dự đoán thay đổi.

<GluAge />

## Công thức (Eq. 4)

$$
z' = \tanh\!\big(\mathrm{Linear}_1(z)\big)\odot \mathrm{Linear}_2(z)
$$

| Ký hiệu | Trong ví dụ tuổi ở trên |
|---|---|
| $\tanh(\mathrm{Linear}_1(z))$ | **cổng**: $\tanh(1.3(\text{tuổi}-22))$, từ −1 (đóng) đến +1 (mở) |
| $\mathrm{Linear}_2(z)$ | **giá trị** gắn với cổng (+0.3, −0.25) |
| $\odot$ | nhân cổng với giá trị, rồi cộng các đơn vị lại |

Bảng 4 thông tin của khách hàng được biến thành các vector (token), và GLU làm đúng việc này **trên từng vector**, mỗi chiều một cổng. Ví dụ ở trên là phiên bản một chiều (một con số) để dễ nhìn.

## GLU cũng tạo token ban đầu

Từ giá trị của một cột (ví dụ tuổi đã chuẩn hoá $f_i$), ExcelFormer tạo vector $d$ chiều, **cùng kiểu cổng**:

$$
z_i=\tanh\!\big(f_iW_{i,1}+b_{i,1}\big)\odot\big(f_iW_{i,2}+b_{i,2}\big)
$$

Mỗi cột có bộ trọng số riêng. Xếp các token lại ta có $z^{(0)}\in\mathbb{R}^{f\times d}$, đầu vào của khối SPA đầu tiên.

<details>
<summary><b>Nâng cao:</b> xem phép tính GLU trên một vector (có số cụ thể)</summary>

<GluSteps />

</details>

::: warning Khác biệt giữa paper và code
Trong code công bố, khối GLU là **một** lớp Linear $d\to 2d$, tách đôi thành $(a,b)$ rồi tính $a\odot\tanh(b)$. Cùng một đơn vị, chỉ đổi vai hai nhánh. Khởi tạo IAI cũng áp lên lớp này.
:::

::: info Kết quả của nhóm
Paper: thêm GLU làm hạng tốt hơn (4,31 → 3,71). Nhóm chạy lại: GLU đơn lẻ **không** cải thiện (3,55 → 4,06), nên lợi ích chưa tái lập được.
:::
