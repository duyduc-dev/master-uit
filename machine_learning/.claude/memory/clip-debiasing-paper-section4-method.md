---
name: clip-debiasing-paper-section4-method
description: Ghi chú chi tiết Mục 4 (Method) paper 2411.12785: công thức Eq.1-11, module BA, hàng đợi, L_ba, L_cd, huấn luyện/suy luận, Hình 4 và nhận xét phản biện
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, trang 4 (từ giữa) đến đầu trang 6 (bản tiếng Anh). Xem thêm [[clip-debiasing-paper-section3-bias-probe]] (động lực), [[clip-debiasing-paper-introduction]], [[clip-debiasing-paper-abstract]].

Ký hiệu: φ = phần thiên kiến, φ̄ (gạch trên) = phần trung lập, tương tự ψ và ψ̄ cho ảnh. f(·) = bộ mã hóa văn bản CLIP, g(·) = bộ mã hóa ảnh CLIP.

## 4.1. CLIP sơ lược
- CLIP có hai nhánh (ảnh g, văn bản f) cho embedding cùng số chiều, đo tương đồng bằng cosine, huấn luyện bằng contrastive loss (kéo cặp khớp lại gần, đẩy cặp không khớp ra xa).
- **Eq. (1)**, batch N cặp {(t_i, v_i)}: `s_t(t_j, v_k, V) = exp(<f(t_j), g(v_k)>/τ) / Σ_{v∈V} exp(<f(t_j), g(v)>/τ)`, với V = {v_i}, τ là nhiệt độ học được. Chiều ảnh-sang-văn bản `s_v(t_k, v_j, T)` định nghĩa tương tự. CLIP tối đa hóa cả s_t(t_i,v_i,V) và s_v(t_i,v_i,T) cho cặp khớp thứ i.

## 4.2. Dual-Bias Alignment Then Removal

### (a) Tách thông tin thiên kiến (Decoupling), Eq. (2)
- Giả định (dựa trên [8, 43]): `f(t) = φ(t) + φ̄(t)` (tổng của thiên kiến và trung lập). Ảnh có ψ(v), ψ̄(v).
- Ví dụ: t = "A photo of a female person": φ(t) mô tả thuộc tính female; φ̄(t) phải không phụ thuộc giới tính.
- Điều kiện then chốt: nếu t' là văn bản đối ứng chỉ khác t ở hướng giới tính ("A photo of a male person") thì **φ̄(t') phải bằng φ̄(t)**.

### (b) Động lực (Motivation)
Over-debiasing nằm ở chỗ đối xử không cân bằng với φ(t) và ψ(v). Đề xuất hai thành phần: (1) căn chỉnh thiên kiến ảnh-văn bản; (2) loại bỏ kép qua khử thiên kiến phản thực tế.

### (c) Dual-Bias Alignment, Eq. (3)-(4)
- Module **BA** (tham số θ_ba) đặt ngay sau bộ mã hóa CLIP. CLIP đóng băng, chỉ huấn luyện BA.
- `φ(t_i) ← BA(f(t_i); θ_ba)`, `ψ(v_i) ← BA(g(v_i); θ_ba)`. Theo công thức, cùng một module BA (cùng θ_ba) áp cho cả văn bản và ảnh.
- Sau huấn luyện, hai phần thiên kiến kỳ vọng có phân phối giống nhau nên loại bỏ không gây over-debiasing (khác [8, 47]). Phần trung lập theo Eq. (2): φ̄ = f - φ.

### (d) Vì sao không so khớp trực tiếp
Ép khớp từng phần tử φ(t_i) với ψ(v_i) bằng MSE hoặc cosine "có nguy cơ làm mất thông tin nền và sự đa dạng đặc trưng". Nên căn chỉnh ở mức phân phối.

### (e) Hàng đợi (queue), cảm hứng từ ALBEF [26] và MoCo [20]
- Hai hàng đợi: `Q_t = {f(t) | t ∈ T_q}` (văn bản), `Q_v = {g(v) | v ∈ V_q}` (ảnh). T_q, V_q là M văn bản/ảnh được lấy mẫu gần nhất, **M lớn hơn nhiều so với N**.
- **Eq. (5)** (phân phối giả): `p(t_i) = { exp(<φ(t_i), f(t_l)>/τ) / Σ_{m=1..M} exp(<φ(t_i), f(t_m)>/τ) }_{l=1..M} ∈ R^M`. Tức lấy vector thiên kiến φ(t_i), đo tương đồng với M embedding trong hàng đợi, softmax thành vector M chiều. p(v_i) tương tự với ψ(v_i) và hàng đợi ảnh. Điều kiện: dạng intra-modal của Eq. (1) với đầu ra vector.
- Trực giác (theo paper): mỗi phân phối giả là "proxy trung gian" để nhìn thiên kiến văn bản/ảnh từ góc nhìn toàn cục.
- **Eq. (6)**: `L_ba = (1/N) Σ_i D_KL( p(t_i) || p(v_i) )`.

### (f) Counterfactual Debiasing
- Với mỗi t_i, tạo t'_i bằng cách thay từ khóa thuộc tính trong prompt gốc. Mong muốn φ̄(t_i) và φ̄(t'_i) biểu đạt cùng khái niệm trung lập nếu khử đúng. Loss kéo hai embedding lại gần, đồng thời giữ khả năng V-L như f(t).
- **Eq. (7)** (văn bản): `L_cd^t = -(1/N) Σ_i [ Σ_{v∈V_q} s_t(t_i, v, V_q) · log s̄_t(a(t_i, t'_i), v, V_q) ]`.
  - Cross-entropy: mục tiêu là tương đồng văn bản-ảnh của embedding **gốc** (s_t, dùng f(t_i)), dự đoán là của embedding **đã khử** (s̄_t, có gạch trên).
  - `a(t_i, t'_i) = β·t_i + (1-β)·t'_i`, β ~ Bernoulli(0.5): hàm luân phiên, mỗi mẫu chọn ngẫu nhiên văn bản gốc hoặc đối ứng.
  - **Eq. (8)**: `s̄_t(t_j, v_k, V_q) = exp(<φ̄(t_j), g(v_k)>/τ) / Σ_{v∈V_q} exp(<φ̄(t_j), g(v)>/τ)`.
  - Vì cả t_i và t'_i (sau khử) phải tái tạo cùng một phân phối mục tiêu, hai embedding bị kéo về cùng chỗ. Hai tác dụng theo paper: (i) kế thừa khả năng căn chỉnh V-L gốc; (ii) thu hẹp khoảng cách giữa hai văn bản cùng khái niệm khác thuộc tính.
- **Eq. (9)** (ảnh): `L_cd^v = -(1/N) Σ_i [ Σ_{t∈T_q} s_v(t, v_i, T_q) · log s̄_v(t, v_i, T_q) ]`. Không có ảnh phản thực tế (chú thích 3: có thể tạo bằng mô hình sinh, nhưng bỏ vì tốn tài nguyên tính toán và độ không trung thực).
- **Tổng**: `L_cd = (L_cd^t + L_cd^v) / 2`.

## 4.3. Huấn luyện và suy luận
- Huấn luyện: `L = α·L_cd + (1-α)·L_ba`, α ∈ [0, 1].
- Suy luận (Eq. 10-11), BA dùng như module plug-and-play: `φ̄(t) ← f(t) - BA(f(t); θ_ba)`, `ψ̄(v) ← g(v) - BA(g(v); θ_ba)`.

## Hình 4 (quy trình tổng thể)
- Đầu vào là bộ ba thiên vị (t, t', v) đi qua CLIP đóng băng (biểu tượng bông tuyết) cho f(t), f(t'), g(v).
- Module BA (biểu tượng ngọn lửa, được huấn luyện) cho embedding đã khử.
- Khung nét đứt phía trên phải: Bias Alignment, hai hàng đợi Q_t, Q_v tạo hai phân phối (cột tím và cam) được kéo lại gần nhau.
- Phía dưới: Counterfactual Debiasing, có công tắc "Alternating" luân phiên giữa t và t', so với hàng đợi ảnh Q_v (bên trái) và hàng đợi văn bản Q_t (bên phải).

## Nhận xét phản biện / chỗ paper không nói rõ
1. Kiến trúc BA, α, M, N, τ, optimizer, số epoch không có trong 10 trang chính. Hình 4 chỉ vẽ khối nhiều lớp xếp chồng. Có thể ở phụ lục hoặc mã nguồn.
2. Giả định cộng tính của Eq. (2) (f = φ + φ̄, loại bằng phép trừ) là giả định mạnh. Paper dẫn [8, 43] chứ không kiểm chứng.
3. p(t_i) và p(v_i) cùng độ dài M, so sánh bằng KL chỉ có ý nghĩa khi chỉ số l tương ứng nhau ở hai hàng đợi (đúng nếu hàng đợi chứa các cặp ảnh-văn bản ghép đôi). Paper không nói rõ. Đây là suy luận, cần kiểm tra trong mã nguồn.
4. Huấn luyện và suy luận không khớp hoàn toàn (quan sát từ công thức, paper không bàn): ở Eq. (8) embedding văn bản đã khử được so với embedding ảnh **gốc** g(v); phía ảnh (Eq. 9) s̄_v không được định nghĩa tường minh nhưng theo cách tương tự là so với embedding văn bản gốc. Lúc suy luận (Eq. 10-11) cả hai bên đã khử cùng lúc. Việc giữ căn chỉnh V-L khi cả hai cùng bị khử chủ yếu dựa vào L_ba.
5. BA học "thiên kiến" từ đâu: không có loss phân loại thuộc tính. Tín hiệu là: cặp phản thực tế phải ra cùng phân phối tương đồng (văn bản), giữ tương đồng gốc (cả hai), hai phân phối khớp nhau (L_ba). Phía ảnh không có tín hiệu phản thực tế.
6. Cách tạo cặp huấn luyện không mô tả chi tiết ở Method. Theo Mục 5, ảnh có nhãn giới tính/tuổi/chủng tộc (FairFace, UTKFace). Suy luận: văn bản tạo từ nhãn kiểu "A photo of a female person". Paper không nói tường minh ở đây.
7. Lỗi chính tả: tiêu đề "Conterfactual Debiasing" thiếu chữ "u".

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu lưu chi tiết từng phần paper đã đọc.

**How to apply:** Dùng khi viết slide/báo cáo phần phương pháp, khi cài đặt lại phương pháp, hoặc khi phản biện. Mục 3 là động lực của module BA. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
