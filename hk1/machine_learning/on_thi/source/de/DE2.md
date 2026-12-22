@@ META
ĐỀ 02|Mã môn/lớp: CS2201.CH2026 (đề thi thử)|Đề thi thử theo bố cục đề thi cuối kỳ UIT
@@ MC
Từ vài điểm dữ liệu, nếu không có giả định (inductive bias) nào thì
A) vẽ được vô số hàm khác nhau đều khớp 100% dữ liệu
B) tìm ra được hàm thật duy nhất
C) sai số trên dữ liệu mới luôn bằng 0
D) bỏ được tập test
= A | Dữ liệu hữu hạn không đủ để chọn một hàm; cần giả định.
@@ MC
Mỗi tập bootstrap cỡ $n$ lớn thì tập out-of-bag chứa khoảng
A) $36.8\%$ dữ liệu
B) $63.2\%$ dữ liệu
C) $50\%$
D) $10\%$
= A | $(1-1/n)^n\to e^{-1}$.
@@ MC
$y=(1,2,3)$, $\hat y=(1,3,2)$. MSE bằng
A) $2/3$
B) $1$
C) $2$
D) $0$
= A | $(0+1+1)/3$.
@@ MC
Gradient của $f=w_1^2+3w_2^2$ tại $(1,1)$ là
A) $(2,6)$
B) $(1,3)$
C) $(2,3)$
D) $(6,2)$
= A | $(2w_1,6w_2)$.
@@ MC
MLE của $\mu$ cho dữ liệu Gauss $y=(2,4,6)$ là
A) $4$
B) $2$
C) $6$
D) $12$
= A | Trung bình mẫu.
@@ MC
Một biến chuẩn hóa $x^\top x=10$, $x^\top y=20$. Nghiệm Ridge $\lambda=10$ là
A) $1$
B) $2$
C) $0.5$
D) $20$
= A | $\frac{20}{10+10}$.
@@ MC
Train sai nhiều và test cũng sai nhiều. Nên
A) dùng mô hình phức tạp hơn (giảm bias)
B) thêm regularization
C) giảm số đặc trưng
D) dừng sớm
= A | Đó là underfit (bias cao).
@@ MC
BCE cho $y=1$ và $a=0.9$ bằng
A) $0.105$
B) $0.9$
C) $2.3$
D) $0$
= A | $-\ln0.9$.
@@ MC
Softmax regression với $d=4$ đặc trưng, $C=3$ lớp có số tham số
A) $15$
B) $12$
C) $7$
D) $16$
= A | $C(d+1)$.
@@ MC
$p=3$, $K=2$: số tham số hiệp phương sai của QDA và LDA lần lượt là
A) $12$ và $6$
B) $6$ và $12$
C) $6$ và $6$
D) $12$ và $12$
= A | $\frac{p(p+1)}2=6$.
@@ MC
Perceptron với $R=2$, lề $\gamma=0.5$ cập nhật tối đa
A) $16$ lần
B) $4$ lần
C) $8$ lần
D) $2$ lần
= A | $R^2/\gamma^2$.
@@ MC
Mạng sigmoid + BCE, $a=0.8$, $y=1$: $\delta=\partial L/\partial z$ ở tầng cuối là
A) $-0.2$
B) $0.2$
C) $0.8$
D) $-0.8$
= A | $a-y$.
@@ TL 1.5 9
Bias và variance là gì? Cho bảng sai số khi tăng bậc đa thức:

| Bậc | 1 | 3 | 9 |
|---|---|---|---|
| Sai số train | 0.20 | 0.05 | 0.00 |
| Sai số test | 0.22 | 0.07 | 0.40 |

a) Với mỗi bậc hãy chẩn đoán (underfit / vừa / overfit) và nêu bias, variance thấp hay cao.

b) Nêu hai cách khắc phục cho bậc 9 và một cách khắc phục cho bậc 1.
---
**Bias:** độ lệch hệ thống giữa mô hình trung bình và hàm thật (mô hình quá đơn giản). **Variance:** độ nhạy của mô hình với tập huấn luyện cụ thể (mô hình quá phức tạp). Sai số kỳ vọng $=\text{variance}+\text{bias}^2+\sigma^2$.

**a)** Bậc 1: train 0.20 và test 0.22 đều cao: **underfit**, bias cao, variance thấp. Bậc 3: train 0.05, test 0.07 đều thấp và gần nhau: **vừa tốt**. Bậc 9: train 0.00 nhưng test 0.40: **overfit**, bias thấp, variance cao.

**b)** Bậc 9: thêm dữ liệu; regularization (Ridge/Lasso); hoặc giảm bậc/giảm chiều. Bậc 1: dùng mô hình phức tạp hơn (tăng bậc, thêm đặc trưng).
@@ TL 1.5 8
Mô hình phân loại nhị phân cho xác suất lớp dương trên 8 mẫu:

| Mẫu | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Xác suất | 0.95 | 0.90 | 0.80 | 0.60 | 0.40 | 0.30 | 0.20 | 0.10 |
| Nhãn thật | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 |

a) Với ngưỡng $0.5$, xác định TP, FP, FN, TN rồi tính Precision, Recall, Accuracy.

b) Hạ ngưỡng xuống $0.35$: tính lại Precision và Recall và nhận xét.
---
**a)** Ngưỡng $0.5$: dự đoán dương cho mẫu 1–4. Mẫu 1, 2, 4 đúng $\Rightarrow$ TP $=3$; mẫu 3 sai $\Rightarrow$ FP $=1$. Dự đoán âm cho mẫu 5–8: mẫu 5, 7, 8 đúng $\Rightarrow$ TN $=3$; mẫu 6 (thật là 1) $\Rightarrow$ FN $=1$. Precision $=\frac{3}{3+1}=0.75$; Recall $=\frac3{3+1}=0.75$; Accuracy $=\frac{3+3}8=0.75$.

**b)** Ngưỡng $0.35$: dự đoán dương cho mẫu 1–5. TP $=3$ (1, 2, 4), FP $=2$ (3 và 5), FN $=1$ (mẫu 6). Precision $=\frac35=0.60$; Recall $=\frac34=0.75$. Hạ ngưỡng: Recall giữ nguyên (hoặc tăng), Precision giảm (nhận thêm dự đoán sai); nên chọn ngưỡng tùy bài toán bỏ sót hay báo nhầm tốn kém hơn.
@@ TL 1.5 12
Cho ba điểm $(1,2),(2,3),(3,5)$ và mô hình $y=w_0+w_1x$ (bình phương tối thiểu).

a) Điền các giá trị:

| $w_1$ | $w_0$ | $\hat y$ tại $x=4$ | MSE trên 3 điểm train |
|---|---|---|---|
| …A… | …B… | …C… | …D… |

b) Nêu công thức bạn dùng để tính $w_1$ và $w_0$.
---
**b)** $w_1=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}$ và $w_0=\bar y-w_1\bar x$.

$\bar x=2$, $\bar y=\frac{10}3$; $\sum(x-\bar x)(y-\bar y)=(-1)(-\frac43)+0\cdot(-\frac13)+1\cdot\frac53=3$; $\sum(x-\bar x)^2=2$.

**a)** $A=w_1=\frac32=1.5$; $B=w_0=\frac{10}3-1.5\cdot2=\frac13\approx0.333$; $C=\hat y(4)=\frac13+6=6.333$; $D$: dự đoán tại $x=1,2,3$ là $1.833,\ 3.333,\ 4.833$, phần dư $0.167,\ -0.333,\ 0.167$, MSE $=\frac{0.0278+0.1111+0.0278}3\approx0.0556$.
@@ TL 1.5 10
Perceptron với $w=(0,0)$ học trên hai điểm: $A=(1,2)$ nhãn $+1$ và $B=(2,-1)$ nhãn $-1$. Quy tắc: điểm $j$ bị sai khi $y_j(w\cdot x_j)\le0$, khi đó $w\leftarrow w+y_jx_j$.

a) Lần lượt xét $A,B,A,B,\dots$ cho đến khi dừng. Ghi lại $w$ sau mỗi lần cập nhật.

b) Vì sao thuật toán chắc chắn dừng với dữ liệu này? Phát biểu cận số lần cập nhật.
---
**a)** $w=(0,0)$, xét $A$: $y(w\cdot x)=0\le0$ sai $\Rightarrow w=(1,2)$. Xét $B$: $w\cdot B=2-2=0$, $y(w\cdot x)=0$ sai $\Rightarrow w=(1,2)-(2,-1)=(-1,3)$. Xét $A$: $y(w\cdot x)=-1+6=5>0$ đúng. Xét $B$: $w\cdot B=-2-3=-5$, $y(w\cdot x)=5>0$ đúng. **Dừng** với $w=(-1,3)$.

**b)** Hai điểm tách được tuyến tính có lề dương, và độ dài các điểm bị chặn ($R=\sqrt5$). Theo định lý hội tụ số lần cập nhật tối đa là $R^2/\gamma^2$ ($\gamma$ là lề); cận này không phụ thuộc số chiều hay số điểm.
@@ TL 1.0 6
Softmax regression: điểm số $z=(2,0,-1)$, lớp đúng là lớp thứ hai. Tính softmax $a$, cross-entropy $L$ và $\partial L/\partial z$.
---
$e^z=(7.389,\ 1,\ 0.368)$, tổng $8.757$; $a=(0.844,\ 0.114,\ 0.042)$ (tổng 1).

$y=(0,1,0)$ nên $L=-\ln a_2=-\ln0.114=2.17$ (mô hình sai và khá chắc nên phạt nặng).

$\partial L/\partial z=a-y=(0.844,\ -0.886,\ 0.042)$: GD sẽ tăng điểm lớp đúng (âm) và giảm điểm các lớp sai.
