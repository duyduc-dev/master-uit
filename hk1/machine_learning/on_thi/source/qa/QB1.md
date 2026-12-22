@@ I
**Đề bài:** tạo 3 bộ dữ liệu $D_1,D_2,D_3$; mỗi bộ 10 điểm train và 10 điểm test, $x\sim U[0,1]$, $y=\sin(1+x^2)+\varepsilon$ với $\varepsilon\sim N(0,\sigma=0.03)$. Khớp đa thức bậc 1–9, tính $E_{in}$ (train) và $\hat E_{out}$ (test), vẽ 9 hình nhỏ ghép trong một hình, rồi lặp với 100 và 1000 điểm để trả lời: *tăng cỡ tập train có giảm bias không? có giảm variance không?*

**Vì sao đề thiết kế vậy?** Ta biết trước hàm thật $f$ nên *đo được* bias và variance (ngoài đời không đo được). Nhiễu nhỏ ($\sigma^2=0.0009$) là **mức sàn**: không mô hình nào có sai số test thấp hơn. Bậc 9 với 10 điểm có 10 hệ số nên đi qua đúng mọi điểm ($E_{in}=0$): ví dụ overfitting kinh điển.
@@ H Hiểu đề và đoạn code
@@ MC Bài 8
Trong BT1, độ lệch chuẩn của nhiễu được đặt trong `np.random.normal(0, SIGMA, n)` với `SIGMA` bằng
A) $0.03$
B) $0.0009$
C) $0.3$
D) $0.03^2$ rồi lấy căn hai lần
= A | **Cẩn thận:** tham số thứ hai của numpy là *độ lệch chuẩn*, đúng như đề nhấn mạnh ($\sigma=0.03$). Nếu nhầm viết $0.0009$ thì nhiễu gần như bằng 0.
@@ MC Bài 8
Mức sàn của sai số test (không mô hình nào vượt qua) trong BT1 là
A) $\sigma^2=0.0009$
B) $\sigma=0.03$
C) $0$
D) $0.03/2$
= A | Nhiễu không thể dự đoán được nên $E_{out}\ge\sigma^2$.
@@ MC Bài 8
Đa thức bậc 9 cho $E_{in}=0$ trên 10 điểm vì
A) có 10 hệ số cho đúng 10 điểm nên nội suy chính xác (khớp cả nhiễu)
B) mô hình rất tốt
C) dữ liệu không có nhiễu
D) $E_{in}$ luôn bằng 0 ở bậc cao
= A | 10 phương trình, 10 ẩn luôn giải khớp tuyệt đối.
@@ MC Bài 8
`Polynomial.fit` thay vì `np.polyfit` giúp
A) ổn định số: nó đổi miền $x$ về $[-1,1]$ trước khi giải, tránh ma trận gần suy biến ở bậc cao
B) chạy nhanh gấp 10 lần
C) bỏ nhiễu
D) tạo ra dữ liệu
= A | Trên $[0,1]$, các cột $x^9,x^8,\dots$ rất giống nhau nên ma trận gần suy biến; kết quả dự đoán vẫn như nhau.
@@ MC Bài 8
Dòng code đặt `seed = MSHV` ngay sau khi import numpy nhằm
A) kết quả lặp lại được và mỗi học viên có số liệu riêng
B) làm chương trình nhanh hơn
C) giảm nhiễu
D) tăng bậc đa thức
= A | Seed cố định dãy số "ngẫu nhiên".
@@ H Kết quả với $n=10$
@@ MC Bài 8
Khi tăng bậc đa thức ($n=10$), $E_{in}$
A) luôn giảm (bằng 0 ở bậc 9)
B) luôn tăng
C) giảm rồi tăng
D) không đổi
= A | Lớp đa thức bậc cao chứa mọi đa thức bậc thấp (đặt hệ số bậc cao bằng 0), nên lỗi train không thể tăng.
@@ MC Bài 8
Khi tăng bậc ($n=10$), $\hat E_{out}$
A) giảm rồi tăng vọt (chữ U), thấp nhất ở bậc 2–3
B) luôn giảm
C) luôn bằng $E_{in}$
D) luôn bằng $\sigma^2$
= A | Bậc 9 đạt hàng nghìn (ví dụ $4022$ ở $D_3$).
@@ MC Bài 8
$\hat E_{out}$ ở bậc 9 rất lớn vì
A) đường cong vọt rất xa ở hai đầu $[0,1]$ (hiện tượng Runge), chỉ một điểm test rơi vào đó là MSE tăng hàng nghìn lần
B) lỗi code
C) nhiễu tăng
D) test quá lớn
= A | Ở giữa các điểm train "ghìm" đường cong; ở mép không có gì ghìm.
@@ MC Bài 8
Bậc tối ưu khác nhau giữa $D_1$ (bậc 3) và $D_2$ (bậc 2) vì
A) 10 điểm test cho ước lượng $E_{out}$ rất nhiễu
B) $D_2$ có nhiều dữ liệu hơn
C) $D_2$ không có nhiễu
D) lỗi lập trình
= A | Phương sai của $E_{test}$ là $s^2/a$ với $a=10$ là rất nhỏ.
@@ MC Bài 8
Hình 3 (ba đường $D_1,D_2,D_3$ chồng nhau) dùng để đọc
A) variance (ba đường xa nhau nghĩa là đổi tập train mô hình đổi hẳn) và bias (đường trung bình lệch khỏi $f$)
B) chỉ $E_{in}$
C) chỉ nhiễu
D) số tham số
= A | Mẹo: hình dung "đường trung bình" của ba đường.
@@ H Tăng cỡ mẫu và bias–variance
@@ MC Bài 8
Bias² của bậc 1 với $n=10,100,1000$ lần lượt xấp xỉ $8.13\times10^{-4}$, $8.05\times10^{-4}$, $8.05\times10^{-4}$. Điều này cho thấy
A) tăng cỡ mẫu không giảm bias (nếu giữ nguyên lớp mô hình)
B) tăng cỡ mẫu giảm bias mạnh
C) bias tăng
D) bias bằng 0
= A | Đường thẳng không thể thành $\sin(1+x^2)$ dù bao nhiêu dữ liệu: có thêm dữ liệu chỉ tìm được đường thẳng *tốt nhất* chính xác hơn.
@@ MC Bài 8
Variance của bậc 1 là $5.1\times10^{-4}$, $3.9\times10^{-5}$, $3.8\times10^{-6}$ ứng $n=10,100,1000$. Mỗi lần $n$ tăng 10 lần variance
A) giảm khoảng 10 lần (tỉ lệ $1/n$)
B) không đổi
C) tăng 10 lần
D) giảm 2 lần
= A | Nhiều điểm hơn thì nhiễu từng điểm bị "trung bình hóa".
@@ MC Bài 8
Với $n=1000$ và bậc $\ge3$, $E_{in}$ và $\hat E_{out}$ đều xấp xỉ
A) $0.0009$ (chỉ còn nhiễu)
B) $0$
C) $1$
D) $0.3$
= A | Bias và variance đều rất nhỏ nên chỉ còn $\sigma^2$.
@@ MC Bài 8
Câu chốt của BT1 là
A) thêm dữ liệu chữa được overfit (variance) nhưng không chữa được underfit (bias)
B) thêm dữ liệu chữa được underfit
C) thêm dữ liệu không có tác dụng
D) bậc cao luôn tốt nhất
= A | Underfit phải chữa bằng mô hình phức tạp hơn.
@@ MC Bài 8
Kiểm tra phân rã ở bậc 3, $n=1000$: $\text{bias}^2\approx6.4\times10^{-6}$, $\text{var}\approx3.7\times10^{-6}$, $\sigma^2=9\times10^{-4}$. Tổng xấp xỉ
A) $0.00091$
B) $0.0009$ trừ đi
C) $0.01$
D) $0.0001$
= A | $6.4\times10^{-6}+3.7\times10^{-6}+9\times10^{-4}\approx9.1\times10^{-4}$, khớp $\hat E_{out}$ đo được (0.00088–0.00098).
@@ MC Bài 8
Bias² bậc cao với $n=10$ ở bảng (cỡ $10^{10}$) cần hiểu là
A) không phải bias thật: variance quá lớn nên trung bình 2000 tập chưa hội tụ, dao động còn sót bị tính nhầm vào bias
B) bias thật rất lớn
C) lỗi toán
D) bias âm
= A | Về lý thuyết bậc càng cao bias càng nhỏ.
@@ TL Bài 8 2.0
Mô tả cách thực hiện thí nghiệm BT1 (dữ liệu, mô hình, độ đo) và vì sao dùng $\sigma=0.03$, bậc 1–9, 10 điểm.
---
**Dữ liệu:** với mỗi $D_k$ sinh 10 điểm train và 10 điểm test: $x\sim U[0,1]$, $y=\sin(1+x^2)+\varepsilon$, $\varepsilon\sim N(0,0.03)$; đặt seed $=$ MSHV. **Mô hình:** đa thức bậc 1–9 khớp bằng bình phương tối thiểu trên train. **Độ đo:** MSE; $E_{in}$ trên train, $\hat E_{out}$ trên test.

**Lý do chọn:** biết trước $f$ nên đo được bias/variance; nhiễu nhỏ ($\sigma^2=0.0009$) là mức sàn; bậc 9 có 10 hệ số bằng đúng số điểm nên $E_{in}=0$ (overfitting kinh điển); ba bộ dữ liệu để thấy variance (đổi tập thì mô hình đổi).
@@ TL Bài 8 2.0
Phân tích bảng kết quả $n=10$: $E_{in}$ và $\hat E_{out}$ thay đổi thế nào khi tăng bậc? Giải thích vì sao $\hat E_{out}$ bậc 9 rất lớn.
---
$E_{in}$ giảm đơn điệu (ví dụ $D_1$: $0.00223\to0.00000$) vì lớp bậc cao chứa lớp bậc thấp. $\hat E_{out}$ giảm rồi tăng vọt: thấp nhất ở bậc 3 ($D_1$: $0.0031$) hoặc bậc 2 ($D_2$: $0.0012$), rồi bậc 9 lên $3.51$, $21.93$, $4022.3$.

**Giải thích bậc 9:** đa thức uốn lượn để đi qua từng điểm train và vọt rất xa ở hai đầu $[0,1]$ (nơi ít điểm train "ghìm"); chỉ một điểm test rơi vào vùng đó là MSE tăng hàng nghìn lần. Vị trí bậc tốt nhất khác nhau giữa các bộ vì 10 điểm test cho ước lượng rất nhiễu.
@@ TL Bài 8 3.0
Nhận xét bias và variance theo bậc đa thức (1–2, 3–4, 5–9) khi $n=10$ và trả lời hai câu hỏi của đề dựa trên bảng bias²/variance (bậc 1: bias² $8.13\times10^{-4},8.05\times10^{-4},8.05\times10^{-4}$; variance $5.1\times10^{-4},3.9\times10^{-5},3.8\times10^{-6}$ cho $n=10,100,1000$).
---
**Theo bậc ($n=10$):** bậc 1–2: bias cao, variance thấp (underfit): ba đường gần nhau nhưng đều lệch khỏi $f$. Bậc 3–4: cân bằng tốt nhất. Bậc 5–9: bias thấp về lý thuyết nhưng variance rất cao (overfit): ba đường khác hẳn nhau.

**Câu 1: tăng cỡ train có giảm bias không?** **Không** (khi giữ lớp mô hình): bias² bậc 1 gần như đứng yên ($8.13\to8.05\to8.05\times10^{-4}$). Đường thẳng không thể biểu diễn $\sin(1+x^2)$; có thêm dữ liệu chỉ giúp tìm đường thẳng tốt nhất chính xác hơn. Muốn giảm bias phải tăng độ phức tạp mô hình.

**Câu 2: có giảm variance không?** **Có**: $5.1\times10^{-4}\to3.9\times10^{-5}\to3.8\times10^{-6}$, mỗi lần $n$ tăng 10 lần thì giảm khoảng 10 lần (tỉ lệ $1/n$); trên hình ba đường $D_1,D_2,D_3$ gần như trùng nhau khi $n=100,1000$.
@@ TL Bài 8 2.0
Bằng công thức phân rã sai số, giải thích vì sao với $n=1000$ và bậc $\ge3$ thì $E_{in}\approx\hat E_{out}\approx0.0009$. Dùng số: bậc 3, $\text{bias}^2=6.4\times10^{-6}$, $\text{var}=3.7\times10^{-6}$.
---
$\mathbb E[E_{out}]=\text{var}+\text{bias}^2+\sigma^2$. Với bậc 3, $n=1000$: $3.7\times10^{-6}+6.4\times10^{-6}+9\times10^{-4}\approx9.1\times10^{-4}$. Hai số đầu nhỏ hơn $\sigma^2$ cỡ 100 lần nên sai số chỉ còn nhiễu (mức sàn). Cũng vậy với $E_{in}$ vì mô hình gần như không overfit khi có 1000 điểm.
@@ TL Bài 8 2.0
Nêu cách đọc hình "9 hình nhỏ ghép trong một hình lớn" (ba đường màu $D_1,D_2,D_3$ và đường xám $f$) để nhận ra bias và variance.
---
Mỗi ô là một bậc đa thức; đường xám đậm là $f(x)=\sin(1+x^2)$; mỗi đường màu là mô hình học từ một bộ dữ liệu. **Variance:** ba đường càng xa nhau thì mô hình càng nhạy với tập train. **Bias:** hình dung "đường trung bình" của ba đường; trung bình đó lệch khỏi đường xám bao nhiêu là bias. Bậc 1: ba đường gần nhau nhưng cùng lệch kiểu giống nhau (bias). Bậc 9: ba đường khác hẳn nhau, chạy ra ngoài khung (variance). Khi $n=1000$, ba đường chồng khít: variance gần 0.
