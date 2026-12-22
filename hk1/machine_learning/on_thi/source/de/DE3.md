@@ META
ĐỀ 03|Mã môn/lớp: CS2201.CH2026 (đề thi thử theo cấu trúc đề năm ngoái)|Đề thi thử số 3: các chủ đề giống đề năm ngoái (PCA, hồi quy, bias–variance, phân lớp Gauss, logistic/softmax, tối ưu, học tăng cường, MLP)|4
@@ MC
Mục tiêu của PCA là
A) giảm chiều dữ liệu trong khi giữ lại phương sai tối đa
B) tăng số chiều
C) phân cụm dữ liệu
D) tăng phương sai bằng cách thêm nhiễu
= A | PCA chọn các hướng mà dữ liệu xòe rộng nhất.
@@ MC
Dữ liệu 5 mẫu 100 chiều. Số thành phần chính có ý nghĩa tối đa là
A) 5 (không quá $\min(n,d)$; thực tế $\le n-1=4$ sau chuẩn tâm)
B) 100
C) 500
D) 95
= A | Hạng của dữ liệu không vượt quá số mẫu.
@@ MC
Hồi quy tuyến tính $J(\theta)=\frac1{2n}\|X\theta-y\|^2$ có gradient
A) $\frac1nX^\top(X\theta-y)$
B) $\frac1nX(X\theta-y)$
C) $X\theta-y$
D) $\frac1nXX^\top\theta$
= A | Đạo hàm của $\frac12\|r\|^2$ là $X^\top r$; cỡ $d\times1$.
@@ MC
Hồi quy đa thức khác hồi quy tuyến tính ở chỗ
A) phi tuyến theo đầu vào $x$ nhưng tuyến tính theo tham số
B) phi tuyến theo tham số
C) không có tham số
D) dùng cross-entropy
= A | Đặc trưng $[1,x,x^2,\dots]$ rồi giải như tuyến tính.
@@ MC
Mô hình overfit nặng. Biện pháp hợp lý là
A) regularization ($\lambda$) hoặc thêm dữ liệu
B) tăng bậc đa thức
C) bỏ tập validation
D) giảm $\lambda$ về 0
= A | Overfit = quá linh hoạt: kìm lại.
@@ MC
Variance của mô hình tại $x$ được định nghĩa là
A) $\mathbb E_D\big[(\mathbb E_D[\hat f]-\hat f)^2\big]$
B) $\mathbb E_D[\hat f]-f(x)$
C) $\mathbb E_y[(y-f(x))^2]$
D) $\hat f-f$
= A | B là bias; C là nhiễu $\sigma^2$.
@@ MC
Thêm nhiều đặc trưng vào mô hình hồi quy thì thường
A) bias giảm, variance có thể tăng
B) cả hai tăng
C) cả hai giảm
D) MSE test luôn giảm
= A | MSE test có thể tăng do overfit.
@@ MC
Chọn độ phức tạp mô hình đúng cách là
A) huấn luyện nhiều mô hình và chọn theo validation (hoặc dùng regularization)
B) chọn theo test
C) chọn theo train
D) luôn chọn mô hình đơn giản nhất
= A | Chọn bằng test làm test mất khách quan.
@@ MC
Khi tập huấn luyện nhỏ, mô hình dễ overfit nhất là
A) QDA
B) LDA
C) Naive Bayes
D) cả ba như nhau
= A | QDA có nhiều tham số hiệp phương sai nhất.
@@ MC
Các lớp có hiệp phương sai khác nhau thì phân loại chính xác hơn bằng
A) QDA
B) LDA
C) Naive Bayes luôn
D) PCA
= A | LDA ép chung $\Sigma$.
@@ MC
Loss của logistic regression với $y_i\in\{0,1\}$ và xác suất $a_i$ là
A) $-\sum[y_i\log a_i+(1-y_i)\log(1-a_i)]$
B) $\sum(y_i-a_i)^2$
C) $\sum y_i\log y_i$
D) $\sum a_i$
= A | Binary cross-entropy.
@@ MC
Mạng $784\to100\to10$ (có bias) có số tham số
A) $79\,510$
B) $78\,400$
C) $79\,400$
D) $7\,850$
= A | $(784+1)\cdot100+(100+1)\cdot10=78\,500+1010=79\,510$.
@@ MC
Quy tắc $w_{t+1}=w_t-\eta g_t/\|g_t\|$ là của
A) Normalized Gradient Descent
B) Adam
C) RMSprop
D) GD với momentum
= A | Chia cho độ dài vector gradient.
@@ MC
CW-NGD với $g=(5,-2)$, $\eta=0.2$ thay đổi $w$ một lượng
A) $(-0.2,+0.2)$
B) $(-1,+0.4)$
C) $(-0.2,-0.2)$
D) $(+0.2,-0.2)$
= A | $-\eta\,\mathrm{sign}(g)$.
@@ MC
So với NGD, Adam nổi bật vì
A) giữ thông tin độ lớn gradient và chỉnh bước theo từng tham số
B) luôn bước dài bằng nhau
C) không dùng gradient
D) không có siêu tham số
= A | NGD bỏ hết thông tin độ lớn.
@@ MC
Phương trình Bellman cho $V^\pi(s)$ có dạng
A) $\sum_{s'}P(s'\mid s,\pi(s))[R+\gamma V^\pi(s')]$
B) $\max_a\sum_{s'}P[R+\gamma V^*(s')]$
C) $\sum_{s'}P[R+\gamma\max Q]$
D) $R+\gamma$
= A | Không có max vì theo $\pi$ cho trước.
@@ MC
Cập nhật của Value Iteration là
A) $V_{t+1}(s)=\max_a\sum_{s'}P(s'\mid s,a)[R+\gamma V_t(s')]$
B) $V_{t+1}=\sum P[R+\gamma V_t]$ không max
C) $\pi_{k+1}=\arg\max$
D) $V=0$
= A | Lấy max theo hành động.
@@ MC
Bước cải thiện chiến lược của Policy Iteration dùng
A) $\pi_{k+1}(s)=\arg\max_a\sum P[R+\gamma V^{\pi_k}(s')]$
B) $\max$ trả về số, gán cho $\pi$
C) $V=\max$
D) $R$ chỉ
= A | Cần hành động nên dùng $\arg\max$.
@@ MC
Công thức cập nhật trọng số của Q-learning xấp xỉ là
A) $w_i\leftarrow w_i+\alpha[r+\gamma\max Q(s',a')-Q(s,a)]f_i(s,a)$
B) $w_i\leftarrow w_i+\alpha[r+\gamma\max Q-Q]$
C) $w_i\leftarrow w_i-\alpha[r+\gamma\max Q-Q]f_i$
D) $w_i\leftarrow r$
= A | Sai số TD nhân đặc trưng.
@@ TL 1.5 8
Cho Monte Carlo ($\gamma=1$): Episode 1: (S, a, T, +5). Episode 2: (S, a, U, −1), (U, b, T, +3). Episode 3: (S, a, U, −1), (U, b, T, +3). Tính $V(S)$ và $V(U)$. (Mỗi bộ: trạng thái, hành động, trạng thái kế, phần thưởng.)
---
Return: Ep1: $S$: $+5$. Ep2: $S$: $-1+3=2$; $U$: $+3$. Ep3: $S$: $2$; $U$: $3$.

$V(S)=\frac{5+2+2}3=3$; $V(U)=\frac{3+3}2=3$.
@@ TL 1.5 8
TD learning: $V(P)=1$, $V(Q)=3$, $V(R)=0$; $\gamma=0.5$, $\alpha=0.4$. Quan sát $(P,\text{go},Q,+2)$ rồi $(Q,\text{go},R,-1)$. Tính $V(P)$ và $V(Q)$ sau hai bước.
---
**TD(0):** $V(s)\leftarrow(1-\alpha)V(s)+\alpha[r+\gamma V(s')]$.

Bước 1: mẫu $=2+0.5\cdot3=3.5$; $V(P)=0.6\cdot1+0.4\cdot3.5=0.6+1.4=2.0$.

Bước 2: mẫu $=-1+0.5\cdot0=-1$; $V(Q)=0.6\cdot3+0.4\cdot(-1)=1.8-0.4=1.4$.

$V(P)=2.0$ (dùng $V(Q)=3$ trước khi $Q$ đổi), $V(Q)=1.4$.
@@ TL 1.5 10
Q-learning xấp xỉ cho game: $Q(s,a)=3.0f_A(s,a)-2.0f_B(s,a)$, $f_A(s,\text{LEFT})=0.5$, $f_B(s,\text{LEFT})=1.0$. Thực hiện LEFT, nhận $r=-100$, trò chơi kết thúc ($Q(s',\cdot)=0$), $\gamma=1$, $\alpha=0.01$. Viết công thức và tính $w_A$, $w_B$ mới.
---
$Q(s,\text{LEFT})=3.0\cdot0.5-2.0\cdot1.0=1.5-2.0=-0.5$. Sai số TD $=r+\gamma\max Q(s',\cdot)-Q=-100+0-(-0.5)=-99.5$.

$w_A\leftarrow3.0+0.01\cdot(-99.5)\cdot0.5=3.0-0.4975=2.5025$. $w_B\leftarrow-2.0+0.01\cdot(-99.5)\cdot1.0=-2.0-0.995=-2.995$. Cả hai giảm vì hành động dẫn tới điểm phạt rất lớn.
@@ TL 1.5 10
Thiết kế MLP cho **NAND** rồi dùng nó: chọn trọng số và bias từ tập $\{-2,-1.5,-1,-0.5,0,0.5,1,1.5,2\}$ cho một perceptron $\hat y=\Theta(w_1x_1+w_2x_2+b)$ ($\Theta(z)=1$ nếu $z\ge0$). Lập bảng kiểm tra. (Gợi ý: NAND $=$ NOT(AND).)
---
NAND cho $(0,0)\to1,(0,1)\to1,(1,0)\to1,(1,1)\to0$. Chọn $w_1=w_2=-1$, $b=1.5$.

| $x_1,x_2$ | $z=-x_1-x_2+1.5$ | $\hat y$ | NAND |
|---|---|---|---|
| 0,0 | 1.5 | 1 | 1 ✓ |
| 0,1 | 0.5 | 1 | 1 ✓ |
| 1,0 | 0.5 | 1 | 1 ✓ |
| 1,1 | $-0.5$ | 0 | 0 ✓ |

(Nhớ: AND dùng $w=(1,1)$, $b=-1.5$; đổi dấu tất cả tham số thì được NAND.)
