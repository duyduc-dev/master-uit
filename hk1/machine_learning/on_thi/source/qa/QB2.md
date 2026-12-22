@@ I
**Đề bài:** so sánh ba thuật toán phân lớp **Gaussian Naive Bayes (GNB)**, **LDA**, **QDA** trên dữ liệu 3 lớp, mỗi lớp là một Gauss 2 chiều. Dữ liệu phụ thuộc hai chữ số cuối $AB$ của mã số học viên (chữ số 0 thì cộng 1): $\Sigma_2=\mathrm{diag}(A,B)$; seed train $=AB$, seed test $=BA$. Với MSHV 26848039 thì $A=3$, $B=9$, seed train 39, seed test 93.

**Ý chính:** cả ba đều là mô hình xác suất giả định mỗi lớp là Gauss; chúng chỉ khác nhau ở **giả định về ma trận hiệp phương sai $\Sigma$**: QDA mỗi lớp một $\Sigma_c$ đầy đủ; LDA mọi lớp *chung* một $\Sigma$; GNB mỗi lớp một $\Sigma_c$ *đường chéo* (các đặc trưng độc lập). Khác biệt nhỏ đó quyết định hình dạng biên (cong hay thẳng) và số tham số.
@@ H Đọc đề, dữ liệu, cách đặt tham số
@@ MC Bài 13
Với MSHV 26848039, $AB=$
A) $39$ và $\Sigma_2=\mathrm{diag}(3,9)$
B) $26$ và $\Sigma_2=\mathrm{diag}(2,6)$
C) $93$ và $\Sigma_2=\mathrm{diag}(9,3)$
D) $39$ và $\Sigma_2=\mathrm{diag}(9,3)$
= A | Hai chữ số cuối là 3 và 9; $A=3$, $B=9$; seed train là $AB=39$, seed test là $BA=93$.
@@ MC Bài 13
Nếu hai chữ số cuối MSHV là "05" thì $A$ và $B$ dùng là
A) $A=1$ (vì $0$ cộng 1) và $B=5$
B) $A=0$ và $B=5$
C) $A=5$ và $B=0$
D) $A=1$ và $B=0$
= A | Quy tắc đề: chữ số nào bằng 0 thì cộng thêm 1.
@@ MC Bài 13
Dữ liệu train có 30 điểm mỗi lớp (seed 39) và test có
A) 100 điểm mỗi lớp (seed 93)
B) 30 điểm mỗi lớp
C) 10 điểm mỗi lớp
D) 1000 điểm mỗi lớp
= A | Test 300 điểm tổng cộng.
@@ MC Bài 13
Lớp 2 (xanh lá) có $\Sigma=\begin{bmatrix}3&0\\0&9\end{bmatrix}$ nên ellipse của nó
A) đứng (không nghiêng, dài theo $x_2$) và $\rho=0$
B) nghiêng mạnh
C) là hình tròn
D) là một điểm
= A | $\mathrm{Var}(x_2)=9>\mathrm{Var}(x_1)=3$ nên cao hơn rộng; hiệp phương sai 0 nên không nghiêng.
@@ MC Bài 13
Lớp đỏ có $\Sigma=\begin{bmatrix}4&-3\\-3&3\end{bmatrix}$. Hệ số tương quan xấp xỉ
A) $-0.87$
B) $0.87$
C) $-0.35$
D) $0$
= A | $\rho=\frac{-3}{\sqrt{4\cdot3}}=\frac{-3}{3.46}=-0.87$: ellipse dẹt, nghiêng mạnh.
@@ H Lý thuyết của ba mô hình
@@ MC Bài 13
Ba mô hình khác nhau chủ yếu ở
A) giả định về ma trận hiệp phương sai $\Sigma$
B) loại hàm kích hoạt
C) hệ số học
D) số tầng
= A | QDA riêng đầy đủ; LDA chung; GNB riêng đường chéo.
@@ MC Bài 13
Với $D=2$ chiều và $C=3$ lớp, số tham số của $\Sigma$ của QDA, LDA, GNB lần lượt là
A) $9,\ 3,\ 6$
B) $3,\ 9,\ 6$
C) $6,\ 3,\ 9$
D) $3,\ 6,\ 9$
= A | QDA $C\cdot\frac{D(D+1)}2=9$; LDA $\frac{D(D+1)}2=3$; GNB $C\cdot D=6$.
@@ MC Bài 13
LDA cho biên tuyến tính vì
A) số hạng bậc hai $-\frac12x^\top\Sigma^{-1}x$ giống nhau ở mọi lớp nên triệt tiêu khi so sánh $\delta_c=\delta_k$
B) nó chỉ dùng một đặc trưng
C) nó không dùng $\Sigma$
D) nó có hai lớp
= A | Phần còn lại tuyến tính theo $x$.
@@ MC Bài 13
Naive Bayes "naive" ở chỗ
A) giả định các đặc trưng độc lập có điều kiện khi biết lớp (tương đương $\Sigma_c$ đường chéo)
B) giả định các lớp độc lập
C) không có prior
D) dùng ít dữ liệu
= A | Mật độ là tích các mật độ một chiều.
@@ MC Bài 13
Trong BT2, ba hàm `estimate_*` (mean/covariance) của file mẫu chủ yếu dùng để
A) vẽ các ellipse; việc phân lớp và biên do sklearn (`LDA()`, `GaussianNB()`, `QDA()`) làm
B) phân lớp
C) vẽ biên quyết định
D) tính accuracy
= A | `fit_and_plot` fit bằng sklearn, tính accuracy trên test, dự đoán trên lưới $200\times200$.
@@ MC Bài 13
Naive Bayes ước lượng hiệp phương sai lớp bằng
A) `np.diag(np.var(Xc, axis=0))` (chỉ giữ phương sai)
B) `np.cov(Xc, rowvar=False)`
C) ma trận đơn vị
D) ma trận 0
= A | QDA dùng `np.cov(Xc, rowvar=False)` (đầy đủ, `rowvar=False` vì mỗi cột là một biến).
@@ H Kết quả và nhận xét
@@ MC Bài 13
Test accuracy (seed 93) của LDA, GNB, QDA lần lượt là $89.67\%$, $89.67\%$, $89.33\%$. QDA thấp hơn $0.34$ điểm phần trăm nghĩa là
A) chỉ khác 1 điểm trong 300 điểm test, nằm trong dao động ngẫu nhiên, không đủ kết luận QDA kém
B) QDA luôn kém
C) QDA sai hoàn toàn
D) LDA luôn tốt nhất
= A | $0.34\%\times300\approx1$ điểm.
@@ MC Bài 13
Lặp 300 tập train khác nhau (seed 0–299) cho trung bình accuracy: LDA $87.7\%$, GNB $88.6\%$, QDA $90.2\%$. Kết luận là
A) QDA tốt và ổn định nhất vì dữ liệu thật sự có $\Sigma$ khác nhau
B) LDA tốt nhất
C) cả ba bằng nhau
D) GNB tốt nhất
= A | QDA có độ lệch chuẩn thấp nhất ($0.62\%$) và hơn LDA ở $99.7\%$ số lần.
@@ MC Bài 13
Hình boxplot có "vòng tròn rỗng" thấp bất thường ở QDA là
A) ngoại lai: các lần có tập train "xui" (30 điểm/lớp ước lượng 9 tham số hiệp phương sai nên dễ lệch)
B) lỗi vẽ
C) trung vị
D) tứ phân vị
= A | Cái giá về variance của mô hình linh hoạt.
@@ MC Bài 13
Hàm `estimate_mvn_tied` của file mẫu cho LDA dùng `np.cov` trên toàn bộ dữ liệu nên
A) ellipse của LDA to hơn thực tế (có thêm khoảng cách giữa các tâm lớp); biên và accuracy không bị ảnh hưởng
B) accuracy sai
C) biên sai
D) không chạy được
= A | $\Sigma$ chung đúng là pooled covariance $\frac1{N-C}\sum_c\sum_{i\in c}(x_i-\hat\mu_c)(x_i-\hat\mu_c)^\top$.
@@ MC Bài 13
Chiều ngược lại: khi số chiều rất lớn so với số mẫu (ví dụ $D=1000$, vài chục mẫu/lớp) nên chọn
A) LDA hoặc Naive Bayes vì QDA cần $\approx CD^2/2$ tham số và $\Sigma_c$ có thể không khả nghịch
B) QDA
C) mạng 100 tầng
D) không dùng mô hình nào
= A | Dù giả định "sai", ít tham số thì ổn định hơn.
@@ TL Bài 13 2.0
Điền code ước lượng $\mu$ và $\Sigma$ cho Naive Bayes và QDA, giải thích từng dòng và tại sao khác nhau.
---
```
Xc = X[Y == c]                         # lấy các mẫu của lớp c
mu_c = np.mean(Xc, axis=0)             # trung bình từng cột trong lớp
Sigma_nb  = np.diag(np.var(Xc, axis=0))        # Naive Bayes: chỉ giữ phương sai
Sigma_qda = np.cov(Xc, rowvar=False)           # QDA: cả hiệp phương sai
```
**Giải thích:** Naive Bayes giả định đặc trưng độc lập có điều kiện nên hiệp phương sai giữa $x_1,x_2$ bằng 0 và chỉ cần phương sai từng cột (ma trận đường chéo). QDA cho mỗi lớp một $\Sigma_c$ tùy ý, gồm cả phần tương quan ngoài đường chéo; `rowvar=False` vì mỗi cột là một biến.
@@ TL Bài 13 2.0
Vì sao QDA không đứng đầu với seed của đề nhưng lại tốt nhất khi lặp nhiều lần? Mô tả kiểm tra độ ổn định và kết luận.
---
Tập test chỉ 300 điểm: chênh $89.67\%$ so $89.33\%$ là 1 điểm, nằm trong dao động ngẫu nhiên. Một lần đo accuracy có phương sai.

**Kiểm tra:** lặp 300 tập train khác nhau (seed 0–299, mỗi lần 30 điểm/lớp), đánh giá trên tập test lớn (20000 điểm/lớp) để ước lượng chính xác. Kết quả trung bình: QDA $90.2\%$ (độ lệch chuẩn $0.62\%$), GNB $88.6\%$ ($0.90\%$), LDA $87.7\%$ ($0.96\%$); QDA hơn LDA $99.7\%$ số lần, hơn GNB $99.0\%$ số lần. Kết luận: QDA tốt nhất vì dữ liệu thật sự có ba $\Sigma$ khác nhau; áp dụng ý Bài 3 (một lần chia cho ước lượng nhiễu, nên lặp lại).
@@ TL Bài 13 2.5
So sánh LDA, GNB, QDA trên hình biên quyết định: nêu cách đọc 4 lớp thông tin (màu nền, đường đen, ellipse, điểm) và nhận xét từng mô hình.
---
**Cách đọc:** màu nền nhạt là lớp mà mô hình dự đoán tại mỗi điểm lưới; đường đen là biên quyết định; ellipse là Gauss mà mô hình *ước lượng* cho mỗi lớp (so với hình thật); điểm là dữ liệu train (điểm nằm trên nền khác màu là bị phân sai).

**LDA:** ba biên là đoạn thẳng; ép chung một $\Sigma$ nên mọi ellipse cùng hình dạng, không "thấy" lớp đỏ dẹt, nghiêng; vùng giữa xanh dương và đỏ chưa tốt. **GNB:** biên cong nhẹ; ellipse có trục song song trục tọa độ: khớp lớp xanh lá (vốn đường chéo) nhưng làm lớp đỏ "tròn" ra, mất hướng nghiêng $\rho\approx-0.87$. **QDA:** ellipse bám sát hình dạng thật của cả ba lớp, biên cong ôm lấy lớp đỏ hẹp. Vùng xanh dương lạ ở góc xa của QDA là đặc trưng của biên bậc hai ở nơi không có dữ liệu, không ảnh hưởng accuracy.
@@ TL Bài 13 1.5
Chứng minh biên của LDA là tuyến tính và đếm số tham số của ba mô hình với $D$ chiều, $C$ lớp (kể cả trung bình và prior).
---
$\delta_c(x)=-\frac12\ln|\Sigma_c|-\frac12(x-\mu_c)^\top\Sigma_c^{-1}(x-\mu_c)+\ln\pi_c$. Nếu $\Sigma_c=\Sigma$ thì khai triển có $-\frac12x^\top\Sigma^{-1}x$ giống nhau ở mọi lớp, triệt tiêu khi so $\delta_c=\delta_k$; còn $\delta_c(x)=x^\top\Sigma^{-1}\mu_c-\frac12\mu_c^\top\Sigma^{-1}\mu_c+\ln\pi_c$ tuyến tính theo $x$, nên biên là siêu phẳng.

Tham số: trung bình $C\cdot D$ và prior $C-1$ cho cả ba; hiệp phương sai: QDA $C\cdot\frac{D(D+1)}2$, LDA $\frac{D(D+1)}2$, GNB $C\cdot D$. Với $D=2$, $C=3$: $9,3,6$.
