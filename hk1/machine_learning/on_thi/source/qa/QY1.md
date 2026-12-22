@@ I
Có 12 ảnh chụp các trang 1–5 và 7–13. Thiếu trang 6 (câu 17–18) và trang 14. Có đủ dữ kiện để giải **38/40 câu**. Câu 16 được suy luận từ đồ thị trang 5.

Trang đầu ghi 35 câu trắc nghiệm, nhưng ô trả lời chỉ tô đen 4 câu tự luận (35, 36, 39, 40). Bản giải giữ số câu trên ảnh, không suy ra thang điểm mới. Câu 25–26 được đánh lại A–D theo thứ tự hai cột. Bài 18–19 là phần bổ sung riêng trong thư mục cau_hoi.
@@ H Phần 1. PCA (câu 1–4)
@@ MC Bài 17 #1
Mục tiêu chính của Principal Component Analysis (PCA) là gì?
A) Giảm phương sai dữ liệu để nén dữ liệu tốt hơn.
B) Tăng số chiều dữ liệu để giải quyết bài toán phân loại tốt hơn.
C) Giảm chiều dữ liệu trong khi giữ lại phương sai tối đa.
D) Phân cụm các điểm dữ liệu thành các nhóm chính nổi trội nhất.
= C | PCA chọn không gian con có số chiều cho trước để phương sai của dữ liệu chiếu lên đó lớn nhất. Tương đương, sai số tái tạo bình phương sau phép chiếu trực giao là nhỏ nhất.
@@ MC Bài 17 #2
Trong PCA, thành phần chính đầu tiên (PC1) là gì?
A) Vector vuông góc với dữ liệu.
B) Vector trùng với trục hoành.
C) Vector trùng với trục tung.
D) Vector hướng theo phương có phương sai lớn nhất của dữ liệu.
E) Vector hướng theo phương có phương sai lớn nhỏ của dữ liệu.
F) Vector hướng theo phương có số chiều lớn nhất.
G) Vector hướng theo phương có số chiều nhỏ nhất.
= D | PC1 là **hướng mà dữ liệu trải dài nhất** (vector riêng của ma trận hiệp phương sai ứng với trị riêng lớn nhất). Nó không phải trục hoành/tung cố định (B, C), cũng không liên quan "số chiều" (F, G); E nói phương sai *nhỏ*, ngược lại.
@@ MC Bài 17 #3
Trong PCA, số lượng tối đa thành phần chính có thể trích xuất từ dữ liệu có kích thước $n\times d$ là:
A) $n$
B) $d$
C) $\min(n,d)$
D) $\max(n,d)$
= C | C theo quy ước đếm số thành phần trả về bởi SVD rút gọn, kể cả trị kỳ dị bằng 0. Nếu chỉ tính thành phần có phương sai dương, sau khi trừ trung bình, tổng các hàng bằng 0 nên hạng tối đa là $\min(n-1,d)$. Chẳng hạn 2 mẫu khác nhau chỉ cho 1 hướng có phương sai dương.
@@ MC Bài 17 #4
PCA yêu cầu điều kiện gì với các thành phần chính?
A) Phụ thuộc tuyến tính
B) Trực giao (orthogonal) với nhau.
C) Tối thiểu hóa khoảng cách Euclidean.
D) Tối đa hóa khoảng cách Euclidean.
= B | Các thành phần chính **vuông góc** (trực giao) với nhau: thành phần sau lấy phần phương sai *còn lại*, không lặp lại thành phần trước. Nếu phụ thuộc tuyến tính (A) thì hai thành phần mang cùng thông tin.
@@ H Phần 2. Hồi quy tuyến tính và đa thức (câu 5–10)
@@ MC Bài 4,7 #5
Cho $X$ là ma trận thiết kế với mỗi hàng là vector đặc trưng đầu vào của mỗi điểm dữ liệu, $y$ là vector các giá trị đích. Xét mô hình hồi quy tuyến tính vector tham số $\theta$ và hàm mất mát $J(\theta)=\frac1{2n}\|X\theta-y\|^2$. Vector tham số tối ưu $\theta^*$ là:
A) $\theta^*=Xy$
B) $\theta^*=(XX^T)^{-1}X^Ty$
C) $\theta^*=(X^TX)^{-1}X^Ty$
D) $\theta^*=X^Ty$
= C | Khi $X$ có hạng cột đầy đủ, dùng phương trình chuẩn. Nếu không, có thể chọn nghiệm $X^+y$ bằng nghịch đảo giả. Khi khả nghịch, ta có $\nabla J=\frac1nX^\top(X\theta-y)=0\Rightarrow X^\top X\theta=X^\top y\Rightarrow\theta^*=(X^\top X)^{-1}X^\top y$. Kiểm tra cỡ ma trận: $X$ là $n\times d$ nên $X^\top X$ là $d\times d$ (khớp cỡ $\theta$). B sai vì $XX^\top$ là $n\times n$.
@@ MC Bài 4,7 #6
Ma trận các đạo hàm bậc 2 (Hessian) của hàm mất mát trên là?
A) $\nabla^2J=X^TX/n$
B) $\nabla^2J=XX^T/n$
C) $\nabla^2J=I$
D) $\nabla^2J=X^TX$
= A | Đạo hàm của $\frac1n X^\top(X\theta-y)$ theo $\theta$ là $X^\top X/n$. Với mọi $u$, dạng toàn phương tương ứng bằng $\|Xu\|^2/n\ge0$. Hàm lồi, có nghiệm duy nhất nếu các cột của $X$ độc lập.
@@ MC Bài 7 #7
Nếu hồi quy tuyến tính (linear regression) cho kết quả kém, bước cải tiến hợp lý là:
A) Giảm số chiều dữ liệu.
B) Thêm đặc trưng đa thức (như $x^2,x^3,\dots$) rồi chuyển sang hồi quy đa thức (polynomial regression).
C) Tăng hệ số học (learning rate).
D) Giảm hệ số học (learning rate).
= B | Nếu đường thẳng đã khớp tốt nhất có thể nhưng vẫn bỏ sót độ cong của dữ liệu, thêm đặc trưng đa thức giúp giảm thiếu khớp. Chọn bậc bằng validation. Nếu quá trình tối ưu chưa hội tụ thì cần kiểm tra hệ số học trước.
@@ MC Bài 7 #8
Điểm khác biệt chính giữa hồi quy tuyến tính và hồi quy đa thức là:
A) Hồi quy đa thức có biểu diễn phi tuyến (non-linear) theo đầu vào, nhưng tuyến tính (linear) theo tham số mô hình.
B) Hồi quy đa thức có biểu diễn phi tuyến (non-linear) theo tham số mô hình, nhưng tuyến tính (linear) theo đầu vào.
C) Hồi quy tuyến tính không có tham số mô hình.
D) Hồi quy tuyến tính sử dụng hàm mất mát bình phương còn hồi quy đa thức sử dụng hàm mất mát cross-entropy.
= A | Đa thức $w_0+w_1x+w_2x^2$ **cong theo $x$** nhưng chỉ cộng các số hạng nhân tham số $w$, nên **tuyến tính theo $w$**. Vì thế vẫn dùng bình phương tối thiểu (D sai) và vẫn có tham số (C sai). B nói ngược.
@@ MC Bài 7 #9
Gọi $\phi(x)=[1,x,x^2,\dots,x^m]^T\in\mathbb R^{m+1}$ là vector đặc trưng của đa thức bậc $m$ ứng với mỗi giá trị đầu vào $x$. $\Phi$ là ma trận thiết kế với mỗi hàng là vector đặc trưng $\phi(x^{(i)})$, $y$ là vector các giá trị đích. Gradient của hàm mất mát bình phương theo vector tham số $\theta$ là:
A) $\nabla_\theta J=\Phi^T(\Phi\theta-y)$
B) $\nabla_\theta J=\Phi^T\Phi+y$
C) $\nabla_\theta J=\theta-y$
D) $\nabla_\theta J=(\Phi\theta-y)^T$
= A | Hồi quy đa thức chính là hồi quy tuyến tính với ma trận $\Phi$ thay cho $X$: $\nabla_\theta J=\Phi^\top(\Phi\theta-y)$ (bỏ qua hệ số $\frac1n$ hoặc $\frac12$ không đổi hình thức). $\Phi\theta-y$ là vector sai số $(n\times1)$; nhân $\Phi^\top$ ra vector cỡ $\theta$. Các đáp án khác sai cỡ ma trận hoặc không phải đạo hàm.
@@ MC Bài 7 #10
Giả sử mô hình hồi quy đa thức bị quá khớp (overfitting), biện pháp nào sau đây là phù hợp để khắc phục?
A) Tăng bậc đa thức $m$.
B) Giảm kích thước dữ liệu huấn luyện.
C) Sử dụng regularization với hệ số $\lambda$.
D) Chuẩn hóa các giá trị đích $y$.
= C | Overfit nghĩa là mô hình quá linh hoạt. Regularization (phạt trọng số lớn, hệ số $\lambda$) kìm nó lại. A làm nặng hơn; B làm giảm dữ liệu nên overfit hơn; D không chữa overfit.
@@ H Phần 3. Bias–variance (câu 11–15)
@@ MC Bài 8 #11
Cho $y=f(x)+\varepsilon$ với nhiễu độc lập $\varepsilon\sim N(0,\sigma^2)$ và tập huấn luyện $D$. (Đề cho: $\mathbb E_{D,\varepsilon}[(y-\hat f(x;D))^2]=Bias^2+Variance+\sigma^2$.) Thành phần *Bias* có thể được định nghĩa như sau:
A) $Bias_D[\hat f(x;D)]=\mathbb E_D\big[(\mathbb E_D[\hat f(x;D)]-\hat f(x;D))^2\big]$
B) $Bias_D[\hat f(x;D)]=\mathbb E_D[\hat f(x;D)]-\hat f(x;D)$
C) $Bias_D[\hat f(x;D)]=\mathbb E_D[\hat f(x;D)]-f(x)$
D) $Bias_D[\hat f(x;D)]=\mathbb E_y[(y-f(x))^2]$
= C | **Bias = (mô hình trung bình) $-$ (hàm thật)**: $\mathbb E_D[\hat f]-f(x)$, rồi bình phương ở công thức tổng. A là *variance* (độ dao động quanh trung bình). B không có ý nghĩa (so mô hình trung bình với *một* mô hình). D là nhiễu $\sigma^2$.
@@ MC Bài 8 #12
Thành phần *Variance* có thể được định nghĩa như sau:
A) $Variance_D[\hat f(x;D)]=\mathbb E_D\big[(\mathbb E_D[\hat f(x;D)]-\hat f(x;D))^2\big]$
B) $Variance_D[\hat f(x;D)]=\mathbb E_D[\hat f(x;D)]-\hat f(x;D)$
C) $Variance_D[\hat f(x;D)]=\mathbb E_D[\hat f(x;D)]-f(x)$
D) $Variance_D[\hat f(x;D)]=\mathbb E_y[(y-f(x))^2]$
= A | Variance = độ dao động của các mô hình học từ các tập khác nhau quanh mô hình trung bình: $\mathbb E_D[(\bar f-\hat f)^2]$ (có bình phương). C là bias; D là nhiễu.
@@ MC Bài 8 #13
Thành phần lỗi $\sigma^2$ có thể được định nghĩa như sau:
A) $\sigma^2=\mathbb E_D\big[(\mathbb E_D[\hat f(x;D)]-\hat f(x;D))^2\big]$
B) $\sigma^2=\mathbb E_D[\hat f(x;D)]-\hat f(x;D)$
C) $\sigma^2=\mathbb E_D[\hat f(x;D)]-f(x)$
D) $\sigma^2=\mathbb E_y[(y-f(x))^2]$
= D | $\sigma^2$ là **phương sai của nhiễu**: sai số giữa nhãn quan sát $y$ và hàm thật $f(x)$: $\mathbb E_y[(y-f(x))^2]$. Đây là mức sàn không giảm được.
@@ MC Bài 3,7,8 #14
Các mô hình máy học phức tạp có khả năng cao sẽ bị overfit nếu bộ dữ liệu của chúng ta không đủ lớn. Tuy nhiên trong thực tế ta lại không có thông tin về hàm số thực (true model) $f(x)$ nên không biết trước được độ phức tạp của mô hình máy học thế nào là hợp lý. Ta giải quyết vấn đề này như thế nào?
A) Chỉ sử dụng các mô hình máy học đơn giản để tránh bị overfit.
B) Ta có thể sử dụng các mô hình phức tạp nhưng cần thực hiện các phương pháp regularization.
C) Ta có thể huấn luyện nhiều mô hình với độ phức tạp khác nhau và đánh giá các mô hình sau huấn luyện trên test dataset để chọn ra mô hình có độ chính xác cao nhất trên tập test.
D) Ta có thể huấn luyện nhiều mô hình với độ phức tạp khác nhau và đánh giá các mô hình sau huấn luyện trên validation dataset để chọn ra mô hình có độ chính xác cao nhất trên tập validation.
E) B và C đúng
F) B và D đúng
G) A, B, C, và D đúng
= F | **B đúng** (regularization cho phép dùng mô hình phức tạp mà giảm nguy cơ overfit) và **D đúng** (chọn mô hình bằng *validation*). **C sai**: dùng test để chọn mô hình làm test mất khách quan (như vừa soạn đề vừa chấm); test chỉ dùng một lần cuối. **A sai**: chỉ dùng mô hình đơn giản có thể bị underfit. Nên đáp án là F (B và D).
@@ MC Bài 7,8 #15
Khi bổ sung thêm nhiều đặc trưng vào hồi quy tuyến tính, điều gì có thể xảy ra?
A) Phương sai (variance) giảm, độ chệch (bias) tăng.
B) Cả độ chệch và phương sai đều giảm.
C) Độ chệch giảm, nhưng phương sai có thể tăng.
D) Độ lỗi bình phương trung bình (mean squared error – MSE) trên tập test luôn giảm.
= C | Đặc trưng bổ sung có thể giúp mô hình mô tả đúng quan hệ thật hơn, đồng thời làm nó nhạy hơn với từng tập huấn luyện. Với OLS trên cùng tập mẫu, nghiệm cũ vẫn khả thi khi đặt trọng số mới bằng 0 nên MSE huấn luyện không tăng. MSE kiểm tra có thể tăng.
@@ H Phần 4. Phân lớp Gauss: LDA, QDA, Naive Bayes (câu 16–20)
@@ MC Bài 13 #16
Mỗi lớp có 30 mẫu từ một phân phối chuẩn hai chiều. Hình trái là dữ liệu ban đầu, hình phải là biên quyết định của mô hình sau khi học. Thuật toán nào phù hợp nhất với hình phải?
A) Gaussian Naive Bayes classifier
B) Quadratic Discriminant Analysis classifier
C) Linear Discriminant Analysis classifier
D) Tất cả đều đúng
= C | **Chọn C theo hình.** Ba đường biên là các đoạn thẳng và các đường đồng mức có hình dạng, hướng gần như nhau giữa các lớp. LDA dùng chung $\Sigma$, nên khi trừ hai điểm phân biệt, hai số hạng $-\frac12 x^\top\Sigma^{-1}x$ triệt tiêu. QDA và Gaussian Naive Bayes thường có phương sai riêng từng lớp nên biên có thể cong. Riêng hình gần tròn chưa đủ để kết luận Naive Bayes. Trong trường hợp đặc biệt các mô hình có thể cho cùng biên.
@@ H Câu 17–18 thiếu trang 6. Tiếp theo là câu 19–20.
@@ MC Bài 13 #19
Ưu điểm của Quadratic Discriminant Analysis (QDA) so với Linear Discriminant Analysis (LDA) là?
A) Giảm chiều dữ liệu
B) Không cần giả định phân phối dữ liệu
C) Ít tham số cần học hơn
D) Phân loại chính xác hơn khi các lớp có phân phối khác nhau
= D | QDA ước lượng $\Sigma_k$ riêng cho mỗi lớp, cho phép biên cong khi các lớp có độ phân tán khác nhau. Đây là lợi thế nếu có đủ mẫu để ước lượng tốt, không bảo đảm luôn tăng độ chính xác.
@@ MC Bài 13 #20
Khi kích thước tập dữ liệu huấn luyện nhỏ, mô hình nào dễ overfitting hơn?
A) Quadratic Discriminant Analysis (QDA)
B) Linear Discriminant Analysis (LDA)
C) Naive Bayes
D) Canonical Discriminant Analysis (CDA)
= A | **Nhiều tham số $\Rightarrow$ dễ overfit khi ít dữ liệu.** QDA có $C\cdot\frac{p(p+1)}2$ tham số hiệp phương sai (nhiều nhất), LDA chỉ $\frac{p(p+1)}2$, Naive Bayes $Cp$. Với ít mẫu, QDA ước lượng $\Sigma_c$ rất nhiễu.
@@ H Phần 5. Hàm mất mát của logistic và softmax (câu 21–22)
@@ MC Bài 10 #21
Huấn luyện một mô hình Logistic Regression với một tập dữ liệu huấn luyện gồm $N$ mẫu dữ liệu. Ta có $y_i\in\{0,+1\}$ là nhãn đúng (true label) và $a_i\in\mathbb R$ là giá trị xác suất dự đoán của mô hình cho điểm dữ liệu thứ $i$ thuộc về lớp $+1$. Hàm mất mát (loss function) $L$ cho cả tập dữ liệu có thể được định nghĩa như thế nào?
A) $L=\frac1N\sum_{i=1}^N(y_i-a_i)^2$
B) $L=-\log\big(\prod_{i=1}^Ny_i^{a_i}(1-y_i)^{1-a_i}\big)$
C) $L=-\log\big(\prod_{i=1}^Na_i^{y_i}(1-a_i)^{1-y_i}\big)$
D) $L=-\sum_{i=1}^N[y_i\log(a_i)+(1-y_i)\log(1-a_i)]$
E) A và B đúng
F) B và C đúng
G) C và D đúng
= G | **C và D là cùng một công thức**: $-\log\prod a^y(1-a)^{1-y}=-\sum[y\log a+(1-y)\log(1-a)]$ (log của tích thành tổng). Đó là BCE. A là MSE (không phải âm log-likelihood Bernoulli). B **đảo vai** $y$ và $a$ (lấy $y$ làm cơ số, $a$ làm số mũ), vô nghĩa. Nên đáp án là G.
@@ MC Bài 11 #22
Huấn luyện một mô hình Softmax Regression với một tập dữ liệu huấn luyện gồm $N$ mẫu cho một bài toán phân lớp với $C$ là số lớp. Mô hình có đầu ra $a=(a_1,\dots,a_C)\in[0,1]^C$ là phân phối xác suất dự đoán, trong đó $a_k$ là xác suất dự đoán một mẫu thuộc lớp thứ $k$. Với mỗi mẫu ta có $y=(y_1,\dots,y_C)\in\{0,1\}^C$ là one-hot vector của nhãn thực. Hàm mất mát $L$ cho cả tập dữ liệu có thể được định nghĩa như thế nào?
A) $L=\sum_{i=1}^N\sum_{k=1}^Cy_k^{(i)}\log(a_k^{(i)})$
B) $L=\sum_{i=1}^N\sum_{k=1}^C-y_k^{(i)}\log(a_k^{(i)})$
C) $L=\sum_{i=1}^N\sum_{k=1}^C(y_k^{(i)}-a_k^{(i)})^2$
D) $L=\frac1{2N}\sum_{i=1}^N\sum_{k=1}^C(y_k^{(i)}-a_k^{(i)})^2$
= B | Với nhãn one-hot, cross-entropy của mỗi mẫu chỉ còn $-\log a_k$ với $k$ là lớp đúng. A ngược dấu. C và D là hai cách tính sai số bình phương. Chọn B theo hàm mất mát hợp lý cực đại đa thức.
@@ H Phần 6. Mạng nơ-ron: đếm tham số (câu 23)
@@ MC Bài 16 #23
Ta xây dựng một mạng neural để phân lớp hình ảnh cho tập dữ liệu CIFAR-10. Mỗi ảnh có kích thước $32\times32$ với 3 kênh màu. Mỗi ảnh được gán 01 trong 10 nhãn (airplane, car, bird, cat, deer, dog, frog, horse, ship, truck). Mạng neural có 2 lớp ẩn: lớp ẩn thứ 1 có 12 neurons, lớp ẩn thứ 2 có 24 neurons. Mỗi neuron tại các lớp ẩn và lớp output luôn có một hệ số bias. Mạng neural trên có tổng cộng bao nhiêu tham số?
A) 12816
B) 12862
C) 37392
D) 37438
= D | **Quy tắc:** mỗi lớp có (số đầu vào $+1$) $\times$ số nơ-ron tham số. Đầu vào: $32\times32\times3=3072$. Lớp ẩn 1: $(3072+1)\times12=36\,876$. Lớp ẩn 2: $(12+1)\times24=312$. Lớp output (10 nhãn): $(24+1)\times10=250$. Tổng $36\,876+312+250=\mathbf{37\,438}$. (C $=37\,392$ thiếu 46: bỏ cả 46 bias.)
@@ H Phần 7. Thuật toán tối ưu (câu 24–30)
@@ MC Bài 5,9 #24
Quy tắc cập nhật sau đây thuộc về thuật toán nào? $w_{t+1}=w_t-\eta g_t$
A) Gradient Descent (GD)
B) Gradient Descent với momentum
C) RMSProp
D) Adam
= A | Đi ngược gradient với bước cố định $\eta$: đó là **Gradient Descent thuần**. Không có trung bình động (momentum) hay chia cho căn (RMSprop).
@@ MC Bài 9 #25
Với $\beta\in(0,1)$, quy tắc cập nhật sau đây thuộc về thuật toán nào? $v_t=\beta v_{t-1}+(1-\beta)g_t$, $w_{t+1}=w_t-\eta v_t$
A) Gradient Descent (GD)
B) Gradient Descent với momentum
C) RMSProp
D) Adam
= B | **GD với momentum** nằm ở dòng dưới cột trái, in là **D** trên ảnh. Cột phải cũng có D (Adam). B ở đây chỉ thứ tự đã chuẩn hóa. Trung bình động $v_t$ của gradient giữ thông tin hướng đi từ các bước trước.
@@ MC Bài 9 #26
Với $\beta\in(0,1)$, quy tắc cập nhật sau đây thuộc về thuật toán nào? $s_t=\beta s_{t-1}+(1-\beta)g_t^2$, $w_{t+1}=w_t-\frac{\eta}{\sqrt{s_t+\varepsilon}}\odot g_t$
A) Gradient Descent (GD)
B) Gradient Descent với momentum
C) RMSProp
D) Adam
= C | (Đề in nhãn đáp án là E, F, C, D do lỗi đánh máy; mình ghi lại thành A, B, C, D.) Có trung bình động của **bình phương gradient** $s_t$ rồi chia gradient cho $\sqrt{s_t+\varepsilon}$ theo từng phần tử: đó là **RMSprop**. Adam sẽ có *cả* $v_t$ (momentum) lẫn $s_t$ và hiệu chỉnh chệch.
@@ MC Bài 9,18 #27
Tại sao ta muốn chuẩn hóa gradient trong Normalized Gradient Descent (NGD)?
A) Để cập nhật luôn có cùng độ lớn, tránh gradient quá nhỏ hoặc quá lớn.
B) Để gradient có thể hội tụ về 0 nhanh hơn.
C) Để giảm chi phí tính toán đạo hàm.
D) Để tránh đạo hàm bị triệt tiêu ở điểm yên ngựa
= A | Khi $g_t\ne0$, bước $-\eta g_t/\|g_t\|$ có độ dài $\eta$. Việc chuẩn hóa giúp kiểm soát độ dài bước. Nếu gradient bằng 0, công thức cần xử lý riêng và không tự tạo ra hướng đi.
@@ MC Bài 18 #28
Điểm khác biệt chính giữa Normalized Gradient Descent (NGD) và Component-wise Normalized Gradient Descent (CW-NGD) là gì?
A) CW-NGD sử dụng đạo hàm cấp hai, NGD thì không.
B) NGD chuẩn hóa toàn bộ vector gradient, CW-NGD chuẩn hóa từng thành phần riêng lẻ.
C) NGD dùng momentum, CW-NGD không dùng.
D) CW-NGD yêu cầu bước học thay đổi theo thời gian.
= B | **NGD** chia *cả vector* cho độ dài $\|g\|$ (giữ hướng, bước dài cố định). **CW-NGD** chia *từng thành phần* $g_i$ cho $|g_i|$ (chỉ còn dấu $\pm1$ mỗi chiều). Không liên quan đạo hàm cấp hai hay momentum.
@@ MC Bài 18 #29
Cập nhật tham số trong CW-NGD tương đương với:
A) Di chuyển theo hướng gradient chuẩn hóa toàn phần.
B) Di chuyển theo đạo hàm bậc hai.
C) Cập nhật sử dụng momentum.
D) Di chuyển với bước hằng số theo mỗi chiều độc lập, chỉ giữ lại dấu gradient.
= D | CW-NGD: $w_i\leftarrow w_i-\eta\,\mathrm{sign}(g_i)$: mỗi chiều đi một bước cố định $\eta$ theo dấu gradient (giống signSGD). Không phải chuẩn hóa toàn phần (đó là NGD, đáp án A).
@@ MC Bài 9,18 #30
So với Normalized Gradient Descent, Adam có ưu điểm nào nổi bật?
A) Luôn cập nhật theo độ dài bằng nhau.
B) Không bị ảnh hưởng bởi các thành phần gradient lớn.
C) Giữ lại thông tin về độ lớn gradient và điều chỉnh tốc độ học tương ứng.
D) Dễ dàng mở rộng cho mạng nơ-ron sâu.
= C | NGD bỏ hết thông tin độ lớn gradient (bước luôn bằng nhau). **Adam giữ thông tin đó** qua trung bình động $m_t$, $s_t$ và điều chỉnh bước theo từng tham số. A là đặc điểm của NGD (không phải ưu điểm của Adam). B và D không đặc trưng riêng cho Adam so với NGD.
@@ H Phần 8. Học tăng cường (câu 31–39)
@@ MC Bài 19 #31
Phương trình Bellman cho giá trị trạng thái $V^\pi(s)$ theo chiến lược (policy) $\pi$ là?
A) $V^\pi(s)=\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V^\pi(s')]$
B) $V^\pi(s)=\sum_{s'}P(s'\mid s,\pi(s))[R(s,\pi(s),s')+\gamma V^\pi(s')]$
C) $V^\pi(s)=\sum_{s'}P(s'\mid s,\pi(s))\big[R(s,\pi(s),s')+\gamma\max_{a'}Q(s',a')\big]$
D) Cả 3 đáp án trên đều đúng.
= B | $V^\pi(s)$ là giá trị khi **luôn làm theo $\pi$**: tại $s$ ta dùng hành động $a=\pi(s)$. B viết đúng điều đó. A để hành động $a$ tự do (không gắn với $\pi$). C dùng $\max$ (đó là cho chiến lược *tối ưu*, không phải $\pi$ cho trước).
@@ MC Bài 19 #32
Phương trình Bellman cho giá trị hành động $Q^\pi(s,a)$ theo chiến lược $\pi$ là?
A) $Q^\pi(s,a)=\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V^\pi(s')]$
B) $Q^\pi(s,a)=\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma Q^\pi(s',a')]$
C) $Q^\pi(s,a)=\sum_{s'}P(s'\mid s,a)\big[R(s,a,s')+\gamma\max_{a'}Q(s',a')\big]$
D) Cả 3 đáp án trên đều đúng.
= A | $Q^\pi(s,a)$ = làm hành động $a$ trước, rồi theo $\pi$: sau bước chuyển ta ở $s'$ với giá trị $V^\pi(s')$. B thiếu việc chọn $a'$ theo $\pi$ (không rõ $a'$); C là phương trình tối ưu (dùng max), không phải của $\pi$.
@@ MC Bài 19 #33
Trong Value Iteration, công thức cập nhật giá trị trạng thái thế nào?
A) $V_{t+1}(s)\leftarrow\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V_t(s')]$
B) $V_{t+1}(s)\leftarrow\max_a\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V^*(s')]$
C) $V_{t+1}(s)\leftarrow\max_a\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V_t(s')]$
D) $V_{t+1}(s)\leftarrow\sum_{s'}P(s'\mid s,a)\big[R(s,a,s')+\gamma\max_{a'}Q_t(s',a')\big]$
= C | Value Iteration lấy **max theo hành động** của kỳ vọng $[R+\gamma V_t(s')]$ rồi lặp: $V_{t+1}(s)=\max_a\sum P[R+\gamma V_t(s')]$. B dùng ngay $V^*$ (chưa biết, đó là đích hội tụ). A không có max (đó là đánh giá chiến lược). D lộn Q và V.
@@ MC Bài 19 #34
Trong Policy Iteration, công thức bước cải thiện chiến lược (policy improvement) là?
A) $V_{t+1}^{\pi_k}(s)\leftarrow\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V_t^{\pi_k}(s)]$
B) $\pi_{k+1}(s)\leftarrow\arg\max_a\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V^{\pi_k}(s)]$
C) $\pi_{k+1}(s)\leftarrow\max_a\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V^{\pi_k}(s)]$
D) $V_{t+1}^{\pi_k}(s)\leftarrow\arg\max_a\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V_t^{\pi_k}(s)]$
= B | **B theo ý đề.** Ảnh in $V^{\pi_k}(s)$ trong ngoặc, phải dùng trạng thái kế $s^\prime$. Công thức đúng là $\pi_{k+1}(s)\in\arg\max_a\sum_{s^\prime} P(s^\prime\mid s,a)[R(s,a,s^\prime)+\gamma V^{\pi_k}(s^\prime)]$. Lấy argmax để chọn hành động. Nếu dùng giá trị tại $s$, phần tương lai giống nhau cho mọi hành động và không ảnh hưởng đến quyết định.
@@ H Phần 8 (tiếp): Câu 35–36 tự luận (RL), 37–38 trắc nghiệm
@@ MC Bài 19 #37
Phát biểu nào sau đây là đúng về hàm giá trị trạng thái tối ưu $V^*(s)$ và hàm giá trị hành động tối ưu $Q^*(s,a)$?
A) $Q^*(s,a)=\sum_{s'}P(s'\mid s,a)[R(s,a,s')+\gamma V^*(s')]$
B) $V^*(s)=\max_aQ^*(s,a)$
C) $Q^*(s,a)=\sum_{s'}P(s'\mid s,a)\big[R(s,a,s')+\gamma\max_{a'}Q^*(s',a')\big]$
D) A và B đúng.
E) B và C đúng.
F) A, B, và C đúng.
= F | Cả ba đều đúng. **A**: $Q^*$ = làm $a$ rồi tối ưu từ đó ($V^*(s')$). **B**: giá trị trạng thái tối ưu = chọn hành động tốt nhất. **C**: thay $V^*(s')=\max_{a'}Q^*(s',a')$ vào A. Nên chọn F.
@@ MC Bài 19 #38
Ta dùng phương pháp Q-Learning xấp xỉ (Approximate Q-Learning) với hàm giá trị hành động được xấp xỉ bằng một hàm tuyến tính như sau (trong đó $f_1,\dots,f_n$ là các đặc trưng do ta lựa chọn): $Q(s,a)=w_1f_1(s,a)+\dots+w_nf_n(s,a)$. Công thức cập nhật các trọng số $w_i$ là gì?
A) $w_i\leftarrow w_i+\alpha\big(Q(s,a)-r+\gamma\max_{a'}Q(s',a')\big)$
B) $w_i\leftarrow w_i-\alpha\big(r+\gamma\max_{a'}Q(s',a')-Q(s,a)\big)$
C) $w_i\leftarrow w_i+\alpha\big(Q(s,a)-r+\gamma\max_{a'}Q(s',a')\big)f_i(s,a)$
D) $w_i\leftarrow w_i-\alpha\big(r+\gamma\max_{a'}Q(s',a')-Q(s,a)\big)f_i(s,a)$
E) $w_i\leftarrow w_i-\alpha\big(Q(s,a)-r-\gamma\max_{a'}Q(s',a')\big)f_i(s,a)$
F) $w_i\leftarrow w_i+\alpha\big(Q(s,a)-r-\gamma\max_{a'}Q(s',a')\big)f_i(s,a)$
= E | **Công thức đúng:** $w_i\leftarrow w_i+\alpha\,[\,r+\gamma\max_{a'}Q(s',a')-Q(s,a)\,]\,f_i(s,a)$ (sai số TD nhân đặc trưng). Đáp án E viết $-\alpha(Q-r-\gamma\max)=+\alpha(r+\gamma\max-Q)$: **cùng công thức** (đổi dấu hai vế). A, B không có thừa số $f_i$. C và F sai dấu của $\gamma\max$ hoặc $Q$. D là dấu ngược ($-\alpha(r+\gamma\max-Q)$) nên đẩy $w$ đi sai hướng.
@@ TL Bài 19 0.5 3 #35
Cho môi trường với 5 trạng thái A, B, C, D, E, trong đó A và D là 2 trạng thái kết thúc. Policy $\pi$: $\pi(A)=\text{exit}$, $\pi(B)=\text{right}$, $\pi(C)=\text{up}$, $\pi(D)=\text{exit}$, $\pi(E)=\text{up}$. Dùng **Monte Carlo Direct Evaluation** để đánh giá $\pi$. Quan sát 4 episodes (các bộ: trạng thái, hành động, trạng thái kế, phần thưởng):

- Episode 1: (B, right, C, −2); (C, up, A, −2); (A, exit, x, +6)
- Episode 2: (B, right, C, −2); (C, up, A, −2); (A, exit, x, +6)
- Episode 3: (E, up, C, −2); (C, up, D, −2); (D, exit, x, −8)
- Episode 4: (E, up, C, −2); (C, up, A, −2); (A, exit, x, +6)

Với $\gamma=1$ tính $V(A),V(B),V(C),V(D),V(E)$.
---
**Ý tưởng Monte Carlo:** với mỗi lần một trạng thái xuất hiện trong một episode, tính **tổng phần thưởng từ lúc đó đến hết episode** (return, $\gamma=1$ nên cộng thẳng). $V(s)$ là **trung bình** các return đó.

**Return theo từng episode** (cộng phần thưởng từ trạng thái đó trở đi):

| Episode | B | C | A | E | D |
|---|---|---|---|---|---|
| 1 | $-2-2+6=2$ | $-2+6=4$ | $6$ | | |
| 2 | $2$ | $4$ | $6$ | | |
| 3 | | $-2-8=-10$ | | $-2-2-8=-12$ | $-8$ |
| 4 | | $-2+6=4$ | $6$ | $-2-2+6=2$ | |

**Trung bình:**

- $V(A)=\frac{6+6+6}3=\mathbf6$ (A xuất hiện ở episode 1, 2, 4).
- $V(B)=\frac{2+2}2=\mathbf2$ (episode 1, 2).
- $V(C)=\frac{4+4+(-10)+4}4=\frac24=\mathbf{0.5}$ (cả 4 episode).
- $V(D)=\mathbf{-8}$ (episode 3).
- $V(E)=\frac{-12+2}2=\mathbf{-5}$ (episode 3, 4).
@@ TL Bài 19 0.5 3 #36
Môi trường 5 trạng thái A, B, C, D, E (A và D kết thúc). Policy $\pi(A)=\text{exit}$, $\pi(B)=\text{right}$, $\pi(C)=\text{right}$, $\pi(D)=\text{exit}$, $\pi(E)=\text{up}$. Dùng **Temporal Difference Learning**. Khởi tạo $V(A)=V(B)=V(E)=0$, $V(C)=2$, $V(D)=-5$. Quan sát 2 bước chuyển: (B, right, C, −4) và (C, right, D, −4). $\gamma=0.8$, $\alpha=\frac15$. Tính $V(B)$, $V(C)$ sau hai bước.
---
**Quy ước.** D còn có hành động exit, nên dùng $V(D)=-5$ như bảng khởi tạo. Nếu coi D là trạng thái đã kết thúc hẳn với giá trị 0, bước thứ hai sẽ cho $V(C)=0.8$.

**Công thức TD(0):** $V(s)\leftarrow(1-\alpha)V(s)+\alpha\,[\,r+\gamma V(s')\,]$ (trộn giá trị cũ với "mẫu mới" $r+\gamma V(s')$).

**Bước 1:** (B, right, C, −4) với $V(C)=2$ (giá trị hiện tại):
mẫu $=-4+0.8\cdot2=-2.4$; $V(B)=0.8\cdot0+0.2\cdot(-2.4)=\mathbf{-0.48}$.

**Bước 2:** (C, right, D, −4) với $V(D)=-5$:
mẫu $=-4+0.8\cdot(-5)=-8$; $V(C)=0.8\cdot2+0.2\cdot(-8)=1.6-1.6=\mathbf0$.

**Kết quả:** $V(B)=-0.48$, $V(C)=0$. Lưu ý: $V(B)$ dùng $V(C)=2$ *trước* khi $V(C)$ được cập nhật ở bước 2.
@@ TL Bài 19 1.0 11 #39
Approximate Q-Learning cho game Pacman với hai đặc trưng: nghịch đảo khoảng cách tới chấm thức ăn gần nhất $f_{DOT}$ (trọng số $w_{DOT}$) và nghịch đảo khoảng cách tới ma gần nhất $f_{GST}$ (trọng số $w_{GST}$). $Q(s,a)=5.0\,f_{DOT}(s,a)-1.5\,f_{GST}(s,a)$. Trạng thái $s$, hành động $a=\text{NORTH}$ (đi lên): $f_{DOT}(s,\text{NORTH})=0.5$, $f_{GST}(s,\text{NORTH})=1.0$; ma xanh tấn công Pacman, điểm thưởng $r=-800$, và trò chơi kết thúc ($Q(s',\cdot)=0$). Hệ số chiết khấu $\gamma=1$, hệ số học $\alpha=0.002$. Viết công thức cập nhật cụ thể và tính $w_{DOT}$, $w_{GST}$ mới.
---
**Công thức:** $w_i\leftarrow w_i+\alpha\,[\,r+\gamma\max_{a'}Q(s',a')-Q(s,a)\,]\,f_i(s,a)$.

**Bước 1 (Q hiện tại):** $Q(s,\text{NORTH})=5.0\cdot0.5-1.5\cdot1.0=2.5-1.5=1.0$.

**Bước 2 (sai số TD):** $r+\gamma\max Q(s',\cdot)-Q(s,a)=-800+1\cdot0-1.0=\mathbf{-801}$.

**Bước 3 (cập nhật từng trọng số):**

- $w_{DOT}\leftarrow5.0+0.002\cdot(-801)\cdot0.5=5.0-0.801=\mathbf{4.199}$.
- $w_{GST}\leftarrow-1.5+0.002\cdot(-801)\cdot1.0=-1.5-1.602=\mathbf{-3.102}$.

**Ý nghĩa:** hành động đi lên dẫn tới bị ma ăn ($-800$); mô hình hạ giá trị hành động đó: $w_{GST}$ (đặc trưng "gần ma") bị phạt nặng hơn (âm hơn), và $w_{DOT}$ cũng giảm.
@@ TL Bài 14,15 1.0 11 #40
Perceptron: $\hat y=\Theta(w_1x_1+\dots+w_nx_n+b)=\Theta(\mathbf w\cdot\mathbf x+b)$, $\Theta(z)=1$ nếu $z\ge0$, $0$ nếu $z<0$. Đầu vào nhị phân $x_i\in\{0,1\}$. Bảng chân trị $y=XNOR(x_1,x_2)=OR(NOT(OR(x_1,x_2)),AND(x_1,x_2))$: $(0,0)\to1$, $(0,1)\to0$, $(1,0)\to0$, $(1,1)\to1$. Mạng MLP: $\hat y_1=\Theta(w_1x_1+w_2x_2+b_{OR})$, $\hat y_2=\Theta(w_1x_1+w_2x_2+b_{AND})$, $\hat y_3=\Theta(w_{NOT}\hat y_1+b_{NOT})$, $\hat y_{XNOR}=\Theta(w_{OR1}\hat y_3+w_{OR2}\hat y_2+b_{OR})$. Hãy xác định $w_1,w_2,w_{NOT},w_{OR1},w_{OR2},b_{AND},b_{OR},b_{NOT}$ từ tập $\{-2,-1.5,-1,-0.5,0,0.5,1,1.5,2\}$ để $\hat y_{XNOR}=y$.
---
**Ý tưởng:** XNOR $=$ OR(NOT(OR), AND). Mỗi cổng là một perceptron với trọng số/ngưỡng quen thuộc (Bài 15).

**Cổng OR (dùng $w_1,w_2$ và $b_{OR}$):** $w_1=w_2=1$, $b_{OR}=-0.5$. Kiểm tra: $(0,0)$: $-0.5<0\to0$; các điểm còn lại $\ge0.5\ge0\to1$ ✓.

**Cổng AND (cùng $w_1,w_2$, bias $b_{AND}$):** $b_{AND}=-1.5$. Kiểm tra: $(1,1)$: $2-1.5=0.5\ge0\to1$; $(1,0)$: $1-1.5=-0.5<0\to0$ ✓.

**Cổng NOT (trên $\hat y_1$):** $w_{NOT}=-1$, $b_{NOT}=0.5$. Kiểm tra: $\hat y_1=0$: $0.5\ge0\to1$; $\hat y_1=1$: $-0.5<0\to0$ ✓.

**Cổng OR cuối (trên $\hat y_3,\hat y_2$):** $w_{OR1}=w_{OR2}=1$ và dùng cùng $b_{OR}=-0.5$ (đúng như hình vẽ, hai cổng OR dùng chung ký hiệu $b_{OR}$).

**Đáp án:** $w_1=1,\ w_2=1,\ b_{OR}=-0.5,\ b_{AND}=-1.5,\ w_{NOT}=-1,\ b_{NOT}=0.5,\ w_{OR1}=1,\ w_{OR2}=1$.

**Bảng kiểm tra toàn mạng:**

| $x_1,x_2$ | $\hat y_1$ (OR) | $\hat y_2$ (AND) | $\hat y_3$ (NOT $\hat y_1$) | $\hat y_{XNOR}$ | $y$ |
|---|---|---|---|---|---|
| 0,0 | 0 | 0 | 1 | OR(1,0)=1 | 1 ✓ |
| 0,1 | 1 | 0 | 0 | OR(0,0)=0 | 0 ✓ |
| 1,0 | 1 | 0 | 0 | 0 | 0 ✓ |
| 1,1 | 1 | 1 | 0 | OR(0,1)=1 | 1 ✓ |
