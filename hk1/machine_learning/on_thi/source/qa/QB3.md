@@ I
**Đề bài:** thiết kế một **MLP hai lớp** (một lớp ẩn + một lớp output) tạo biên quyết định hình **ngũ giác** đi qua 5 điểm $(0.2,0.7),(0.3,0.2),(0.5,1.0),(0.7,0.2),(0.8,0.7)$. Điểm trong và trên cạnh là lớp 1, còn lại lớp 0. Hàm kích hoạt là hàm bậc thang $\text{step}(z)=1$ nếu $z\ge0$. Trọng số **chọn bằng tay** (không huấn luyện).

**Ý tưởng:** mỗi cạnh là một đường thẳng nên là *một nơ-ron* (cho 1 ở phía trong). Ngũ giác lồi = phần chung (AND) của 5 nửa mặt phẳng. Lớp ẩn có 5 nơ-ron, lớp output làm phép AND: tổng 5 nơ-ron trừ 5, $\ge0$ thì ra 1.

*Lưu ý:* file `requirement.md` trong thư mục BT3 bị chép nhầm nội dung BT2; đề thật nằm ở ô đầu tiên của notebook mẫu.
@@ H Thiết kế mạng
@@ MC Bài 15
Số nơ-ron ẩn cần cho ngũ giác là
A) 5 (mỗi cạnh một nơ-ron)
B) 1
C) 10
D) 25
= A | Đa giác lồi $k$ cạnh cần $k$ nơ-ron ẩn.
@@ MC Bài 15
Lớp output của BT3 là
A) AND của 5 nơ-ron ẩn: $W_2=(1,1,1,1,1)$, $b_2=-5$
B) OR của 5 nơ-ron ẩn
C) $W_2=(1,1,1,1,1)$, $b_2=0$
D) $W_2=(0,0,0,0,0)$
= A | Cả 5 bằng 1: $5-5=0\ge0\to1$; chỉ cần một cái bằng 0: $\le-1<0\to0$.
@@ MC Bài 15
Hệ số góc của cạnh nối $(0.2,0.7)$ và $(0.3,0.2)$ là
A) $-5$
B) $5$
C) $-0.2$
D) $0.5$
= A | $\frac{0.2-0.7}{0.3-0.2}=\frac{-0.5}{0.1}=-5$.
@@ MC Bài 15
Phương trình đường thẳng qua hai điểm trên là
A) $x_2=-5x_1+1.7$
B) $x_2=5x_1+1.7$
C) $x_2=-5x_1-1.7$
D) $x_2=0.2x_1$
= A | $x_2-0.7=-5(x_1-0.2)\Rightarrow x_2=-5x_1+1.7$.
@@ MC Bài 15
Neuron cho cạnh đó (bên trong $\ge0$) có dạng
A) $5x_1+x_2-1.7\ge0$
B) $-5x_1-x_2+1.7\ge0$
C) $5x_1+x_2+1.7\ge0$
D) $x_1-5x_2\ge0$
= A | Thử tâm $(0.5,0.5)$: $5(0.5)+0.5-1.7=1.3\ge0$. Dấu ngược lại cho giá trị $-1.3<0$ (bật phía ngoài).
@@ MC Bài 15
Neuron cạnh đáy $(0.3,0.2)$–$(0.7,0.2)$ là
A) $x_2-0.2\ge0$
B) $x_1-0.2\ge0$
C) $x_2+0.2\ge0$
D) $-x_2+0.2\ge0$
= A | Tâm $(0.5,0.5)$ cho $0.3\ge0$ (phía trong).
@@ MC Bài 15
Neuron cạnh phải trên $(0.5,1.0)$–$(0.8,0.7)$ là
A) $-x_1-x_2+1.5\ge0$
B) $x_1+x_2-1.5\ge0$
C) $x_1-x_2+0.5\ge0$
D) $-x_1+x_2-1.5\ge0$
= A | Tại $(0.5,1.0)$: $-0.5-1+1.5=0$ ✓; tại $(0.8,0.7)$: $-0.8-0.7+1.5=0$ ✓; tâm: $-1+1.5=0.5\ge0$.
@@ MC Bài 15
Kiểm tra nhanh một cạnh đúng là
A) cho giá trị bằng 0 tại hai đỉnh của nó
B) cho giá trị bằng 1 tại tâm
C) có hệ số dương
D) có $b=0$
= A | Và dấu phải làm tâm cho giá trị $\ge0$.
@@ H Code và kiểm tra
@@ MC Bài 15
Biến `EPS = 1e-9` được cộng vào bias nhằm
A) các điểm nằm đúng trên cạnh (giá trị đúng bằng 0) không bị xếp sai do sai số làm tròn số thực
B) tăng tốc độ
C) giảm số nơ-ron
D) bỏ lớp output
= A | Ví dụ điểm $(0.74,0.4)$ nằm trên cạnh phải dưới nhưng $-5(0.74)+0.4+3.3$ tính ra $-4.4\times10^{-16}$ thay vì 0. Không có EPS thì 42 trong 505 điểm trên cạnh bị sai.
@@ MC Bài 15
`X @ W1.T + b1` tính
A) 5 giá trị $w^\top x+b$ của cả 5 nơ-ron ẩn cùng lúc, cho mọi điểm trên lưới
B) chỉ một nơ-ron
C) lớp output
D) hàm kích hoạt
= A | `np.stack(..., axis=-1)` ghép $x_1,x_2$ thành mảng $(500,500,2)$ nên không cần vòng lặp.
@@ MC Bài 15
Nếu chọn sai $b_2=-4$ (thay vì $-5$) thì vùng lớp 1
A) thành hình ngôi sao 5 cánh (vì cả vùng tổng bằng 4 cũng ra 1)
B) vẫn là ngũ giác
C) rỗng
D) toàn mặt phẳng
= A | Điểm chỉ vi phạm một cạnh cũng được tính.
@@ MC Bài 15
Có thể chọn $b_2=-4.5$ vì
A) $h_i$ chỉ nhận 0 hoặc 1 nên tổng $5$ cho $+0.5$, tổng $4$ cho $-0.5$: kết quả như nhau, lại có "khoảng an toàn"
B) $-4.5$ cho kết quả khác
C) $b_2$ không ảnh hưởng
D) $b_2=0$ cũng đúng
= A | Tổng là số nguyên.
@@ MC Bài 15
Trong notebook, tâm $(0.5,0.5)$ cho kết quả
A) $1$ (ở trong); $(0.1,0.1)$, $(0.9,0.9)$, $(0.5,1.05)$, $(0.5,0.1)$ cho $0$
B) $0$
C) $0.5$
D) không xác định
= A | 5 đỉnh cũng cho 1 (nhờ EPS); 505 điểm trên biên: 0 điểm sai.
@@ MC Bài 15
Ở hình "số neuron ẩn đang bật", điểm $(0.5,0.1)$ có tổng bằng 4 vì
A) nằm dưới cạnh đáy nên chỉ $h_1$ tắt
B) nằm ngoài cả hai cạnh
C) nằm trên biên
D) chỉ $h_5$ tắt
= A | $(0.1,0.1)$: nằm dưới đáy và ngoài cạnh trái dưới nên tổng 3.
@@ MC Bài 15
Hàm bậc thang không huấn luyện được bằng gradient descent vì
A) đạo hàm bằng 0 hầu khắp nơi (gradient không mang thông tin)
B) quá lớn
C) quá chậm
D) luôn dương
= A | Mạng thật dùng sigmoid, tanh hoặc ReLU; $\sigma(100z)$ cho biên gần giống ngũ giác nhưng mềm.
@@ MC Bài 15
Để biểu diễn một vùng **lõm** (ví dụ ngôi sao 5 cánh) cần
A) 3 lớp: AND trong từng mảnh lồi rồi OR các mảnh
B) 1 neuron
C) 2 lớp là đủ
D) không biểu diễn được
= A | Hai lớp chỉ cho vùng lồi.
@@ TL Bài 15 2.0
Tìm phương trình năm cạnh của ngũ giác dưới dạng $w_1x_1+w_2x_2+b\ge0$ (bên trong $\ge0$). Nêu cách chọn dấu.
---
Vòng đỉnh: $(0.3,0.2)\to(0.7,0.2)\to(0.8,0.7)\to(0.5,1.0)\to(0.2,0.7)$. Với mỗi cạnh: tính hệ số góc, viết phương trình đường thẳng, chọn dấu sao cho tâm $(0.5,0.5)$ cho giá trị $\ge0$.

| Neuron | Cạnh | Phương trình | $(w_1,w_2,b)$ |
|---|---|---|---|
| $h_1$ | đáy | $x_2-0.2\ge0$ | $(0,1,-0.2)$ |
| $h_2$ | trái dưới | $5x_1+x_2-1.7\ge0$ | $(5,1,-1.7)$ |
| $h_3$ | trái trên | $x_1-x_2+0.5\ge0$ | $(1,-1,0.5)$ |
| $h_4$ | phải trên | $-x_1-x_2+1.5\ge0$ | $(-1,-1,1.5)$ |
| $h_5$ | phải dưới | $-5x_1+x_2+3.3\ge0$ | $(-5,1,3.3)$ |

Ví dụ cạnh trái dưới: hệ số góc $\frac{0.2-0.7}{0.3-0.2}=-5$; $x_2=-5x_1+1.7$; dạng $5x_1+x_2-1.7$ hay $-5x_1-x_2+1.7$; tâm cho $5(0.5)+0.5-1.7=1.3\ge0$ nên chọn dạng thứ nhất.
@@ TL Bài 15 1.5
Chứng minh mạng với $W_2=(1,1,1,1,1)$, $b_2=-5$ chỉ bắn 1 trong ngũ giác. Cho biết điều gì xảy ra nếu $b_2=-4$.
---
Mỗi $h_i\in\{0,1\}$ nên $\sum h_i\le5$, và bằng 5 khi và chỉ khi cả 5 bằng 1 (điểm thỏa cả 5 cạnh, tức trong ngũ giác). $y=\text{step}(\sum h_i-5)$: tổng 5 cho $0\ge0\to1$; tổng $\le4$ cho $\le-1<0\to0$.

Nếu $b_2=-4$: tổng 4 cũng cho $0\ge0\to1$, tức cả điểm chỉ vi phạm một cạnh cũng được tính: vùng 1 là ngũ giác cộng 5 tam giác nhỏ quanh nó (hình ngôi sao 5 cánh, các mũi nhọn kéo xa như $(0.5,-0.8)$ và $(0.05,1.45)$).
@@ TL Bài 15 2.0
Giải thích vai trò của `EPS = 1e-9`. Cho ví dụ điểm cụ thể và nêu kết quả kiểm tra bằng số trong notebook.
---
Đề yêu cầu điểm trên cạnh thuộc lớp 1, tức $w^\top x+b\ge0$ khi giá trị đúng bằng 0. Số thực máy tính có sai số làm tròn: điểm $(0.74,0.4)$ nằm đúng trên cạnh phải dưới nhưng $-5(0.74)+0.4+3.3$ tính ra $-4.4\times10^{-16}$, nên bị xếp nhầm vào lớp 0. Cộng $10^{-9}$ vào bias "nới" mỗi cạnh một chút: đủ lớn để bù sai số ($\sim10^{-16}$), đủ nhỏ để không đổi hình.

Kiểm tra: không có EPS thì 42/505 điểm trên cạnh sai; có EPS thì 0 điểm sai; 5 đỉnh ra 1; tâm ra 1; bốn điểm ngoài ($(0.1,0.1)$, $(0.9,0.9)$, $(0.5,1.05)$, $(0.5,0.1)$) ra 0.
@@ TL Bài 15 2.0
Một perceptron, hai lớp, ba lớp biểu diễn được vùng nào? Với mỗi vùng nêu ví dụ, và giải thích vì sao BT3 cần đúng hai lớp.
---
| Kiến trúc | Biểu diễn được | Ví dụ |
|---|---|---|
| 1 neuron | một nửa mặt phẳng | AND, OR (không làm được XOR) |
| 2 lớp (1 lớp ẩn) | vùng lồi (giao các nửa mặt phẳng) | ngũ giác, tam giác, XOR (một dải) |
| 3 lớp (2 lớp ẩn) | hợp của các vùng lồi: lõm, có lỗ, nhiều mảnh | ngôi sao, chữ L |

BT3: một neuron chỉ có một biên thẳng mà ngũ giác có 5 cạnh. Ngũ giác lồi nên chỉ cần AND các cạnh: một lớp ẩn (5 cạnh) và một lớp output (AND), tức 2 lớp. Số nơ-ron ẩn $=$ số cạnh.
@@ TL Bài 15 1.5
Từ bài toán ngũ giác, thiết kế MLP cho hình **tam giác** có đỉnh $(0,0)$, $(1,0)$, $(0,1)$ (trong và trên cạnh là lớp 1).
---
Ba cạnh: $x_2=0$; $x_1=0$; $x_1+x_2=1$. Phía trong: $h_1$: $x_2\ge0$ ($w=(0,1)$, $b=0$); $h_2$: $x_1\ge0$ ($(1,0)$, $0$); $h_3$: $-x_1-x_2+1\ge0$ ($(-1,-1)$, $1$). Kiểm tra tâm $(0.2,0.2)$: $0.2,0.2,0.6\ge0$. Đầu ra AND: $y=\text{step}(h_1+h_2+h_3-3)$ ($W_2=(1,1,1)$, $b_2=-3$).
