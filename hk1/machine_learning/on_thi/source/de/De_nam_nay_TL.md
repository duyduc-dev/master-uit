@@ 0.5 | 4 | Một bước gradient descent
Cho hai mẫu $(x,y)=(1,2),(3,4)$, mô hình $\hat y=wx+b$ và $J=\frac{1}{2n}\sum_i(\hat y_i-y_i)^2$. Từ $(w,b)=(1,0)$, tính gradient theo $(w,b)$ rồi cập nhật đồng thời bằng GD với $\eta=0.1$.
---
**0,25 đ** Hai phần dư ban đầu đều bằng $-1$. Do đó $\partial_w J=[(-1)1+(-1)3]/2=-2$ và $\partial_b J=(-1-1)/2=-1$.

**0,25 đ** Dùng cùng gradient tại nghiệm cũ, $(w',b')=(1,0)-0.1(-2,-1)=\mathbf{(1.2,0.1)}$.
@@ 0.5 | 8 | Đánh đổi bias và variance
Tại $x_0$, ba tập train đồng xác suất cho dự đoán lần lượt là $1,2,6$. Hàm thật bằng 2, nhiễu độc lập có trung bình 0 và phương sai $1/3$. Tính bias, variance của dự đoán và MSE kỳ vọng đối với nhãn mới. Dùng mẫu số 3.
---
**0,25 đ** Dự đoán trung bình là $(1+2+6)/3=3$, suy ra bias bằng $3-2=1$. Phương sai là $[(1-3)^2+(2-3)^2+(6-3)^2]/3=14/3$.

**0,25 đ** MSE kỳ vọng là $1^2+14/3+1/3=\mathbf6$. Có thể kiểm tra bằng cách lấy trung bình ba sai số bình phương so với hàm thật rồi cộng phương sai nhiễu.
@@ 0.5 | 13 | Phân lớp bằng LDA
Hai lớp A và B có trung bình $\mu_A=(0,0)^\top$, $\mu_B=(2,2)^\top$, cùng ma trận hiệp phương sai $\Sigma=\operatorname{diag}(1,2)$ và cùng xác suất tiên nghiệm. Lập phương trình biên LDA và phân lớp điểm $(1,2)^\top$. Trình bày phép so sánh.
---
**0,25 đ** Bỏ các hạng chung, $\delta_k=x^\top\Sigma^{-1}\mu_k-\frac12\mu_k^\top\Sigma^{-1}\mu_k$. Vì $\Sigma^{-1}\mu_B=(2,1)^\top$ và $\mu_A=0$, ta có $\delta_B-\delta_A=2x_1+x_2-3$. Biên là **$2x_1+x_2=3$**.

**0,25 đ** Tại $(1,2)$, hiệu bằng $2+2-3=1>0$, chọn **lớp B**. Trung điểm $(1,1)$ nằm trên biên, phù hợp với hai tiên nghiệm bằng nhau.
@@ 0.5 | 16 | Lan truyền ngược
Mạng một đầu vào có $h=\operatorname{ReLU}(wx+b)$, $z=vh+c$ và $a=\sigma(z)$. Dùng BCE cho một mẫu $x=2,y=1$. Cho $w=1,b=-1,v=2,c=-2$. Tính $h,a$ và hai đạo hàm $\partial L/\partial v$, $\partial L/\partial w$ trước khi cập nhật.
---
**0,25 đ** Tiền kích hoạt ẩn là $1\cdot2-1=1$, nên $h=1$. Logit $z=2\cdot1-2=0$, suy ra $a=0.5$.

**0,25 đ** Với sigmoid và BCE, $\partial L/\partial z=a-y=-0.5$. Do đó $\partial L/\partial v=(a-y)h=\mathbf{-0.5}$. Vì ReLU đang ở nhánh dương, $\partial L/\partial w=(a-y)v\cdot1\cdot x=\mathbf{-2}$.
@@ 1.0 | 15 | MLP nhận diện ngũ giác
Cho ngũ giác lồi có các đỉnh theo thứ tự $A(0,0),B(4,0),C(4,2),D(2,4),E(0,2)$. Điểm bên trong và trên biên mang nhãn 1, các điểm khác mang nhãn 0. Dùng $\Theta(t)=1$ khi $t\ge0$ và bằng 0 khi $t<0$.

a) Viết 5 nơ-ron ẩn dạng $h_i=\Theta(w_{i1}x_1+w_{i2}x_2+b_i)$, mỗi nơ-ron kiểm tra một cạnh.

b) Chọn trọng số và bias đầu ra để kết hợp 5 nơ-ron. Kiểm tra tại $P(2,2)$, $Q(3,3)$ và $R(1,4)$.
---
**0,50 đ** Mỗi cạnh cho một bất phương trình. Chọn dấu sao cho điểm trong $(2,2)$ thỏa cả năm. Hai cạnh xiên CD và DE lần lượt nằm trên $x_1+x_2=6$ và $x_2-x_1=2$.

| Cạnh | Biểu thức đưa vào $\Theta$ | $(w_{i1},w_{i2},b_i)$ |
|---|---|---|
| AB | $x_2$ | $(0,1,0)$ |
| BC | $4-x_1$ | $(-1,0,4)$ |
| CD | $6-x_1-x_2$ | $(-1,-1,6)$ |
| DE | $2+x_1-x_2$ | $(1,-1,2)$ |
| EA | $x_1$ | $(1,0,0)$ |

**0,25 đ** Đầu ra là phép AND. Chọn năm trọng số bằng 1 và bias $-4.5$, tức $\hat y=\Theta(\sum_{i=1}^5h_i-4.5)$. Tổng nguyên chỉ vượt 4.5 khi cả năm điều kiện đều đúng.

**0,25 đ** P cho $(1,1,1,1,1)$ nên nhận 1. Q nằm trên CD, đầu vào thứ ba bằng 0 nên vẫn nhận 1. R vi phạm DE vì $2+1-4=-1$, cho $(1,1,1,0,1)$ nên nhận 0. Chấp nhận mọi bộ trọng số mô tả cùng miền.
