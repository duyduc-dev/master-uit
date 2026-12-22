@@ META
ĐỀ 01|Mã môn/lớp: CS2201.CH2026 (đề thi thử)|Đề thi thử theo bố cục đề thi cuối kỳ UIT
@@ MC
Bài toán nào sau đây là học **có giám sát**?
A) Lọc thư rác từ các thư đã gắn nhãn "rác/không rác"
B) Chia khách hàng thành các nhóm giống nhau, không có nhãn
C) Nén dữ liệu 100 cột xuống 10 cột bằng PCA
D) Robot học đi nhờ phần thưởng
= A | A có nhãn nên là có giám sát; B phân cụm, C giảm chiều (không giám sát), D học tăng cường.
@@ MC
10-fold cross-validation trên 200 mẫu: mỗi lần khớp dùng bao nhiêu mẫu để train?
A) 180
B) 20
C) 190
D) 100
= A | Mỗi fold 20 mẫu; train trên 9 fold $=180$ mẫu.
@@ MC
Phương sai (chia $n$) của $\{1,2,3\}$ là
A) $2/3$
B) $1$
C) $2$
D) $1/3$
= A | $\bar x=2$, $(1+0+1)/3=2/3$.
@@ MC
Gradient Descent: $w_{t+1}=$
A) $w_t-\alpha\nabla L(w_t)$
B) $w_t+\alpha\nabla L(w_t)$
C) $\alpha\nabla L(w_t)$
D) $w_t/\nabla L(w_t)$
= A | Đi ngược chiều gradient để giảm loss.
@@ MC
Tung xu 12 lần được 3 ngửa. MLE của xác suất ngửa là
A) $0.25$
B) $0.5$
C) $3$
D) $0.75$
= A | $3/12$.
@@ MC
Khi $\lambda\to\infty$ trong Ridge regression, các trọng số
A) tiến về 0, mô hình gần phẳng (underfit)
B) tiến về vô cùng
C) giữ nguyên
D) bằng nghiệm OLS
= A | Phạt càng nặng, trọng số càng bị kéo về 0.
@@ MC
Sai số kỳ vọng với $\text{bias}^2=4$, $\text{variance}=2$, $\sigma^2=1$ là
A) $7$
B) $6$
C) $8$
D) $2$
= A | $4+2+1$.
@@ MC
Với $z=-2$ đạo hàm của ReLU bằng
A) $0$
B) $1$
C) $-2$
D) $0.25$
= A | Phía âm phẳng nên đạo hàm 0.
@@ MC
Logistic với $w=(1,-1)$, $b=0$, điểm $x=(2,2)$: $P(y=1\mid x)=$
A) $0.5$
B) $1$
C) $0$
D) $0.88$
= A | $z=2-2=0$, $\sigma(0)=0.5$.
@@ MC
Softmax của $z=(0,\ln2,0)$ là
A) $(0.25,0.5,0.25)$
B) $(1/3,1/3,1/3)$
C) $(0,1,0)$
D) $(0.2,0.6,0.2)$
= A | $e^z=(1,2,1)$, tổng 4.
@@ MC
Hai lớp Gauss cùng $\Sigma=I$, prior bằng nhau, $\mu_1=(0,0)$, $\mu_2=(3,3)$. Điểm $(1,1)$ thuộc
A) lớp 1
B) lớp 2
C) hòa
D) không xác định
= A | Tâm gần nhất: $d^2=2$ so với $8$.
@@ MC
Thành phần chính đầu của PCA giữ bao nhiêu phần trăm phương sai nếu trị riêng là $6$ và $2$?
A) $75\%$
B) $50\%$
C) $25\%$
D) $100\%$
= A | $6/(6+2)$.
@@ TL 1.5 9
Máy học là gì? Nêu định nghĩa của Mitchell và chỉ ra $T,P,E$ cho bài toán lọc thư rác. Phân biệt bài toán phân lớp và hồi quy. Trong các đồ án môn học (hoặc ứng dụng anh/chị biết), bài toán nào thú vị? Hãy phát biểu Input và Output của bài toán đó.
---
**Định nghĩa (Mitchell).** Một chương trình học từ kinh nghiệm $E$ đối với lớp tác vụ $T$ và độ đo $P$ nếu hiệu năng trên $T$ (đo bằng $P$) tăng khi có thêm $E$. Lọc thư rác: $T$ là phân loại thư; $P$ là tỉ lệ phân loại đúng; $E$ là tập thư đã gắn nhãn.

**Phân lớp và hồi quy.** Cả hai đều có giám sát. Phân lớp đoán *loại* (nhãn rời rạc, ví dụ rác/không rác); hồi quy đoán *con số* (ví dụ giá nhà).

**Bài toán thú vị (ví dụ).** *Dự đoán giá nhà.* Input: các đặc trưng của một căn nhà (diện tích, số phòng, vị trí). Output: một số thực là giá dự đoán. (Chấp nhận bài toán khác miễn nêu đúng Input/Output, ví dụ nhận dạng chữ số: Input ảnh $28\times28$, Output một trong 10 lớp.)
@@ TL 1.5 8
Cho kết quả phân loại 125 ảnh vào 3 lớp **Mèo**, **Chó**, **Thỏ**:

| Số lượng | Lớp thật (ground truth) | Mô hình dự đoán |
|---|---|---|
| 40 | Mèo | Mèo |
| 35 | Chó | Chó |
| 25 | Thỏ | Thỏ |
| 6 | Mèo | Chó |
| 4 | Mèo | Thỏ |
| 5 | Chó | Mèo |
| 2 | Chó | Thỏ |
| 3 | Thỏ | Mèo |
| 5 | Thỏ | Chó |

a) Lập ma trận nhầm lẫn (confusion matrix) và tính Accuracy.

b) Tính Precision và Recall cho từng lớp.

| | Mèo | Chó | Thỏ |
|---|---|---|---|
| Precision | | | |
| Recall | | | |
---
**a)** Hàng là lớp thật, cột là lớp dự đoán:

| | Mèo | Chó | Thỏ | Tổng hàng |
|---|---|---|---|---|
| **Mèo** | **40** | 6 | 4 | 50 |
| **Chó** | 5 | **35** | 2 | 42 |
| **Thỏ** | 3 | 5 | **25** | 33 |
| **Tổng cột** | 48 | 46 | 31 | 125 |

Accuracy $=\frac{40+35+25}{125}=\frac{100}{125}=0.80$.

**b)** Precision $=\frac{TP}{\text{tổng cột}}$ (trong số được dự đoán là lớp đó, đúng bao nhiêu); Recall $=\frac{TP}{\text{tổng hàng}}$ (trong số thật sự thuộc lớp đó, tìm được bao nhiêu).

| | Mèo | Chó | Thỏ |
|---|---|---|---|
| Precision | $40/48=0.833$ | $35/46=0.761$ | $25/31=0.806$ |
| Recall | $40/50=0.800$ | $35/42=0.833$ | $25/33=0.758$ |
@@ TL 1.5 10
Cho $f(x)=x^2-4x$ và Gradient Descent với hệ số học $\alpha=0.25$, khởi tạo $x_0=0$.

a) Điền các giá trị còn thiếu:

| $t$ | $x_t$ | $f'(x_t)$ | $x_{t+1}=x_t-\alpha f'(x_t)$ |
|---|---|---|---|
| 0 | 0 | …A… | …B… |
| 1 | …B… | …C… | …D… |
| 2 | …D… | −1 | …E… |

b) Nghiệm tối ưu $x^*$ là bao nhiêu? GD có hội tụ về $x^*$ không? Điều kiện của $\alpha$ để hội tụ là gì?
---
$f'(x)=2x-4$.

**a)** $A=f'(0)=-4$; $B=x_1=0-0.25(-4)=1$; $C=f'(1)=-2$; $D=x_2=1-0.25(-2)=1.5$; ($f'(1.5)=-1$ như đề cho); $E=x_3=1.5-0.25(-1)=1.75$.

**b)** $f'(x)=0\Rightarrow x^*=2$. Sai số $e_t=x_t-2$ thỏa $e_{t+1}=(1-2\alpha)e_t=0.5\,e_t$ nên $2-x_t=2,1,0.5,0.25,\dots\to0$: hội tụ. Điều kiện hội tụ: $|1-2\alpha|<1\iff0<\alpha<1$ ($\alpha=0.5$ cho đúng đáy sau 1 bước; $\alpha=1$ dao động).
@@ TL 1.5 8
Cho một mạng nơ-ron khai báo bằng Keras như sau:

```
model = Sequential([
    Dense(16, activation='relu', name='fc1', input_shape=(20,)),
    Dropout(0.5, name='dropout1'),
    Dense(8, activation='relu', name='fc2'),
    Dense(3, activation='softmax', name='output')
])
```
a) Trình bày cách tính số tham số của layer `fc2`.

b) Tính tổng số tham số của mạng.

c) Nếu dùng mạng này cho bài toán phân loại 2 lớp Chó/Mèo thì layer `output` có dạng như thế nào?
---
**Quy tắc.** Lớp Dense có $(\text{số đầu vào}+1)\times\text{số nơ-ron}$ tham số (trọng số cộng bias mỗi nơ-ron). Dropout không có tham số.

**a)** `fc2`: $(16+1)\times8=136$.

**b)** `fc1`: $(20+1)\times16=336$; `fc2`: $136$; `output`: $(8+1)\times3=27$. Tổng $=336+136+27=\mathbf{499}$.

**c)** `Dense(2, activation='softmax')` có $(8+1)\times2=18$ tham số; hoặc `Dense(1, activation='sigmoid')` có $9$ tham số, dùng binary cross-entropy.
@@ TL 1.0 6
Logistic regression với $w=(0,0)$, $b=0$, hệ số học $\alpha=0.5$. Một điểm dữ liệu $x=(2,-1)$ có nhãn $y=1$. Tính $a=\sigma(z)$, BCE, gradient theo $w$ và $b$, tham số sau một bước GD và $a$ mới.
---
$z=0$, $a=0.5$. $L=-\ln0.5=0.693$.

Gradient: $a-y=-0.5$; $\nabla_wL=(a-y)x=(-1,\ 0.5)$; $\partial_bL=-0.5$.

Cập nhật: $w=(0,0)-0.5(-1,0.5)=(0.5,\ -0.25)$; $b=0-0.5(-0.5)=0.25$.

$a$ mới: $z=0.5\cdot2+(-0.25)(-1)+0.25=1.5$; $a=\sigma(1.5)\approx0.818$: gần nhãn 1 hơn trước.
