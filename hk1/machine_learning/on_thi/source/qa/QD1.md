@@ I
**Đề thi thử số 1** (do mình soạn theo dạng đề thi trắc nghiệm và tự luận; 90 phút, được dùng tài liệu). Phần trắc nghiệm 16 câu, phần tự luận 5 câu có tính tay. **Cách làm:** trắc nghiệm đọc kỹ, tính nhẩm; tự luận viết công thức trước rồi thế số. Mỗi câu ghi bài tương ứng để quay lại ôn.
@@ H Trắc nghiệm tổng hợp
@@ MC Bài 1
Bài toán nào sau đây là học **có giám sát**?
A) Lọc thư rác dựa trên các thư đã được gắn nhãn "rác/không rác"
B) Chia khách hàng thành các nhóm giống nhau khi không có nhãn
C) Nén dữ liệu 100 cột xuống 10 cột bằng PCA
D) Agent học chơi cờ nhờ phần thưởng
= A | **Hiểu đơn giản:** có đáp án kèm theo (nhãn) là có giám sát. B là phân cụm, C là giảm chiều (không giám sát), D là học tăng cường.
@@ MC Bài 2
Hai vector chuẩn tâm $x=(1,2,3)$ và $y=(3,2,1)$ (đã trừ trung bình: $x_c=(-1,0,1)$, $y_c=(1,0,-1)$) có hệ số tương quan
A) $-1$
B) $1$
C) $0$
D) $0.5$
= A | $y_c=-x_c$: hai vector ngược hướng, $\cos180^\circ=-1$.
@@ MC Bài 3
10-fold cross-validation trên 200 mẫu: mỗi lần khớp dùng bao nhiêu mẫu để train?
A) $180$
B) $20$
C) $190$
D) $100$
= A | Mỗi fold có $200/10=20$ mẫu; lần $b$ train trên $9$ fold $=180$ mẫu, đánh giá trên 20.
@@ MC Bài 4
$f(x)=x^2-4x$, bắt đầu $x_0=0$, $\alpha=0.25$. Sau hai bước GD, $x_2$ bằng
A) $1.5$
B) $1$
C) $2$
D) $0.5$
= A | $f'(x)=2x-4$. $f'(0)=-4$: $x_1=0+0.25\cdot4=1$. $f'(1)=-2$: $x_2=1+0.25\cdot2=1.5$ (đang tiến về đáy $x^*=2$).
@@ MC Bài 5
Với $\mathcal L(w)=w^2$, GD hội tụ khi hệ số học $\eta$ thỏa
A) $0<\eta<1$
B) $\eta>1$
C) $\eta=1$
D) mọi $\eta>0$
= A | $w_{t+1}=(1-2\eta)w_t$ nên cần $|1-2\eta|<1$. $\eta=1$ cho $-1$: dao động.
@@ MC Bài 6
Tung một đồng xu 12 lần được 3 mặt ngửa. MLE của xác suất ngửa là
A) $0.25$
B) $0.5$
C) $3$
D) $0.75$
= A | $\hat b=N_1/N=3/12$.
@@ MC Bài 7
Khi $\lambda\to\infty$ trong Ridge regression, các trọng số $w_k$ ($k\ge1$)
A) tiến về 0 và mô hình gần phẳng (underfit)
B) tiến về vô cùng
C) không đổi
D) bằng nghiệm OLS
= A | Phạt càng nặng thì trọng số càng bị kéo về 0; chỉ còn $w_0\approx\bar y$.
@@ MC Bài 8
Một mô hình có $\text{bias}^2=4$, $\text{variance}=2$, nhiễu $\sigma^2=1$. Sai số kỳ vọng là
A) $7$
B) $6$
C) $8$
D) $2$
= A | $4+2+1=7$.
@@ MC Bài 9
Gần $z=-2$ đạo hàm của ReLU là
A) $0$
B) $1$
C) $-2$
D) $0.25$
= A | ReLU phía âm phẳng: đạo hàm 0 (nơ-ron có thể "chết"). Sigmoid thì đạo hàm tối đa $0.25$.
@@ MC Bài 10
Logistic với $w=(1,-1)$, $b=0$ cho điểm $x=(2,2)$ xác suất $P(y=1\mid x)$ bằng
A) $0.5$ (điểm nằm trên biên)
B) $1$
C) $0$
D) $0.88$
= A | $z=2-2+0=0$; $\sigma(0)=0.5$.
@@ MC Bài 11
Softmax của $z=(0,\ln2,0)$ là
A) $(0.25,\ 0.5,\ 0.25)$
B) $(1/3,1/3,1/3)$
C) $(0,1,0)$
D) $(0.2,0.6,0.2)$
= A | $e^z=(1,2,1)$, tổng 4: $(0.25,0.5,0.25)$.
@@ MC Bài 12
$P(A)=0.3$, $P(B\mid A)=0.8$, $P(B\mid\neg A)=0.2$. Khi đó $P(A\mid B)\approx$
A) $0.63$
B) $0.8$
C) $0.24$
D) $0.3$
= A | Tử $0.8\cdot0.3=0.24$; evidence $0.24+0.2\cdot0.7=0.38$; $0.24/0.38\approx0.632$.
@@ MC Bài 13
Hai lớp Gauss cùng $\Sigma=I$, prior bằng nhau, $\mu_1=(0,0)$, $\mu_2=(3,3)$. Điểm $x=(1,1)$ được phân vào
A) lớp 1
B) lớp 2
C) hòa
D) không xác định
= A | Khi $\Sigma=I$ và prior bằng nhau, luật là "tâm gần nhất": $d^2=2$ tới $\mu_1$ so với $8$ tới $\mu_2$.
@@ MC Bài 14
Perceptron có $w=(1,0)$, điểm $(0,1)$ nhãn $+1$. Sau khi cập nhật, $w$ bằng
A) $(1,1)$
B) $(1,-1)$
C) $(0,1)$
D) $(1,0)$
= A | $y(w\cdot x)=0\le0$ là sai; $w\leftarrow w+yx=(1,0)+(0,1)$.
@@ MC Bài 15
Perceptron làm cổng AND của 3 đầu vào có
A) trọng số $(1,1,1)$ và ngưỡng 3
B) trọng số $(1,1,1)$ và ngưỡng 1
C) trọng số $(1,1,1)$ và ngưỡng 2
D) trọng số $(0,0,0)$ và ngưỡng 3
= A | Chỉ khi cả ba bằng 1 mới đạt tổng 3.
@@ MC Bài 17
Ma trận hiệp phương sai có trị riêng $6$ và $2$. Thành phần chính thứ nhất giữ
A) $75\%$ phương sai
B) $50\%$
C) $25\%$
D) $100\%$
= A | $\frac{6}{6+2}=0.75$.
@@ TL Bài 4,5 2.0
Cho $f(w)=(w-3)^2$. (a) Viết công thức cập nhật GD. (b) Từ $w_0=0$ với $\alpha=0.25$, tính $w_1$ và $w_2$. (c) Tìm điều kiện $\alpha$ để GD hội tụ.
---
**(a)** $f'(w)=2(w-3)$; $w_{t+1}=w_t-\alpha\cdot2(w_t-3)$.

**(b)** $f'(0)=-6$: $w_1=0+0.25\cdot6=1.5$. $f'(1.5)=-3$: $w_2=1.5+0.25\cdot3=2.25$. Đang tiến về đáy $w^*=3$.

**(c)** $w_{t+1}-3=(1-2\alpha)(w_t-3)$. Sai số nhân với $r=1-2\alpha$ mỗi bước; hội tụ khi $|r|<1\iff0<\alpha<1$. Ở đây $r=0.5$ nên sai số giảm một nửa mỗi bước ($3\to1.5\to0.75$). $\alpha=0.5$ cho $r=0$ (một bước); $\alpha=1$ cho $r=-1$ (dao động).
@@ TL Bài 10 2.0
Một điểm dữ liệu $x=(1,2)$ nhãn $y=0$. Logistic regression với $w=(0,0)$, $b=0$, $\alpha=1$. (a) Tính $a$ và BCE. (b) Tính gradient. (c) Cập nhật và tính $a$ mới.
---
**(a)** $z=0$, $a=\sigma(0)=0.5$. $L=-[0\cdot\log a+(1-0)\log(1-a)]=-\ln0.5=0.693$.

**(b)** $a-y=0.5$. $\nabla_wL=(a-y)x=(0.5,1)$; $\partial_bL=0.5$.

**(c)** $w=(0,0)-1\cdot(0.5,1)=(-0.5,-1)$; $b=-0.5$. $z=-0.5\cdot1-1\cdot2-0.5=-3$; $a=\sigma(-3)\approx0.047$ (gần nhãn 0, đúng hướng). Loss mới $-\ln(1-0.047)=0.048$.
@@ TL Bài 12,13 2.5
Một chiều, hai lớp Gauss cùng phương sai $\sigma^2=1$: lớp 1 có $\mu_1=0$, prior $0.8$; lớp 2 có $\mu_2=4$, prior $0.2$. (a) Viết hàm phân biệt $\delta_k(x)$. (b) Tìm điểm biên $x^*$. (c) So với trường hợp prior bằng nhau và nhận xét.
---
**(a)** Cùng $\sigma^2$ nên $\delta_k(x)=\ln\pi_k-\frac{(x-\mu_k)^2}{2}$ (bỏ các số hạng chung).

**(b)** $\delta_1=\delta_2$: $\ln0.8-\frac{x^2}2=\ln0.2-\frac{(x-4)^2}2\Rightarrow\ln4=\frac{x^2-(x-4)^2}{2}=\frac{8x-16}2=4x-8\Rightarrow x^*=\frac{8+\ln4}4\approx2.347$. Điểm $x<2.347$ vào lớp 1.

**(c)** Prior bằng nhau thì $x^*=\frac{\mu_1+\mu_2}2=2$. Khi lớp 1 phổ biến hơn (prior $0.8$), biên **dịch về phía lớp hiếm** (2.347 > 2): cần bằng chứng mạnh hơn mới dự đoán lớp hiếm.
@@ TL Bài 16 3.0
Mạng $1\to1\to1$ sigmoid: $x=1$, $W^{[1]}=1$, $W^{[2]}=1$, bias bằng 0, $y=1$. (a) Đi xuôi. (b) Loss BCE. (c) $\delta^{[2]}$ và $\partial_{W^{[2]}}L$. (d) $\delta^{[1]}$ và $\partial_{W^{[1]}}L$.
---
**(a)** $z^{[1]}=1$, $a^{[1]}=\sigma(1)=0.731$; $z^{[2]}=0.731$, $a^{[2]}=\sigma(0.731)=0.675$.

**(b)** $L=-\ln0.675=0.393$.

**(c)** $\delta^{[2]}=a^{[2]}-y=-0.325$; $\partial_{W^{[2]}}L=\delta^{[2]}a^{[1]}=-0.325\cdot0.731=-0.238$.

**(d)** $\delta^{[1]}=W^{[2]}\delta^{[2]}\cdot a^{[1]}(1-a^{[1]})=(-0.325)\cdot(0.731\cdot0.269)=-0.325\cdot0.1966=-0.064$; $\partial_{W^{[1]}}L=\delta^{[1]}x=-0.064$. Cả hai gradient âm nên GD sẽ *tăng* hai trọng số để $a^{[2]}$ tiến gần 1.
@@ TL Bài 17 2.0
Ba điểm $(1,2),(3,4),(5,6)$. (a) Chuẩn tâm. (b) Tính $S=\frac1nX^\top X$. (c) Trị riêng và vector riêng. (d) Tọa độ chiếu lên thành phần chính đầu và tỉ lệ phương sai giữ lại.
---
**(a)** Trung bình $(3,4)$: $X=(-2,-2),(0,0),(2,2)$.

**(b)** $\sum x_1^2=8$, $\sum x_2^2=8$, $\sum x_1x_2=8$; $S=\frac13\begin{bmatrix}8&8\\8&8\end{bmatrix}=\begin{bmatrix}8/3&8/3\\8/3&8/3\end{bmatrix}$.

**(c)** $\det(S-\lambda I)=(8/3-\lambda)^2-(8/3)^2=0\Rightarrow\lambda=16/3$ hoặc $0$. Vector riêng của $16/3$: $v=(1,1)/\sqrt2$.

**(d)** $z=(x_1+x_2)/\sqrt2$: $-4/\sqrt2=-2.83$, $0$, $2.83$. Tỉ lệ giữ $\frac{16/3}{16/3+0}=100\%$: ba điểm nằm đúng trên một đường thẳng nên một chiều là đủ.
