@@ I
**Đề thi thử số 2** (do mình soạn; 90 phút, được dùng tài liệu). 16 câu trắc nghiệm và 5 câu tự luận, các số khác đề thử số 1. Nếu làm sai câu nào thì quay lại bài được ghi ở đầu câu.
@@ H Trắc nghiệm tổng hợp
@@ MC Bài 1
Khi **không có giả định (inductive bias)** nào, từ vài điểm dữ liệu ta có thể
A) vẽ vô số hàm khác nhau đều khớp 100% dữ liệu
B) tìm ra hàm thật duy nhất
C) luôn có sai số bằng 0 trên dữ liệu mới
D) bỏ được tập test
= A | Dữ liệu hữu hạn không đủ để chọn một hàm; cần giả định (dạng mô hình, siêu tham số, phân phối).
@@ MC Bài 3
Mỗi tập bootstrap cỡ $n$ lớn thì tập out-of-bag chứa khoảng
A) $36.8\%$ dữ liệu
B) $63.2\%$ dữ liệu
C) $50\%$ dữ liệu
D) $10\%$ dữ liệu
= A | Xác suất một mẫu không được chọn là $(1-1/n)^n\to e^{-1}\approx0.368$.
@@ MC Bài 4
Giá trị thực $y=(1,2,3)$, dự đoán $\hat y=(1,3,2)$. MSE bằng
A) $2/3$
B) $1$
C) $2$
D) $0$
= A | Sai số $(0,-1,1)$; bình phương $(0,1,1)$; trung bình $2/3$.
@@ MC Bài 5
Gradient của $f(w_1,w_2)=w_1^2+3w_2^2$ tại $(1,1)$ là
A) $(2,6)$
B) $(1,3)$
C) $(2,3)$
D) $(6,2)$
= A | $\nabla f=(2w_1,6w_2)$.
@@ MC Bài 6
Dữ liệu Gauss $y=(2,4,6)$. MLE của $\mu$ là
A) $4$
B) $2$
C) $6$
D) $12$
= A | $\hat\mu=\bar y$.
@@ MC Bài 7
Với một biến chuẩn hóa $x^\top x=10$, $x^\top y=20$ nghiệm Ridge $w=\frac{x^\top y}{x^\top x+\lambda}$ khi $\lambda=10$ bằng
A) $1$
B) $2$
C) $0.5$
D) $20$
= A | $\frac{20}{10+10}=1$ (OLS khi $\lambda=0$ là $2$).
@@ MC Bài 8
Train sai nhiều và test cũng sai nhiều, nên làm
A) dùng mô hình phức tạp hơn/ thêm đặc trưng (giảm bias)
B) thêm regularization
C) giảm số đặc trưng
D) dừng sớm
= A | Đó là bias cao (underfit). Variance cao (train tốt, test tệ) mới chữa bằng B, C, D hoặc thêm dữ liệu.
@@ MC Bài 9
Bước Adam đầu tiên ($t=1$, sau hiệu chỉnh chệch) xấp xỉ
A) $\gamma\,\mathrm{sign}(g)$
B) $\gamma g^2$
C) $0$
D) $\gamma/g$
= A | $\hat m_1=g$, $\hat s_1=g^2$ nên $\frac{\hat m}{\sqrt{\hat s}}=\frac g{|g|}=\mathrm{sign}(g)$.
@@ MC Bài 10
Một điểm có nhãn $y=1$, mô hình cho $a=0.9$. BCE bằng
A) $0.105$
B) $0.9$
C) $2.3$
D) $0$
= A | $-\ln0.9=0.105$.
@@ MC Bài 11
Softmax regression với $d=4$ đặc trưng và $C=3$ lớp có số tham số
A) $15$
B) $12$
C) $7$
D) $16$
= A | $C(d+1)=3\cdot5$.
@@ MC Bài 12
Priors $\pi_A=0.6$, $\pi_B=0.4$; likelihood tại $x$: $f_A(x)=0.2$, $f_B(x)=0.5$. Bộ phân lớp Bayes chọn
A) lớp B ($0.4\cdot0.5=0.20>0.6\cdot0.2=0.12$)
B) lớp A
C) hòa
D) không xác định
= A | So tích $f_k\pi_k$.
@@ MC Bài 13
$p=3$ đặc trưng, $K=2$ lớp. Số tham số hiệp phương sai của QDA và LDA lần lượt là
A) $12$ và $6$
B) $6$ và $12$
C) $6$ và $6$
D) $12$ và $12$
= A | $\frac{p(p+1)}2=6$; QDA $K\cdot6=12$, LDA $6$.
@@ MC Bài 14
Perceptron với $R=2$, lề $\gamma=0.5$ cập nhật tối đa
A) $16$ lần
B) $4$ lần
C) $8$ lần
D) $2$ lần
= A | $R^2/\gamma^2=4/0.25$.
@@ MC Bài 15
Số nơ-ron ẩn *tối thiểu* để mạng XOR hai biến (kiến trúc thường, không đường nối tắt) là
A) $2$
B) $1$
C) $3$
D) $4$
= A | Mỗi nơ-ron ẩn cho một đường thẳng; XOR cần hai đường (dải giữa) rồi AND ở đầu ra.
@@ MC Bài 16
Mạng sigmoid + BCE, đầu ra $a=0.8$, $y=1$. $\delta=\frac{\partial L}{\partial z}$ ở tầng cuối bằng
A) $-0.2$
B) $0.2$
C) $0.8$
D) $-0.8$
= A | $\delta=a-y=0.8-1$.
@@ MC Bài 17
$S=\begin{bmatrix}3&1\\1&3\end{bmatrix}$ có trị riêng $4$ và $2$. Tỉ lệ phương sai thành phần chính thứ nhất giữ là
A) $2/3$
B) $1/2$
C) $4/3$
D) $1/3$
= A | $\frac4{4+2}=\frac23\approx66.7\%$.
@@ TL Bài 3 2.0
Chọn $\lambda\in\{0.1,1,10\}$ cho Ridge bằng 5-fold CV trên 100 mẫu. (a) Số lần khớp, kích thước train/đánh giá mỗi lần. (b) Lỗi các fold: $\lambda=0.1$: $(0.30,0.28,0.32,0.31,0.29)$; $\lambda=1$: $(0.20,0.22,0.19,0.21,0.18)$; $\lambda=10$: $(0.25,0.27,0.26,0.24,0.28)$. Chọn $\lambda$. (c) Bước cuối.
---
**(a)** 5 fold, mỗi fold 20 mẫu; mỗi $\lambda$ khớp 5 lần: tổng $3\times5=15$ lần; mỗi lần train trên $80$ mẫu, đánh giá trên $20$.

**(b)** Trung bình: $\lambda=0.1$: $\frac{1.50}5=0.30$; $\lambda=1$: $\frac{1.00}5=0.20$; $\lambda=10$: $\frac{1.30}5=0.26$. Chọn $\lambda=1$ (lỗi CV nhỏ nhất).

**(c)** Khớp lại Ridge với $\lambda=1$ trên toàn bộ 100 mẫu train; báo cáo hiệu năng bằng tập test riêng chưa đụng tới (CV chỉ dùng để chọn $\lambda$).
@@ TL Bài 7,8 2.0
Một biến chuẩn hóa có $x^\top x=10$, $x^\top y=20$. (a) Tính nghiệm Ridge với $\lambda=0$, $10$, $\infty$. (b) Giải thích ảnh hưởng của $\lambda$ lên bias và variance.
---
**(a)** $w=\frac{20}{10+\lambda}$: $\lambda=0\to2$ (OLS); $\lambda=10\to1$; $\lambda\to\infty\to0$.

**(b)** $\lambda$ nhỏ: mô hình linh hoạt, bias thấp nhưng variance cao (dễ overfit). $\lambda$ lớn: trọng số bị kéo về 0, variance thấp nhưng bias cao (underfit). $\lambda$ là "núm vặn" giữa bias và variance; chọn bằng validation hoặc cross-validation. Cũng có thể nêu: phạt làm trọng số nhỏ lại nên đường cong ít uốn lượn hơn.
@@ TL Bài 11 3.0
Softmax regression: $W=\begin{bmatrix}1&0\\0&1\\-1&0\end{bmatrix}$, $b=0$, $x=(2,1)$, lớp đúng là lớp thứ ba. Tính $z$, $a$, cross-entropy, $\partial L/\partial W$ và nhận xét.
---
$z=Wx=(2,1,-2)$. $e^z=(7.389,2.718,0.135)$, tổng $10.242$. $a=(0.7214,0.2654,0.0132)$.

$y=(0,0,1)$ nên $L=-\ln a_3=-\ln0.0132=4.33$ (mô hình rất sai và rất chắc nên phạt nặng).

$a-y=(0.7214,0.2654,-0.9868)$; $\partial L/\partial W=(a-y)x^\top=\begin{bmatrix}1.443&0.721\\0.531&0.265\\-1.974&-0.987\end{bmatrix}$ (mỗi hàng là $(a-y)_k\cdot(2,1)$).

**Nhận xét:** hàng 3 (lớp đúng) có gradient âm lớn nên $w_3$ sẽ tăng nhiều; hàng 1 (lớp bị dự đoán chắc nhất nhưng sai) có gradient dương lớn nên $w_1$ giảm.
@@ TL Bài 15 2.0
Cổng "ít nhất 2 trong 3 đầu vào bằng 1": (a) thiết kế một perceptron. (b) Tính parity (XOR) của 3 biến bằng mạng một tầng ẩn và mạng sâu: đếm số nơ-ron. Nhận xét.
---
**(a)** Trọng số $(1,1,1)$, ngưỡng $2$: bắn khi tổng $\ge2$ (cổng đa số).

**(b)** Một tầng ẩn: $2^{N-1}+1=2^2+1=5$ nơ-ron (4 ẩn cho 4 tổ hợp lẻ + 1 đầu ra). Mạng sâu: $3(N-1)=6$ nơ-ron. Với $N=3$ nhỏ, mạng một tầng ẩn thậm chí ít hơn. **Nhận xét:** lợi thế của mạng sâu chỉ lộ ra khi $N$ lớn (ví dụ $N=20$: $524\,289$ so với $57$), vì $2^{N-1}$ tăng theo hàm mũ còn $3(N-1)$ tăng tuyến tính.
@@ TL Bài 12,13 2.0
Lọc thư rác bằng Naive Bayes: $P(\text{spam})=0.4$. $P(\text{"free"}\mid\text{spam})=0.5$, $P(\text{"free"}\mid\text{ham})=0.1$; $P(\text{"meeting"}\mid\text{spam})=0.1$, $P(\text{"meeting"}\mid\text{ham})=0.4$. Phân loại thư chứa cả hai từ và tính xác suất spam.
---
**Giả định ngây thơ:** biết lớp rồi thì các từ độc lập.

Spam: $0.4\times0.5\times0.1=0.02$. Ham: $0.6\times0.1\times0.4=0.024$. $0.024>0.02$ nên **ham (không phải spam)**.

Xác suất spam $=\frac{0.02}{0.02+0.024}=\frac{0.02}{0.044}\approx0.455$. Từ "free" kéo về spam, từ "meeting" kéo về ham; ở đây hai tác động gần cân bằng và prior của ham (0.6) nghiêng về ham.
