# ExcelFormer: Ghi chú giải thích bài báo

**Bài báo:** *ExcelFormer: Can a DNN be a Sure Bet for Tabular Prediction?* (J. Chen, J. Yan và cộng sự; arXiv:2301.02819v4, trình bày theo mẫu KDD '24)
**Ngày ghi:** 2026-11-30

> Quy ước: số trong ví dụ là **giả định để minh họa**, trừ khi ghi rõ lấy từ bảng hoặc hình của bài báo. Số đọc từ hình là **ước lượng**.

## Mục lục

0. [Tóm tắt (Abstract)](#0-tóm-tắt-abstract)
1. [Khái niệm nền](#1-khái-niệm-nền)
2. [Phát biểu bài toán](#2-phát-biểu-bài-toán)
3. [Mục 1: Giới thiệu](#3-mục-1-giới-thiệu)
4. [P1: Thiếu tính biến đổi xoay](#4-p1-thiếu-tính-biến-đổi-xoay)
5. [P2: Cần nhiều dữ liệu và Hình 1](#5-p2-cần-nhiều-dữ-liệu-và-hình-1)
6. [P3: Lời giải quá mượt](#6-p3-lời-giải-quá-mượt)
7. [Mục 2: Công trình liên quan](#7-mục-2-công-trình-liên-quan)
8. [Mục 3: ExcelFormer](#8-mục-3-excelformer)
9. [Mục 4: Tăng cường dữ liệu](#9-mục-4-tăng-cường-dữ-liệu)
10. [Mục 5: Huấn luyện và hàm mất mát](#10-mục-5-huấn-luyện-và-hàm-mất-mát)
11. [Mục 6: Thực nghiệm](#11-mục-6-thực-nghiệm)
12. [Mục 7: Kết luận](#12-mục-7-kết-luận)
13. [Phụ lục](#13-phụ-lục)
14. [Điểm cần cẩn thận và hỏi đáp](#14-điểm-cần-cẩn-thận-và-hỏi-đáp)
15. [Lỗi trong bản dịch tiếng Việt](#15-lỗi-trong-bản-dịch-tiếng-việt)
16. [Giải thích chi tiết](#16-giải-thích-chi-tiết)

---

## 0. Tóm tắt (Abstract)

**Một câu:** tác giả muốn tạo một mô hình học sâu **"chắc ăn" (sure bet)** cho dữ liệu dạng bảng: tốt trên nhiều loại bảng mà không cần tinh chỉnh phức tạp.

- **Bối cảnh:** bảng do người dùng tạo theo cách riêng, cột chọn chủ quan, có thể thừa hoặc nhiễu.
- **Khó khăn:** (i) khó chọn mô hình; (ii) phải tìm siêu tham số nặng.
- **Giải pháp:**

| Nhược điểm | Hiểu đơn giản | Giải pháp |
|---|---|---|
| P1: thiếu tính biến đổi xoay | Không tận dụng việc mỗi cột có nghĩa riêng | Attention bán thấm (SPA) và khởi tạo giảm tương tác (IAI) |
| P2: cần nhiều dữ liệu | Ít mẫu thì thường kém mô hình cây | Hid-Mix, Feat-Mix |
| P3: lời giải quá mượt | Khó học ranh giới gấp khúc | GLU |

Mã nguồn: https://github.com/whatashot/excelformer

---

## 1. Khái niệm nền

### Dữ liệu dạng bảng
Hàng là mẫu, cột là đặc trưng. Cột có thể là **số** hoặc **phân loại**.

### Siêu tham số
Thiết lập chọn trước khi huấn luyện, ví dụ tốc độ học, số tầng.

### DNN (mạng nơ-ron sâu)
Nhiều lớp phép tính nối tiếp, tự học trọng số. Một nơ-ron: **nhân trọng số, cộng lại, đưa qua một hàm**.

`z = 1×Toán + 0×SBD − 5`, `p = sigmoid(z)`

| Học sinh | Toán | z | p | Đoán (p ≥ 0,5 là đậu) |
|---|---|---|---|---|
| An | 3 | −2 | 0,12 | Rớt |
| Bình | 6 | 1 | 0,73 | Đậu |

Cần nhiều lớp cho quy tắc như "đúng một trong hai". Với `h1 = ReLU(X − Y)`, `h2 = ReLU(Y − X)`, kết quả `h1 + h2`:

| X | Y | Kết quả |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Cách học: đoán, so với đáp án, chỉnh trọng số, lặp lại. MLP, FT-Transformer, SAINT, ExcelFormer đều là DNN.

### GBDT (cây quyết định tăng cường gradient)
Nhiều cây quyết định xây **lần lượt**, cây sau sửa lỗi cây trước. XGBoost và CatBoost là GBDT.

Đoán điểm cuối kỳ, bắt đầu bằng trung bình 6,5. Cây 1: `Toán < 5?` có: −2, không: +2. Cây 2: `Toán < 3,5?` có: −0,5, không: +0,17.

| Học sinh | Toán | Thật | Bước 0 | Sau cây 1 | Sau cây 2 |
|---|---|---|---|---|---|
| An | 3 | 4 | 6,5 | 4,5 | 4,0 |
| Chi | 4 | 5 | 6,5 | 4,5 | 4,67 |
| Bình | 6 | 8 | 6,5 | 8,5 | 8,67 |
| Dũng | 7 | 9 | 6,5 | 8,5 | 8,67 |
| Tổng sai số | | | 8 | 2 | 1,33 |

(Thực tế mỗi cây chỉ sửa một phần nhỏ.)

| | XGBoost | CatBoost |
|---|---|---|
| Điểm nổi bật | Phổ biến, nhanh, nhiều tùy chọn | Xử lý tốt cột phân loại |
| Dạng cây thường dùng | Mỗi nhánh có thể hỏi câu khác nhau | Cây đối xứng: cùng tầng hỏi cùng câu |

| | GBDT | DNN |
|---|---|---|
| Cách học | Thêm từng cây | Chỉnh trọng số |
| Xét cột | Từng cột một | Trộn các cột |
| Ít dữ liệu | Thường tốt hơn | Thường kém hơn |

---

## 2. Phát biểu bài toán

Dự đoán trên dữ liệu dạng bảng, học có giám sát.

| | Nội dung | Ví dụ |
|---|---|---|
| Cho trước | Bảng huấn luyện có nhãn | Hồ sơ học sinh kèm kết quả |
| Đầu vào | Một hàng gồm f cột (số hoặc phân loại) | Toán = 3, Văn = 5, Trường = A |
| Đầu ra | Nhãn dự đoán | Đậu / Rớt |

| Loại tác vụ | Đầu ra | Độ đo (càng cao càng tốt) |
|---|---|---|
| Phân loại nhị phân | 2 lớp | AUC |
| Phân loại đa lớp | Nhiều lớp | Accuracy |
| Hồi quy | Số thực | nRMSE (−RMSE) |

**Mục tiêu:** một mô hình học sâu tốt trên nhiều loại bảng, không cần tinh chỉnh nặng. **Phạm vi:** cột số và cột phân loại; văn bản dài không được đề cập.

> "Cho một bảng dữ liệu đã có nhãn, cần học một mô hình dự đoán nhãn cho hàng mới, sao cho mô hình hoạt động tốt trên nhiều loại bảng mà không cần tinh chỉnh phức tạp."

---

## 3. Mục 1: Giới thiệu

- **Bối cảnh:** y tế, thị trường, tài chính. Khác ảnh và văn bản, mỗi bảng một kiểu; người dùng thêm bớt cột tùy ý nên có thể thiếu thông tin hoặc nhiễu.
- **Khó khăn:** tìm siêu tham số tốn kém; không có cách chung để chọn mô hình.
- **Mục tiêu:** một DNN "chắc ăn".
- **Ba nhược điểm:** P1, P2, P3. Tác giả coi P2 là **trở ngại chính**.
- **Đóng góp tác giả tuyên bố:** (1) vượt GBDT và DNN trên bảng nhỏ và lớn; (2) ổn định theo số cột, kích thước, loại tác vụ; (3) tham số cố định vẫn tốt, tiết kiệm thời gian.

> "Dữ liệu bảng rất phổ biến, nhưng mỗi bảng một kiểu, thường có cột thiếu hoặc nhiễu. Người dùng vì vậy khó chọn mô hình và tốn nhiều công tinh chỉnh. Nhóm tác giả muốn có một mạng nơ-ron 'chắc ăn', bằng cách giải quyết ba nhược điểm: không tận dụng ý nghĩa riêng của từng cột, cần nhiều dữ liệu, và dự đoán quá mượt."

---

## 4. P1: Thiếu tính biến đổi xoay

"P1" chỉ là ký hiệu (vấn đề số 1).

> **P1:** Mỗi cột trong bảng có ý nghĩa riêng, nhưng DNN lại trộn các cột với nhau thay vì tận dụng điều đó (bất biến xoay), nên dễ bị các cột ít thông tin làm nhiễu và càng nhiều cột như vậy thì càng cần nhiều dữ liệu để học đúng.

### Tách cụm từ

| Từ | Nghĩa |
|---|---|
| Xoay | Trộn các cột gốc thành cột mới |
| Biến đổi xoay | Xoay dữ liệu thì khả năng học của mô hình thay đổi |
| Thiếu thuộc tính đó (bất biến xoay) | Xoay hay không, mô hình học vẫn như nhau |

### Bốn ý trong đoạn P1

1. Mỗi cột có ý nghĩa riêng.
2. Thuật toán biến đổi xoay (như cây) học bảng hiệu quả hơn.
3. DNN bất biến xoay, số mẫu cần trong trường hợp xấu nhất tăng **ít nhất tuyến tính** theo số cột vô ích (Ng, 2004).
4. Người dùng thường đưa cột vô ích vào bảng.

### Ví dụ xoay

Quy tắc: Toán ≥ 5 thì đậu. Xoay: `c1 = Toán + Văn`, `c2 = Văn − Toán`.

| Học sinh | Toán | Văn | c1 | c2 | Kết quả |
|---|---|---|---|---|---|
| An | 3 | 5 | 8 | 2 | Rớt |
| Bình | 6 | 9 | 15 | 3 | Đậu |
| Chi | 4 | 9 | 13 | 5 | Rớt |
| Dũng | 7 | 6 | 13 | −1 | Đậu |

- **Cây, một câu hỏi:** bảng gốc `Toán ≥ 5?` đúng 4/4. Bảng xoay `c1 ≥ 14?` đúng 3/4 (Chi và Dũng cùng c1 = 13 nhưng khác kết quả). Hỏi nhiều câu hơn thì cây vẫn khớp được, nhưng phức tạp hơn.
- **DNN:** tính `(c1 − c2) / 2` lấy lại đúng điểm Toán, nên 4/4 ở cả hai.

### Vì sao gọi là "xoay"?

Coi mỗi mẫu là một điểm, mỗi cột là một trục. Phép đổi sang c1, c2 là xoay trục 45° kèm phóng to √2 lần. Ranh giới đang thẳng đứng (theo một cột) thành nghiêng. Cây chỉ cắt theo từng trục nên phải cắt bậc thang; DNN kẻ được đường nghiêng nên không bị ảnh hưởng.

### Xoay để làm gì?

**Chỉ là thí nghiệm kiểm chứng**, không phải một bước của ExcelFormer và không giúp dự đoán đúng hơn. Xoay giữ nguyên thông tin, chỉ làm mất ranh giới giữa các cột; nên nếu điểm giảm thì do mô hình đã dựa vào cột gốc.

| Cách đổi bảng | Còn lấy lại được cột gốc? |
|---|---|
| Xóa cột | Không |
| Xoay | Có |

> "Đó chỉ là thí nghiệm kiểm chứng. Nhóm tác giả trộn các cột để xem mô hình có thực sự dựa vào từng cột hay không. Khi sử dụng thì không xoay."

### DNN trộn cột như thế nào?

Điểm: Toán = 3, Văn = 5, SBD = 2.

| Nơ-ron | Toán | Văn | SBD | Tổng | Sau ReLU |
|---|---|---|---|---|---|
| h1 | 0,5×3 | +0,3×5 | +0,2×2 | 3,4 | 3,4 |
| h2 | 0,1×3 | −0,4×5 | +0,6×2 | −0,5 | 0 |

Chỉ đổi SBD từ 2 thành 12: h1 = 5,4 và h2 = 5,5. Cột vô ích làm đổi cả hai. Cây hỏi `Toán ≥ 5?` thì không bị ảnh hưởng.

Trong FT-Transformer và ExcelFormer, mỗi cột được mã hóa riêng rồi mới trộn ở attention.

DNN vẫn **có thể** học trọng số gần 0 cho cột vô ích, nhưng cần đủ dữ liệu.

### Sao không bỏ cột vô ích từ đầu?

Cột rõ ràng vô ích (số báo danh) thì nên bỏ. Nhưng:

1. Không phải lúc nào cũng biết cột nào vô ích.
2. Có cột trông vô ích khi đứng một mình nhưng hữu ích khi đi cùng cột khác:

| Thuốc X | Thuốc Y | Tác dụng phụ? |
|---|---|---|
| Không | Không | Không |
| Không | Có | Có |
| Có | Không | Có |
| Có | Có | Không |

3. "Ít thông tin" không phải "không có thông tin", và đặt ngưỡng để bỏ lại là một lựa chọn nữa.

ExcelFormer chọn cách ở giữa: giữ cột, nhưng hạn chế đường truyền (SPA).

### Cột chữ thì sao?

DNN **không tự biết** đổi chữ thành số; một bước tiền xử lý đặt trước phải làm.

| Cách | Mô tả |
|---|---|
| One-hot | Mỗi giá trị một cột 0/1 |
| CatBoost Encoder (ExcelFormer dùng) | Thay bằng trung bình nhãn của nhóm |
| Lớp embedding | Mạng tự học vector cho mỗi giá trị |

Trong ExcelFormer: chữ → CatBoost Encoder → số → lớp embedding → vector → SPA, GLU.

---

## 5. P2: Cần nhiều dữ liệu và Hình 1

DNN có **không gian giả thuyết lớn** (học ra được rất nhiều quy tắc), nên khi ít mẫu dễ chọn nhầm.

| Học sinh | Toán | SBD | Kết quả |
|---|---|---|---|
| An | 3 | 100 | Rớt |
| Bình | 6 | 201 | Đậu |
| Chi | 4 | 102 | Rớt |
| Dũng | 7 | 203 | Đậu |

`Toán ≥ 5` và `SBD lẻ` đều đúng 4/4. Bạn mới (Toán 8, SBD 104, thực tế đậu): chỉ quy tắc đầu đúng. Càng nhiều dữ liệu, càng ít quy tắc sai còn sống sót.

Bài gốc viết cần nhiều dữ liệu để đạt *robust performances* (hiệu năng tốt và ổn định), không phải "độ tự tin" của mô hình.

> "P2: DNN cần nhiều dữ liệu huấn luyện mới đạt hiệu năng tốt; khi dữ liệu ít, nó thường kém mô hình cây."

### Cách đọc Hình 1

1. **Tiêu đề:** tên tập; số trong ngoặc là số mẫu huấn luyện khi dùng 100%.
2. **Trục ngang:** % tập huấn luyện được đem ra train.
3. **Trục dọc:** điểm hiệu năng trên dữ liệu kiểm tra, càng cao càng tốt. Các mốc **không chia đều**.
4. **Legend:** XGBoost (xanh nhạt), CatBoost (xanh đậm) là cây; MLP (cam), SAINT (hồng), FT-Transformer (đỏ) là mạng nơ-ron.
5. **Lần theo từng đường** từ trái sang phải.
6. **So sánh:** theo chiều dọc (ai cao hơn), độ dốc (thêm dữ liệu lợi bao nhiêu), điểm giao nhau (khi nào đổi vị trí).

Ba biểu đồ **cùng nói về P2**, trên ba loại bài toán.

| Tập | Loại | Độ đo | Dẫn đầu ở 1% | Dẫn đầu ở 100% |
|---|---|---|---|---|
| higgs-small (63K) | Nhị phân | AUC | CatBoost ~70,8 | FT-Transformer ~80,5 |
| segmm-gpu (155K) | Hồi quy | −RMSE | XGBoost ~−0,023 | SAINT ~−0,016 |
| jannis (54K) | Đa lớp | Accuracy | XGBoost ~62,8 | FT-Transformer ~73,3 |

jannis chi tiết (ước lượng):

| Dữ liệu | Số mẫu xấp xỉ | XGBoost | FT-Transformer |
|---|---|---|---|
| 1% | 540 | 62,8 | 62,4 |
| 5% | 2.700 | 66,6 | 65,1 |
| 10% | 5.400 | 68,4 | 67,9 |
| 20% | 10.700 | 70,2 | 70,3 |
| 50% | 27.000 | 71,6 | 71,9 |
| 100% | 54.000 | 72,6 | 73,3 |

**Cẩn thận:** trục không chia đều (higgs-small: đoạn 79–81 bị phóng to khoảng 3 lần so với 71–79); không phải DNN nào cũng thắng khi đủ dữ liệu; trên segmm-gpu ở 100% XGBoost vẫn ngang hoặc nhỉnh hơn FT-Transformer; chỉ 3 tập, không có độ lệch chuẩn, không có ExcelFormer.

> "Cả ba đồ thị cho thấy: dữ liệu ít thì mô hình cây tốt hơn, dữ liệu càng nhiều thì mạng nơ-ron càng bứt lên. Đó là lý do tác giả đề xuất tạo thêm dữ liệu bằng Hid-Mix và Feat-Mix."

---

## 6. P3: Lời giải quá mượt

DNN thích đường dự đoán thay đổi từ từ, trong khi dữ liệu bảng thường nhảy đột ngột tại ngưỡng.

Quy tắc: liệu pháp phù hợp với tuổi 18 đến 60.

```
Thực tế                              DNN quá mượt
 1 |      ┌──────────┐                1 |         .----.
   |      │          │                  |      .-'      '-.
 0 |──────┘          └──────          0 |___.-'            '-.___
   +------18---------60---- Tuổi        +------18---------60---- Tuổi
```

| Tuổi | Đáp án | Cây | DNN quá mượt (xác suất) |
|---|---|---|---|
| 17 | 0 | 0 | 0,55 (sai) |
| 19 | 1 | 1 | 0,64 |
| 59 | 1 | 1 | 0,62 |
| 61 | 0 | 0 | 0,53 (sai) |

DNN **có thể** học đường gấp khúc nếu đủ dữ liệu, nhưng có xu hướng làm mượt. **Hình 3** của bài cho thấy ranh giới lởm chởm trên tập Higgs. Giải pháp: **GLU**.

> "P3: DNN có xu hướng dự đoán thay đổi từ từ, nên khó bắt được các ranh giới đột ngột và bất thường của dữ liệu bảng."

---

## 7. Mục 2: Công trình liên quan

### 2.1 Dự đoán dữ liệu bảng

| Hướng | Còn thiếu |
|---|---|
| GBDT (XGBoost) | Vẫn được ưa dùng, nhất là bảng nhỏ |
| Khối mạng mới cho tương tác đặc trưng | Chưa vượt GBDT |
| Mô phỏng cây (TabNet, Net-DNF, NODE) | Chưa vượt GBDT |
| Phương pháp truyền thống, chính quy hóa (Wide & Deep, DeepFM, TANGOS) | Chưa vượt GBDT |
| Biểu diễn đặc trưng (embedding, rời rạc hóa) | Chưa vượt GBDT |
| Tự giám sát, huấn luyện trước (XTab) | Khó chuyển giữa lĩnh vực; XTab cải thiện ít |
| TabPFN | Tốt khi phân loại bảng nhỏ; kém hiệu quả với bảng lớn và hồi quy |

### 2.2 Tăng cường dữ liệu

| Loại | Làm gì | Dùng khi nào | Ví dụ |
|---|---|---|---|
| Tiền xử lý | Đổi dạng dữ liệu | Huấn luyện và kiểm tra | CatBoost Encoder, quantile |
| Tăng cường dữ liệu | Thêm mẫu mới | Chỉ khi huấn luyện | Mixup, CutMix, Feat-Mix, Hid-Mix |
| Độ đo | Chấm điểm | Khi đánh giá | AUC, Accuracy, nRMSE |

**Vấn đề của Mixup (ví dụ trong bài):** trộn người 70 tuổi và 10 tuổi (đều không phù hợp) ra người 40 tuổi mang nhãn "không", trong khi người đó có thể phù hợp.

Hai mẫu, trộn 50/50:

| Mẫu | Toán | Văn | SBD | Chỗ ngồi | Đậu |
|---|---|---|---|---|---|
| A | 4 | 8 | 100 | 2 | 0 |
| B | 8 | 6 | 200 | 6 | 1 |

| Phương pháp | Trộn ở đâu | Cách trộn | Mẫu mới | Nhãn |
|---|---|---|---|---|
| Mixup | Đầu vào | Trung bình | (6, 7, 150, 4) | 0,5 |
| ManifoldMix | Tầng ẩn | Trung bình | [0,2; 0,8] và [0,6; 0,4] ra [0,4; 0,6] | 0,5 |
| CutMix (SAINT dùng) | Đầu vào | Tráo cột (lấy Toán, SBD từ A) | (4, 6, 100, 6) | 0,5 |
| Feat-Mix (đề xuất) | Đầu vào | Tráo cột, nhãn theo độ quan trọng (0,6; 0,3; 0,05; 0,05) | (4, 6, 100, 6) | 0,35 |
| Hid-Mix (đề xuất) | Embedding | Tráo chiều | [0,2; 0,8; 0,5; 0,1] và [0,9; 0,3; 0,7; 0,6] ra [0,2; 0,3; 0,5; 0,6] | 0,5 |

**Biến thể cho ảnh** (bài chỉ nhắc gộp; cách làm là kiến thức chung): AttentiveMix (vùng được chú ý nhất), SaliencyMix (vùng nổi bật nhất), ResizeMix (thu nhỏ ảnh rồi dán), PuzzleMix (tối ưu vị trí ghép). Không áp dụng trực tiếp cho bảng.

**Kadra và cộng sự:** thử nhiều kỹ thuật tăng cường cho MLP; chỉ hiệu quả trên ít tập, tốn công thử.

> "Đã có nhiều hướng cải tiến DNN cho dữ liệu bảng nhưng vẫn khó vượt mô hình cây, nhất là khi ít dữ liệu; còn các cách trộn dữ liệu từ thị giác máy tính lại không hợp với bảng."

---

## 8. Mục 3: ExcelFormer

```
Bảng ─► Tiền xử lý ─► Embedding ─► [ SPA ─► GLU ] × 3 ─► Đầu dự đoán ─► p
```

| Thành phần | Nhiệm vụ | Giải quyết |
|---|---|---|
| Embedding | Mỗi cột thành một vector (token) | |
| SPA | Các cột trao đổi thông tin có kiểm soát | P1 |
| GLU | Biến đổi từng vector | P3 |
| Đầu dự đoán | Ra kết quả | |

### 3.1 A. Semi-Permeable Attention (SPA)

`z' = softmax( ((z·Wq)(z·Wk)ᵀ ⊕ M) / √d ) (z·Wv)`

| Ký hiệu | Nghĩa |
|---|---|
| z | Bảng vector f cột × d chiều |
| Wq, Wk, Wv | Ma trận trọng số học được |
| M | Mặt nạ cố định: −∞ (cài đặt dùng −10⁵) nếu I(cột nhận) > I(cột gửi), ngược lại 0 |
| I(·) | Độ quan trọng, đo bằng mutual information |

Chỉ cột **quan trọng hơn** truyền cho cột **kém hơn**, chiều ngược bị chặn.

Độ quan trọng: Toán 0,6 > Văn 0,3 > SBD 0,05. Giá trị: Toán [6, 0], Văn [2, 4], SBD [10, 10].

| Cột nhận | Điểm (Toán, Văn, SBD) | Sau mặt nạ | Sau softmax | Đầu ra |
|---|---|---|---|---|
| Toán | 0, 1, 2 | 0, −∞, −∞ | 1; 0; 0 | [6, 0] |
| Văn | 1, 1, 2 | 1, 1, −∞ | 0,5; 0,5; 0 | [4, 2] |
| SBD | 1, 0, 0 | 1, 0, 0 | 0,58; 0,21; 0,21 | [6; 2,97] |

(Ví dụ bỏ qua đường tắt cộng thêm đầu vào.) Mặc định 32 đầu attention.

> "SPA chặn cột kém quan trọng truyền thông tin sang cột quan trọng hơn."

### 3.1 B. Khởi tạo giảm tương tác (IAI)

`Var(w) = γ · Var_prev(w)`, γ = 10⁻⁴, trung bình giữ bằng 0. Var_prev theo He hoặc Xavier. Áp dụng cho mọi tham số trong SPA.

Độ lệch chuẩn ví dụ: thường 0,1; IAI 0,1 × √10⁻⁴ = 0,001.

**Vì sao cần:** SPA chỉ chặn một chiều; các đường còn lại lúc đầu trộn theo trọng số ngẫu nhiên.

| Lúc mới bắt đầu (Văn = 5) | F (phần trộn) | Văn mới = Văn + F |
|---|---|---|
| Chỉ SPA | +3,2 | 8,2 |
| SPA + IAI | +0,032 | 5,032 |

Tương tác có ích lớn dần theo dữ liệu. Không bỏ hẳn vì tương tác vẫn cần thiết.

Khác ReZero, LayerScale: IAI làm nhỏ trực tiếp từng trọng số, không nhân cả nhánh với một hệ số học được.

| | SPA | IAI |
|---|---|---|
| Kiểm soát | Hướng nào được truyền | Mạnh bao nhiêu lúc đầu |
| Tính chất | Cố định suốt quá trình | Chỉ đặt lúc đầu |

> "SPA chỉ chặn một chiều, nên cần thêm IAI để lúc đầu các cột gần như không trộn với nhau; mô hình chỉ tăng tương tác khi dữ liệu cho thấy có ích."

### 3.2 GLU

**FFN làm gì:** attention trộn giữa các cột; FFN biến đổi vector của từng cột, không trộn cột.

| | Công thức |
|---|---|
| FFN thường | z' = Linear1(ReLU(Linear2(z))) |
| GLU | z' = tanh(Linear1(z)) ⊙ Linear2(z) |

Đều 2 lớp kết nối đầy đủ nên chi phí tương đương. GLU chuẩn dùng sigmoid; bài dùng tanh vì dễ tối ưu hơn.

Với z = [2; −1], các lớp tuyến tính giữ nguyên số: FFN (ReLU) cho [2; 0]; GLU cho [1,93; 0,76].

Sức uốn: `tanh(x − 5) × (x − 8)`:

| x | Kết quả |
|---|---|
| 3 | 4,82 |
| 6,5 | −1,36 |
| 10 | 2,00 |

Đổi dấu hai lần; FFN chỉ một nơ-ron ẩn đổi dấu nhiều nhất một lần (FFN nhiều nơ-ron vẫn làm được).

**GLU ở lớp embedding:** `zᵢ = tanh(fᵢ·Wᵢ,₁ + bᵢ,₁) ⊙ (fᵢ·Wᵢ,₂ + bᵢ,₂)`. Ví dụ: tanh([1; −0,5]) = [0,76; −0,46], nhân với [3; 1] ra [2,28; −0,46].

**Lưu ý:** bài không chứng minh bằng lý thuyết rằng GLU khớp ranh giới bất thường tốt hơn, chỉ có thực nghiệm. GLU không phải ý mới của tác giả.

> "FFN xử lý riêng vector của từng cột sau attention. Tác giả thay nó bằng GLU vì phép nhân hai nhánh giúp mô hình linh hoạt hơn, kết quả tốt hơn mà chi phí gần như không đổi."

### 3.3 A. Tiền xử lý

**Cột số: quantile transformation** (dựa vào thứ hạng)

| Thu nhập (triệu) | 5 | 6 | 7 | 8 | 100 |
|---|---|---|---|---|---|
| Co giãn thường (x − 5)/95 | 0 | 0,01 | 0,02 | 0,03 | 1 |
| Quantile | 0 | 0,25 | 0,5 | 0,75 | 1 |

Giá trị mới: 6,5 ra 0,375; 200 ra 1. Thư viện còn có thể đổi tiếp sang phân phối chuẩn; bài không nói chọn kiểu nào.

**Cột phân loại: CatBoost Encoder**

`số = (tổng nhãn của nhóm + trung bình chung) / (số mẫu của nhóm + 1)`

Khi huấn luyện chỉ tính trên các dòng phía trên (trung bình chung 0,5):

| Dòng | Trường | Đậu | Tính | Số |
|---|---|---|---|---|
| 1 | A | 0 | (0 + 0,5)/1 | 0,50 |
| 2 | B | 1 | (0 + 0,5)/1 | 0,50 |
| 3 | A | 0 | (0 + 0,5)/2 | 0,25 |
| 4 | B | 1 | (1 + 0,5)/2 | 0,75 |

Khi kiểm tra dùng toàn bộ tập huấn luyện: A = 0,17; B = 0,83; giá trị chưa gặp = 0,50. Chỉ nhìn dòng phía trên để tránh **rò rỉ nhãn**. Không đặt A = 1, B = 2 vì sẽ tạo thứ tự giả.

> "Cột số được đổi theo thứ hạng để giá trị bất thường không làm lệch dữ liệu; cột chữ được thay bằng trung bình nhãn của từng nhóm, tính sao cho không lộ đáp án."

### 3.3 B. Đầu dự đoán

`p = φ(Linear_d(P-ReLU(Linear_f(z^(L)))))`

| Bước | Làm gì | Kích thước |
|---|---|---|
| z^(L) | Đầu ra khối cuối | f × d |
| Linear_f | Gộp thông tin các cột | C × d |
| P-ReLU | Số âm nhân hệ số học được | C × d |
| Linear_d | Nén chiều vector | C |
| φ | Ra kết quả | C |

Ví dụ: Toán [2; 1], Văn [1; −1], SBD [0; 3].

| Bước | Tính | Kết quả |
|---|---|---|
| Linear_f | 1×Toán + 0,5×Văn − 0,5×SBD | [2,5; −1] |
| P-ReLU (0,25) | −1 × 0,25 | [2,5; −0,25] |
| Linear_d | 1×2,5 + 2×(−0,25) − 1 | 1,0 |
| sigmoid | sigmoid(1,0) | 0,73 (đậu) |

| Bài toán | C | φ |
|---|---|---|
| Nhị phân | 1 | sigmoid |
| Đa lớp | Số lớp | softmax, ví dụ [2; 1; 0] ra [0,67; 0,24; 0,09] |
| Hồi quy | 1 | sigmoid (theo bài báo, bất thường và không được giải thích) |

> "Trước khi vào mô hình, cột số được biến đổi quantile và cột chữ được mã hóa bằng CatBoost Encoder; cuối cùng đầu dự đoán gộp thông tin giữa các cột, nén vector và cho ra kết quả."

---

## 9. Mục 4: Tăng cường dữ liệu

Mixup ép mô hình thay đổi tuyến tính giữa hai mẫu, trái với ranh giới bất thường (Hình 3). λ được lấy ngẫu nhiên từ phân phối Beta(α, α).

### Hid-Mix: tráo chiều embedding

`z_m = S_H ⊙ z₁ + (1 − S_H) ⊙ z₂`, `y_m = λ·y₁ + (1 − λ)·y₂`

d = 4, λ = 0,75: lấy 3 chiều từ mẫu 1.

| | Chiều 1 | Chiều 2 | Chiều 3 | Chiều 4 | Nhãn |
|---|---|---|---|---|---|
| Mẫu 1 | **0,2** | **0,8** | **0,5** | 0,1 | 0 |
| Mẫu 2 | 0,9 | 0,3 | 0,7 | **0,6** | 1 |
| Mẫu mới | 0,2 | 0,8 | 0,5 | 0,6 | 0,25 |

Mọi cột tráo ở cùng vị trí chiều. Tác giả cho rằng nó hoạt động giống bagging, giúp giảm nhiễu.

### Feat-Mix: tráo cột, nhãn theo độ quan trọng

`x_m = s_F ⊙ x₁ + (1 − s_F) ⊙ x₂`, `y_m = Λ·y₁ + (1 − Λ)·y₂`

Λ = tổng độ quan trọng các cột lấy từ mẫu 1 / tổng độ quan trọng mọi cột.

| | Toán (0,6) | Văn (0,3) | SBD (0,05) | Chỗ (0,05) | Nhãn |
|---|---|---|---|---|---|
| Mẫu 1 | **4** | 8 | **100** | 2 | 0 |
| Mẫu 2 | 8 | **6** | 200 | **6** | 1 |
| Mẫu mới | 4 | 6 | 100 | 6 | Λ = 0,65, nhãn 0,35 |

Nếu bỏ độ quan trọng, Feat-Mix giống CutMix. Tác giả cho rằng Feat-Mix cũng khuyến khích ít tương tác đặc trưng.

---

## 10. Mục 5: Huấn luyện và hàm mất mát

Có thể dùng nối tiếp (Feat-Mix, embedding, Hid-Mix) hoặc riêng; trên mỗi tập tác giả chỉ dùng một cách.

| Bài toán | Hàm mất mát | Ví dụ |
|---|---|---|
| Phân loại | Cross-entropy | Đoán 0,73, nhãn 1: 0,31. Nhãn trộn 0,35: 0,96 |
| Hồi quy | MSE | Đoán 7,5, thật 8: 0,25 |

---

## 11. Mục 6: Thực nghiệm

### 6.1 Thiết lập

| Mục | Giá trị |
|---|---|
| Kiến trúc | L = 3, d = 256, 32 đầu attention (Mục 3.1), dropout 0,3 trên attention |
| Huấn luyện | AdamW, tốc độ học 10⁻⁴, không weight decay, α_H = α_F = 0,5, dừng sớm patience 32 |
| Dữ liệu | 96 bảng nhỏ (dưới 10.000 mẫu, bộ Taptap), 21 bảng lớn (đến 581.835 mẫu) |
| Chia dữ liệu | 80% train, 20% test; lấy 20% của train làm validation (1.000 mẫu: 640 / 160 / 200) |
| Tinh chỉnh | Optuna. Mix Tuned: chỉ phần trộn. Fully Tuned: tất cả |
| So sánh | XGBoost, CatBoost, FTT, SAINT, MLP, DCN v2, AutoInt, TabPFN, TransTab, XTab |
| Độ đo | AUC, ACC, nRMSE; tổng hợp bằng hạng trung bình |

Ví dụ hạng trung bình:

| Mô hình | Tập 1 | Tập 2 | Hạng TB |
|---|---|---|---|
| A | 1 | 2 | 1,5 |
| B | 2 | 1 | 1,5 |
| C | 3 | 3 | 3 |

### 6.2 Kết quả chính (hạng càng thấp càng tốt)

**Bảng 1: 96 tập nhỏ**

| Cấu hình ExcelFormer | ExcelFormer | XGBoost đã tinh chỉnh |
|---|---|---|
| Không tăng cường (tinh chỉnh) | 4,11 | 4,20 |
| Feat-Mix (mặc định) | 3,91 | 4,21 |
| Hid-Mix (mặc định) | 3,62 | 4,29 |
| Mix Tuned | 3,20 | 4,34 |
| Fully Tuned | 3,41 | 4,28 |

**Bảng 2: 21 tập lớn**

| Mô hình | Hạng |
|---|---|
| XGBoost (mặc định) | 8,52 |
| CatBoost (mặc định) | 7,52 |
| FTT (mặc định) | 6,71 |
| ExcelFormer Feat-Mix (mặc định) | 6,62 |
| ExcelFormer Hid-Mix (mặc định) | 4,76 |
| XGBoost (tinh chỉnh) | 4,29 |
| CatBoost (tinh chỉnh) | 6,24 |
| FTT (tinh chỉnh) | 5,19 |
| ExcelFormer Mix Tuned | 2,38 |
| ExcelFormer Fully Tuned | 2,05 |

Ví dụ từng tập (Bảng 15), Hid-Mix mặc định so với XGBoost tinh chỉnh:

| Tập | ExcelFormer | XGBoost | Bên thắng |
|---|---|---|---|
| pol (−RMSE) | −2,862 | −4,331 | ExcelFormer |
| road-safety (Accuracy %) | 88,15 | 90,48 | XGBoost |

### 6.3 Có "chắc ăn" không? (Bảng 3)

| Nhóm | Hid-Mix (mặc định) | Đối thủ tốt nhất | Mix Tuned |
|---|---|---|---|
| Phân loại | 3,88 | TabPFN 4,01 | 3,78 |
| Hồi quy | 3,81 | XGBoost 3,43 | 3,17 |
| Từ 16 cột trở lên | 3,62 | CatBoost 4,17 | 3,17 |

Mix Tuned đứng đầu mọi nhóm. Hid-Mix mặc định đứng đầu mọi nhóm trừ hồi quy.

### 6.4 Ablation

**Bảng 4** (không tăng cường dữ liệu):

| Cấu hình | Hạng (± độ lệch chuẩn) |
|---|---|
| Gốc | 4,31 ± 0,94 |
| + IAI | 3,87 ± 1,58 |
| + SPA | 3,73 ± 2,04 |
| + GLU | 3,71 ± 1,52 |
| + SPA + IAI | 2,45 ± 1,60 |
| + SPA + IAI + GLU | 2,31 ± 1,46 |

**Bảng 5** (hạng tính riêng cho từng kiến trúc):

| Tăng cường | FT-Transformer | ExcelFormer |
|---|---|---|
| Không | 3,28 | 3,68 |
| Mixup | 3,80 | 3,46 |
| CutMix | 2,91 | 2,88 |
| Feat-Mix | 2,50 | 2,38 |
| Hid-Mix | 2,24 | 2,36 |

---

## 12. Mục 7: Kết luận

SPA + IAI, GLU, Hid-Mix và Feat-Mix tạo nên ExcelFormer, có kích thước tương đương các Transformer cho bảng trước đây và được tác giả cho là vượt GBDT và DNN mà không cần tinh chỉnh.

---

## 13. Phụ lục

### A. Feat-Mix so với CutMix (Bảng 6, thêm cột nhiễu Gaussian)

| Tập (AUC) | CutMix: sạch → nhiễu | Feat-Mix: sạch → nhiễu |
|---|---|---|
| Breast | 0,702 → 0,688 | 0,713 → 0,700 |
| Diabetes | 0,822 → 0,809 | 0,837 → 0,834 |
| Campus | 0,972 → 0,938 | 0,980 → 0,969 |

Trên cả 6 tập của bảng, Feat-Mix cao hơn CutMix và nhìn chung giảm ít hơn.

### B. Thử xoay dữ liệu (Hình 5)

Dùng các tập phân loại nhị phân toàn cột số, dưới 300 mẫu, thêm cột nhiễu Gaussian. Trung vị ước lượng từ Hình 5a:

| Mô hình | Không xoay | Có xoay | Mức giảm |
|---|---|---|---|
| XGBoost | ~0,84 | ~0,72 | ~0,12 |
| CatBoost | ~0,87 | ~0,74 | ~0,13 |
| ExcelFormer (không tăng cường) | ~0,86 | ~0,79 | ~0,07 |
| FT-Transformer | ~0,84 | ~0,80 | ~0,04 |

Cây giảm mạnh nhất. ExcelFormer giảm nhiều hơn FTT, tức dựa vào từng cột nhiều hơn.

### C. Không gian tinh chỉnh (Bảng 8–10)

ExcelFormer: số tầng 2–5, d ∈ {64, 128, 256}, số đầu ∈ {4, 8, 16, 32}, dropout 0–0,5, tốc độ học, weight decay, kiểu trộn và α; 50 lần. XGBoost và CatBoost: tối đa 4096 cây, bảng ghi 500 lần tinh chỉnh.

### D. Thời gian phát triển (Bảng 7, giây)

| Mô hình | eye | california | house | jannis | higgs-small | Trung bình |
|---|---|---|---|---|---|---|
| XGBoost (tinh chỉnh) | 699,92 | 325,48 | 238,95 | 2260,57 | 425,67 | 790,12 |
| CatBoost (tinh chỉnh) | 1241,43 | 589,10 | 387,77 | 4100,39 | 714,53 | 1406,64 |
| ExcelFormer (mặc định) | 39,29 | 51,80 | 59,41 | 166,57 | 160,48 | 95,51 |

Bài cũng nói so với FTT, ExcelFormer chỉ cần khoảng 1/100 đến 1/50 thời gian phát triển.

### E. Cách tính độ đo

- **Độ quan trọng cột:** hàm `mutual_info_classif` và `mutual_info_regression` của sklearn. Bài gọi là mutual information chuẩn hóa; theo kiến thức chung, hai hàm này trả về giá trị chưa chuẩn hóa.
- **AUC chuẩn hóa trung bình:** trong mỗi tập, (điểm − nhỏ nhất) / (lớn nhất − nhỏ nhất). Ví dụ 0,80; 0,85; 0,90 ra 0; 0,5; 1. Sau đó lấy trung bình qua các tập.
- **Hạng:** 5 lần chạy với seed khác nhau, lấy trung bình rồi xếp hạng.

### F, G. Dữ liệu và kết quả chi tiết

Bảng 11–13 mô tả 117 tập; Bảng 14–15 ghi điểm từng tập.

---

## 14. Điểm cần cẩn thận và hỏi đáp

| Vấn đề | Chi tiết |
|---|---|
| Chiều của SPA | Phần giới thiệu nói cột quan trọng thu thập thông tin từ cột kém; Công thức 2 và Mục 3.1 nói ngược lại. Theo công thức |
| "Không cần tinh chỉnh" | Bảng lớn: mặc định tốt nhất 4,76 thua XGBoost tinh chỉnh 4,29; Feat-Mix mặc định 6,62 thua cả ba đối thủ đã tinh chỉnh |
| Chọn Hid-Mix hay Feat-Mix | Cũng là một lựa chọn cần tinh chỉnh |
| Lợi thế khi không tăng cường | Nhỏ: 4,11 so với 4,20, độ lệch chuẩn khoảng 2,7 |
| Dữ liệu trùng | Có vẻ trùng trong 96 tập nhỏ (suy ra từ tên, kích thước, điểm gần nhau): Audit Data hai lần, Estonia hai lần, ba biến thể Pima |
| Mixup "có hại" | Hại trên FTT (3,80 so với 3,28), nhưng trên ExcelFormer tốt hơn không dùng (3,46 so với 3,68) |
| Số lần tinh chỉnh | Mục 6.1 nói bảng nhỏ 50 lần, Bảng 9–10 ghi 500; chưa rõ |
| Nhanh hơn 8–15 lần | Là tỉ số trung bình; riêng higgs-small khoảng 2,7–4,5 lần |
| Lỗi nhỏ | "GRU" phải là GLU (6.1); sigmoid cho hồi quy (3.3); Hình 5 không khớp chú thích (AUC và accuracy, 15 và 20 seed) |
| Lọc cột trước | Không thấy bài so sánh với cách chọn đặc trưng trước; có thể thử trong demo |

**Câu hỏi thường gặp**

- **Xoay để làm gì?** Chỉ để kiểm chứng; khi sử dụng không xoay.
- **Sao không bỏ cột vô ích?** Không phải lúc nào cũng biết; có cột chỉ hữu ích khi đi cùng cột khác.
- **Cột chữ thì sao?** CatBoost Encoder đổi thành số trước.
- **XGBoost, CatBoost có phải mạng nơ-ron?** Không, là GBDT.

---

## 15. Lỗi trong bản dịch tiếng Việt

File `ai-4a559e01-dc85-4112-a87b-87c8dfe290ef.pdf` có vẻ là bản dịch máy. Nên dùng bản tiếng Anh `2301.02819v4.pdf` cho số liệu và thuật ngữ.

| Gốc | Bản dịch |
|---|---|
| SAINT | "THÁNH" |
| Cat (CatBoost) | "Mèo" |
| Model | "Người mẫu" |
| Mixup | "Sự nhầm lẫn" |
| FT-Transformer | "Máy biến áp FT" |
| Weight decay | "Giảm cân" |
| Why is Feat-Mix superior (Phụ lục A) | Thành câu hỏi về bản phối âm thanh |

Nên sửa thêm: "giải pháp chắc chắn" thành "lựa chọn chắc ăn"; "khả năng phù hợp" thành "khả năng khớp dữ liệu". Một số gạch chân trong bảng và nhãn trong hình bị đặt sai chỗ.

---

## 16. Giải thích chi tiết

43 lần giải thích riêng, sắp theo chủ đề. Số ví dụ là giả định (trừ khi ghi rõ lấy từ bài báo), có thể khác nhau giữa các mục, và một số ý lặp lại các phần trên.

### A. Tổng quan bài báo

#### 1. Đọc toàn bài lần đầu

Đã đọc cả hai file PDF, mỗi file 18 trang. `2301.02819v4.pdf` là bài báo tiếng Anh, còn `ai-4a559e01-….pdf` là bản dịch tiếng Việt có vẻ do máy tạo. Các kết quả chi tiết theo từng tập (Bảng 14) rất nhỏ trên ảnh trang, nên chưa được kiểm tra từng số.

##### Bài báo
**ExcelFormer: Can a DNN be a *Sure Bet* for Tabular Prediction?** (Chen, Yan và cộng sự, arXiv v4, tháng 5/2024, trình bày theo mẫu KDD '24)

**Mục tiêu:** một mô hình học sâu hoạt động tốt trên nhiều tập dữ liệu bảng mà cần ít hoặc không cần tinh chỉnh.

| Vấn đề của mô hình sâu cho bảng | Cách khắc phục đề xuất |
|---|---|
| P1: Bất biến xoay nên nhạy với đặc trưng ít thông tin | **Attention bán thấm (SPA)**: mặt nạ dựa trên mutual information chặn một đặc trưng nhận thông tin từ đặc trưng kém thông tin hơn. Trọng số attention cũng bắt đầu gần 0 (phương sai nhân γ = 10⁻⁴). |
| P2: Cần nhiều dữ liệu | **Hid-Mix** tráo chiều embedding giữa hai mẫu. **Feat-Mix** tráo đặc trưng và tính trọng số nhãn theo độ quan trọng. |
| P3: Ranh giới quyết định quá mượt | Lớp **GLU** dùng tanh thay mạng truyền thẳng của Transformer. |

**Thiết lập:** 96 tập nhỏ (dưới 10 nghìn mẫu) và 21 tập lớn hơn, so bằng hạng trung bình (thấp hơn là tốt hơn) qua 5 seed.

**Kết quả chính**
- **Tập nhỏ:** ExcelFormer đứng đầu trong mọi so sánh. Mix Tuned đạt 3,20 so với 4,34 của XGBoost đã tinh chỉnh; Hid-Mix mặc định đạt 3,62 so với 4,29.
- **Tập lớn:** bản Fully Tuned tốt nhất (2,05), tiếp theo là Mix Tuned (2,38).
- **Ablation:** hạng cải thiện từ 4,31 (gốc) xuống 2,31 khi kết hợp SPA, khởi tạo và GLU.
- **Tăng cường dữ liệu:** Feat-Mix và Hid-Mix hơn Mixup và CutMix trên cả hai kiến trúc được thử.

##### Điểm đáng đặt câu hỏi
1. **Chiều của SPA mâu thuẫn.** Phần giới thiệu nói đặc trưng giàu thông tin thu thập thông tin từ đặc trưng kém hơn. Công thức 2 và Mục 3.1 nói ngược lại.
2. **Tuyên bố "không cần tinh chỉnh" bị nói quá với tập lớn.** XGBoost đã tinh chỉnh (4,29) hơn Hid-Mix mặc định (4,76), và Feat-Mix mặc định (6,62) thua cả ba đối thủ đã tinh chỉnh. Chọn giữa hai cách trộn cũng là một dạng tinh chỉnh.
3. **Một số trong 96 tập có vẻ trùng lặp.** Ví dụ Audit Data (liệt kê hai lần), danh sách hành khách Estonia (hai lần) và ba biến thể Pima diabetes cùng kích thước. Điều này có thể làm lệch hạng trung bình.
4. **Lợi thế khi không tăng cường dữ liệu là nhỏ:** 4,11 so với 4,20 của XGBoost, độ lệch chuẩn khoảng 2,7.
5. **Có các lỗi nhỏ.** Viết "GRU" ở chỗ phải là GLU (6.1), nêu sigmoid làm hàm đầu ra cho hồi quy (3.3), và Hình 5 không khớp chú thích (AUC và accuracy, 15 và 20 seed).

##### Bản dịch tiếng Việt
Nên dùng bản tiếng Anh cho thuật ngữ và định dạng bảng. Bản dịch có lỗi nghiêm trọng:

| Gốc | Bị dịch thành (nghĩa) |
|---|---|
| SAINT | "THÁNH" (vị thánh) |
| Cat (CatBoost) | "Mèo" (con vật) |
| Model | "Người mẫu" (người mẫu thời trang) |
| Mixup | "Sự nhầm lẫn" |
| FT-Transformer | "Máy biến áp FT" (thiết bị điện) |
| Weight decay | "Giảm cân" |
| Phụ lục A, "Why is Feat-Mix superior…" | câu hỏi về một bản phối âm thanh cao cấp |

Một số gạch chân và nhãn trong bảng, hình cũng bị đặt sai chỗ hoặc chồng lên nhau.

#### 2. Giải thích phần tóm tắt

##### Ý chính trong một câu
Nhóm tác giả muốn tạo ra một mô hình học sâu **"chắc ăn" (sure bet)** cho dữ liệu dạng bảng: hoạt động tốt trên nhiều loại bảng mà người dùng không cần tinh chỉnh phức tạp.

##### 1. Bối cảnh
- **Dữ liệu dạng bảng** gồm hàng là mẫu, cột là đặc trưng, ví dụ hồ sơ bệnh nhân hay giao dịch ngân hàng.
- Mỗi người tạo bảng theo cách riêng: chọn cột chủ quan, có cột thừa hoặc nhiễu, và muốn dự đoán những mục tiêu khác nhau.

##### 2. Vấn đề
Hai họ mô hình phổ biến là **GBDT** (XGBoost, CatBoost) và **mạng nơ-ron sâu (DNN)**. Người dùng không chuyên gặp hai khó khăn:
1. **Khó chọn mô hình**, vì mỗi mô hình hợp với một kiểu dữ liệu.
2. **Phải tìm siêu tham số** (các thiết lập chọn trước khi huấn luyện, như tốc độ học hay số tầng), nếu không kết quả sẽ kém.

##### 3. Ba nhược điểm của DNN và cách giải quyết

| Nhược điểm | Hiểu đơn giản | Giải pháp |
|---|---|---|
| **P1.** Thiếu tính biến đổi xoay | DNN không tận dụng việc mỗi cột có ý nghĩa riêng, nên dễ bị cột vô ích làm nhiễu | **Attention bán thấm (SPA)**: cột ít thông tin không được truyền thông tin sang cột quan trọng hơn |
| **P2.** Cần nhiều dữ liệu | Ít mẫu thì DNN thường kém GBDT | **Hid-Mix, Feat-Mix**: trộn hai mẫu để tạo mẫu huấn luyện mới |
| **P3.** Lời giải quá mượt | Khó học các ranh giới quyết định gấp khúc, bất thường | **GLU**: thay mạng truyền thẳng trong Transformer, giúp khớp dữ liệu tốt hơn |

**Về "bất biến xoay":** "xoay" dữ liệu nghĩa là trộn các cột thành tổ hợp mới, ví dụ gộp *tuổi* và *thu nhập* thành các cột pha trộn. Thuật toán bất biến xoay học trên bảng đã trộn cũng tốt như trên bảng gốc, tức là nó không dựa vào ý nghĩa riêng của từng cột. Cây quyết định thì khác, vì nó chia dữ liệu theo từng cột. Do đó mục tiêu của bài báo là **phá vỡ** tính bất biến này.

##### 4. Kết quả
Theo tác giả, ExcelFormer vượt các phương pháp trước trên nhiều bài toán, và dùng được mà không cần tinh chỉnh phức tạp.

**Lưu ý khi hỏi đáp:** ý "không cần tinh chỉnh" đúng nhất với 96 bảng nhỏ. Trên 21 bảng lớn, XGBoost đã tinh chỉnh (hạng trung bình 4,29) vẫn tốt hơn ExcelFormer dùng Hid-Mix với tham số mặc định (4,76). Hạng càng thấp càng tốt.

##### Vài chỗ trong bản dịch nên sửa
- "giải pháp chắc chắn" → **"lựa chọn chắc ăn"**
- "khả năng phù hợp của mô hình" → **"khả năng khớp dữ liệu (model fitting)"**
- "mạng nơ-ron truyền thẳng có chú ý" ở đây chính là lớp **GLU**

#### 3. Phần tóm tắt: ví dụ cụ thể

Mình dùng một bài toán xuyên suốt: **dự đoán một liệu pháp có phù hợp với bệnh nhân không** (1 = phù hợp, 0 = không). Số liệu dưới đây là **giả định để minh họa**, trừ phần cuối lấy từ bài báo.

| Bệnh nhân | Tuổi | Huyết áp | Giới tính | Mã hồ sơ | Phù hợp? |
|---|---|---|---|---|---|
| A | 70 | 150 | Nam | A017 | 0 |
| B | 10 | 110 | Nam | B203 | 0 |
| C | 45 | 130 | Nữ | C981 | 1 |

Đây là **dữ liệu dạng bảng**. Cột "Mã hồ sơ" gần như vô ích cho việc dự đoán.

##### P1: Biến đổi xoay và SPA
Xoay hai cột *Tuổi* và *Huyết áp* một góc 45°:

- cột mới 1 = (Tuổi + Huyết áp) / √2
- cột mới 2 = (Huyết áp − Tuổi) / √2

Bệnh nhân A từ (70, 150) thành (155,6; 56,6). Quy tắc đơn giản "Tuổi > 60 thì không phù hợp" giờ bị chia ra cả hai cột. Mô hình bất biến xoay học hai bảng khó như nhau, nghĩa là nó không được lợi gì từ việc bảng gốc có sẵn cột "Tuổi" rõ ràng.

**SPA:** giả sử độ quan trọng là Tuổi > Huyết áp > Giới tính > Mã hồ sơ.

| Cột nhận ↓ / Cột gửi → | Tuổi | Huyết áp | Giới tính | Mã hồ sơ |
|---|---|---|---|---|
| **Tuổi** | ✅ | ❌ | ❌ | ❌ |
| **Huyết áp** | ✅ | ✅ | ❌ | ❌ |
| **Giới tính** | ✅ | ✅ | ✅ | ❌ |
| **Mã hồ sơ** | ✅ | ✅ | ✅ | ✅ |

"Mã hồ sơ" được nhận thông tin từ mọi cột, nhưng không làm nhiễu được cột nào khác trong bước attention.

##### P2: Tạo thêm dữ liệu
**Vì sao Mixup thường không ổn:** trộn đôi A (70 tuổi) và B (10 tuổi) ra người **40 tuổi** với nhãn **0**, vì cả hai đều là 0. Nhưng người 40 tuổi có thể lại phù hợp, nên mẫu mới dạy sai.

**Feat-Mix** (đổi nguyên cột giữa A và C), độ quan trọng lần lượt là 0,5; 0,3; 0,15; 0,05:

- Lấy *Tuổi* và *Mã hồ sơ* từ A, hai cột còn lại từ C.
- Mẫu mới: **(70, 130, Nữ, A017)**
- Tỉ trọng của A = 0,5 + 0,05 = 0,55
- Nhãn mới = 0,55 × 0 + 0,45 × 1 = **0,45**

Nếu dùng CutMix (chỉ đếm số cột), nhãn là 0,5.

**Hid-Mix** (trộn trên vector embedding). Giả sử "Tuổi" được mã hóa thành 4 số:

- A: [**0,2**; 0,8; **0,5**; 0,1]
- C: [0,9; **0,3**; 0,7; **0,6**]
- Mẫu mới: [0,2; 0,3; 0,5; 0,6]
- Mỗi bên góp một nửa, nên nhãn = **0,5**

Các cột khác cũng đổi ở đúng những vị trí đó.

##### P3: Lời giải quá mượt và GLU
Giả sử quy tắc thật là chỉ người từ 18 đến 60 tuổi mới phù hợp. Kết quả đổi đột ngột giữa tuổi 60 và 61. Mô hình quá mượt có thể đoán cả hai khoảng 0,5, trong khi cây quyết định cắt đúng tại ngưỡng.

**GLU** tính `tanh(a) × b`, trong đó một nhánh làm "van" điều chỉnh nhánh kia. Với b = 2:

| a | Kết quả |
|---|---|
| 3 | ≈ 1,99 (cho qua gần hết) |
| 0 | 0 (chặn lại) |
| −3 | ≈ −1,99 (đảo dấu) |

##### Ví dụ thật từ bài báo (Bảng 15 và 7)
So ExcelFormer Hid-Mix **mặc định** với XGBoost **đã tinh chỉnh**:

| Tập dữ liệu | ExcelFormer | XGBoost | Bên thắng |
|---|---|---|---|
| pol (−RMSE, càng cao càng tốt) | −2,862 | −4,331 | ExcelFormer |
| road-safety (độ chính xác, %) | 88,15 | 90,48 | XGBoost |

Về thời gian phát triển trung bình trên 5 tập dữ liệu: XGBoost tinh chỉnh mất khoảng **790 giây**, ExcelFormer mặc định khoảng **96 giây**.

#### 4. Phát biểu bài toán

Mình hiểu là bạn muốn nói về **phát biểu bài toán** (mục 2.1, **15 điểm**). Bài báo giải quyết **dự đoán trên dữ liệu dạng bảng, học có giám sát**.

##### Đầu vào, đầu ra

| | Nội dung | Ví dụ |
|---|---|---|
| **Cho trước** | Bảng huấn luyện đã có đáp án | Hồ sơ học sinh kèm kết quả |
| **Đầu vào** | Một hàng gồm *f* cột, dạng **số** hoặc **phân loại** | Toán = 3, Văn = 5, Trường = A |
| **Đầu ra** | Nhãn dự đoán | Đậu / Rớt |

```
(Toán=3, Văn=5, Trường=A) ──► [ Mô hình F ] ──► Rớt
         x                                        y
```

##### Ba loại tác vụ

| Loại | Đầu ra | Ví dụ | Độ đo |
|---|---|---|---|
| Phân loại nhị phân | 2 lớp | Đậu / Rớt | AUC |
| Phân loại đa lớp | Nhiều lớp | Giỏi / Khá / Trung bình | Accuracy |
| Hồi quy | Một số thực | Điểm cuối kỳ = 7,25 | nRMSE (−RMSE) |

Cả ba độ đo: **càng cao càng tốt**.

##### Mục tiêu của bài báo
Một mô hình học sâu **"chắc ăn"**:
- Tốt trên **nhiều loại bảng** (nhỏ, lớn, ít cột, nhiều cột)
- **Không cần tinh chỉnh nặng**

##### Phạm vi
Bài toán chỉ xét cột **số** và cột **phân loại**. **Văn bản dài không được đề cập.**

##### Một câu để nói
> "Cho một bảng dữ liệu đã có nhãn, cần học một mô hình dự đoán nhãn cho hàng mới, sao cho mô hình hoạt động tốt trên nhiều loại bảng mà không cần tinh chỉnh phức tạp."

#### 5. Mục 1: Giới thiệu

##### Phần Giới thiệu (Mục 1 của bài báo)

###### 1. Bối cảnh
Dữ liệu bảng có ở khắp nơi: **y tế** (thử nghiệm lâm sàng), **thị trường**, **tài chính** (rủi ro).

| Ảnh, văn bản | Dữ liệu bảng |
|---|---|
| Các tập dữ liệu có cấu trúc khá giống nhau | Mỗi bảng một kiểu, không có chuẩn chung |
| Ví dụ: ảnh nào cũng là lưới điểm ảnh | Ví dụ: bảng bệnh viện và bảng ngân hàng có cột khác hẳn nhau |

Bảng do **người dùng thông thường** tạo, nên cột được thêm bớt tùy ý, có thể **thiếu thông tin** hoặc **nhiễu**.

###### 2. Khó khăn
- Phải **tìm siêu tham số** tốn kém cho từng tập dữ liệu.
- **Không có cách chung** để chọn mô hình.

###### 3. Mục tiêu
Thiết kế một DNN **"chắc ăn"** cho nhiều loại bảng.

###### 4. Ba nhược điểm và giải pháp

| Nhược điểm | Giải pháp |
|---|---|
| **P1:** Thiếu tính biến đổi xoay | SPA + khởi tạo giảm tương tác |
| **P2:** Cần nhiều dữ liệu (tác giả coi là **trở ngại chính**) | Feat-Mix, Hid-Mix |
| **P3:** Lời giải quá mượt | GLU |

###### 5. Đóng góp tác giả tuyên bố
1. Vượt GBDT và DNN trên cả bảng **nhỏ** lẫn **lớn**.
2. Ổn định theo **số cột, kích thước, loại tác vụ**.
3. Dùng **tham số cố định** vẫn tốt, tiết kiệm thời gian.

##### Hai chỗ cần cẩn thận
- **Phần giới thiệu viết ngược về SPA:** nói cột quan trọng *thu thập* thông tin từ cột kém quan trọng. **Công thức 2** thì ngược lại: cột quan trọng **truyền** cho cột kém. Hãy theo công thức.
- **Ý 3:** trên 21 bảng lớn, XGBoost đã tinh chỉnh vẫn hơn bản mặc định tốt nhất (4,29 so với 4,76).

##### Bài nói khoảng 40 giây
> "Dữ liệu bảng rất phổ biến, nhưng mỗi bảng một kiểu, thường có cột thiếu hoặc nhiễu. Người dùng vì vậy khó chọn mô hình và tốn nhiều công tinh chỉnh. Nhóm tác giả muốn có một mạng nơ-ron 'chắc ăn', bằng cách giải quyết ba nhược điểm: không tận dụng ý nghĩa riêng của từng cột, cần nhiều dữ liệu, và dự đoán quá mượt."

---

### B. Khái niệm nền

#### 6. DNN là gì

##### DNN là gì?
**DNN (Deep Neural Network, mạng nơ-ron sâu)** là mô hình gồm **nhiều lớp** phép tính nối tiếp, tự **học trọng số** từ dữ liệu. "Sâu" nghĩa là có nhiều lớp.

##### 1. Một nơ-ron làm gì?
**Nhân trọng số → cộng lại → đưa qua một hàm.**

`z = 1×Toán + 0×SBD − 5`, rồi `p = sigmoid(z)` đổi z thành số từ 0 đến 1.

| Học sinh | Toán | z | p | Đoán (p ≥ 0,5 là đậu) |
|---|---|---|---|---|
| An | 3 | −2 | 0,12 | Rớt |
| Bình | 6 | 1 | 0,73 | Đậu |

##### 2. Nhiều nơ-ron ghép thành mạng

```
 Lớp vào          Lớp ẩn            Lớp ra
 (các cột)      (một hay nhiều)    (kết quả)

   Toán ───────────► ○ ───┐
          ╲    ╱           ├────► ○  đậu / rớt
   Văn  ───────────► ○ ───┘
```

##### 3. Vì sao cần nhiều lớp?
Một nơ-ron không giải được ví dụ **thuốc X, Y** lúc nãy (Có = 1, Không = 0). Thêm một lớp ẩn thì được:

- `h1 = ReLU(X − Y)`
- `h2 = ReLU(Y − X)`
- `kết quả = h1 + h2`

*(ReLU: số âm thành 0, số dương giữ nguyên.)*

| X | Y | h1 | h2 | Kết quả |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | **0** |
| 0 | 1 | 0 | 1 | **1** |
| 1 | 0 | 1 | 0 | **1** |
| 1 | 1 | 0 | 0 | **0** |

##### 4. DNN học thế nào?
Bắt đầu với trọng số ngẫu nhiên → đoán → so với đáp án → chỉnh trọng số cho bớt sai → lặp lại nhiều lần.

##### Liên hệ với bài báo
- **MLP, FT-Transformer, ExcelFormer** đều là DNN. **XGBoost, CatBoost** thì không, chúng dùng cây quyết định.
- **P1:** ngay ở bước "nhân trọng số, cộng lại", DNN đã **trộn các cột** với nhau.

#### 7. GBDT là gì

**GBDT = Gradient Boosted Decision Trees** (cây quyết định tăng cường gradient).

| Phần | Nghĩa |
|---|---|
| **Decision Trees** | Nhiều **cây quyết định** |
| **Boosted** | Xây **lần lượt**, cây sau sửa lỗi cây trước |
| **Gradient** | Cách tính **hướng cần sửa** để giảm sai số |

##### Ví dụ: đoán điểm cuối kỳ
*(Số giả định; thực tế mỗi cây chỉ sửa một phần nhỏ.)*

**Bước 0:** đoán cho mọi người bằng điểm trung bình = **6,5**

**Cây 1:** `Toán < 5?` → Có: **−2**, Không: **+2**

**Cây 2:** `Toán < 3,5?` → Có: **−0,5**, Không: **+0,17**

| Học sinh | Toán | Điểm thật | Bước 0 | Sau cây 1 | Sau cây 2 |
|---|---|---|---|---|---|
| An | 3 | 4 | 6,5 | 4,5 | **4,0** |
| Chi | 4 | 5 | 6,5 | 4,5 | **4,67** |
| Bình | 6 | 8 | 6,5 | 8,5 | **8,67** |
| Dũng | 7 | 9 | 6,5 | 8,5 | **8,67** |
| **Tổng sai số** | | | 8 | 2 | **1,33** |

Mỗi cây học phần **còn sai** (thật − dự đoán), nên tổng sai số giảm dần.

##### So với DNN

| | GBDT | DNN |
|---|---|---|
| Cách học | Thêm từng cây | Chỉnh trọng số |
| Xét cột | **Từng cột một** | **Trộn** các cột |
| Ít dữ liệu | Thường tốt hơn | Thường kém hơn |
| Ví dụ | XGBoost, CatBoost | MLP, FT-Transformer, ExcelFormer |

#### 8. XGBoost và CatBoost có phải là cây không

**Đúng.** Cả hai là **GBDT (Gradient Boosted Decision Trees)**: không phải **một** cây, mà là **rất nhiều cây quyết định nối tiếp**, cây sau **sửa lỗi** cho các cây trước.

##### Ví dụ: đoán điểm cuối kỳ (thực tế = 8)
*(Số giả định.)*

| Bước | Cây đoán thêm | Tổng dự đoán | Còn sai |
|---|---|---|---|
| Cây 1 | 5 | 5 | 3 |
| Cây 2 | +2 | 7 | 1 |
| Cây 3 | +0,7 | 7,7 | 0,3 |
| ... | ... | gần 8 | gần 0 |

```
[Cây 1] + [Cây 2] + [Cây 3] + ...  =  dự đoán cuối
```

Trong bài báo, mỗi mô hình được phép dùng **tối đa 4096 cây** (Bảng 9, 10), có dừng sớm.

##### Hai mô hình khác nhau chỗ nào?

| | XGBoost | CatBoost |
|---|---|---|
| Họ | GBDT | GBDT |
| Điểm nổi bật | Phổ biến, nhanh, nhiều tùy chọn điều chỉnh | Xử lý tốt **cột chữ (phân loại)** |
| Dạng cây thường dùng | Mỗi nhánh có thể hỏi câu khác nhau | **Cây đối xứng**: cùng một tầng hỏi cùng một câu |

##### Liên quan CatBoost Encoder
ExcelFormer **mượn cách đổi chữ thành số** của CatBoost, nhưng bản thân ExcelFormer **vẫn là mạng nơ-ron**, không dùng cây.

---

### C. P1: Thiếu tính biến đổi xoay

#### 9. P1 là gì và sao phải xoay

##### P1 là gì?
**P1** là nhược điểm thứ nhất: **DNN thiếu tính biến đổi xoay** (rotational variance). Nói cách khác, DNN thông thường **bất biến xoay**: nó không tận dụng việc **mỗi cột trong bảng có ý nghĩa riêng**.

##### Sao phải xoay?
**Không phải để cải thiện dữ liệu.** ExcelFormer không xoay dữ liệu khi sử dụng bình thường. Phép xoay chỉ là **bài kiểm tra** xem mô hình có dựa vào từng cột riêng hay không:

1. Huấn luyện và kiểm tra trên **bảng gốc**.
2. Trộn các cột (xoay) cả tập huấn luyện lẫn kiểm tra, rồi **huấn luyện lại**.
3. So sánh hai kết quả.

| Sau khi xoay | Ý nghĩa | Với dữ liệu bảng |
|---|---|---|
| Kết quả **gần như không đổi** | Bất biến xoay: mô hình vốn không dùng đến cấu trúc cột | Không tốt |
| Kết quả **giảm mạnh** | Biến đổi xoay: mô hình đã khai thác từng cột gốc | Tốt |

Vì vậy, **giảm mạnh sau khi xoay lại là dấu hiệu tốt**: trước đó mô hình đã dùng được thông tin mà phép xoay làm mất.

##### Ví dụ
Quy tắc thật: **Tuổi > 60 thì không phù hợp**.

| Bệnh nhân | Bảng gốc (Tuổi, Huyết áp) | Sau khi xoay (c1, c2) |
|---|---|---|
| A | (**70**, 150) | (155,6; 56,6) |
| B | (**10**, 110) | (84,9; 70,7) |
| C | (**45**, 130) | (123,7; 60,1) |

- **Bảng gốc:** chỉ cần nhìn một cột: `Tuổi > 60`.
- **Bảng đã xoay:** phải kết hợp cả hai cột: `c1 − c2 > 84,9`.

Cây quyết định mỗi lần chỉ cắt trên **một cột**, nên rất hợp với bảng gốc. Với bảng đã xoay, nó phải cắt nhiều lần theo hình bậc thang.

##### Vì sao bất biến xoay là nhược điểm?
Hãy tưởng tượng bảng có 2 cột hữu ích và 100 cột vô ích. Một thuật toán bất biến xoay coi bảng gốc cũng như bảng đã trộn đều cả 102 cột, nên nó phải **tự dò ra hướng nào hữu ích** từ dữ liệu. Theo Ng (2004), số mẫu cần trong trường hợp xấu nhất **tăng ít nhất tuyến tính theo số cột vô ích**. Điều này làm P2 (thiếu dữ liệu) càng nặng.

##### Bài báo kiểm tra thế nào?
Phụ lục B, Hình 5(a). Các số dưới đây là trung vị mình **ước lượng bằng mắt từ biểu đồ**:

| Mô hình | Không xoay | Có xoay | Mức giảm |
|---|---|---|---|
| XGBoost | ~0,84 | ~0,72 | ~0,12 |
| CatBoost | ~0,87 | ~0,74 | ~0,13 |
| ExcelFormer (không tăng cường dữ liệu) | ~0,86 | ~0,79 | ~0,07 |
| FT-Transformer | ~0,84 | ~0,80 | ~0,04 |

ExcelFormer giảm nhiều hơn FT-Transformer, tức là **dựa vào từng cột nhiều hơn**, nhưng chưa bằng cây quyết định. Nhờ **SPA** (chặn một số chiều truyền thông tin giữa các cột) và **khởi tạo giảm tương tác** (ban đầu các cột gần như được xử lý riêng).

##### Câu trả lời ngắn khi hỏi đáp
> "Xoay dữ liệu là phép thử. Bảng có các cột mang ý nghĩa riêng, nên mô hình tốt phải tận dụng điều đó. Nếu trộn các cột mà mô hình không bị ảnh hưởng, nghĩa là nó chưa hề tận dụng."

#### 10. P1 là nhược điểm hay chỉ là ký hiệu

##### 1. P1 chỉ là ký hiệu
**P1 = Problem 1 (vấn đề số 1)**. Tác giả đặt P1, P2, P3 để gọi cho gọn. Bản thân chữ "P1" không có nghĩa gì khác.

**Nội dung** của P1 mới là nhược điểm: **DNN không biết tận dụng việc mỗi cột có ý nghĩa riêng.**

##### 2. Không bắt buộc phải xoay
**Dùng ExcelFormer không cần xoay dữ liệu.** "Xoay" chỉ là phép thử để **phát hiện** nhược điểm đó, và nhược điểm được đặt tên theo phép thử nên nghe khó hiểu.

##### 3. Hiểu bằng ví dụ đời thường
Muốn biết một người **có dùng màu sắc** để nhận ra trái chín không, bạn đưa họ ảnh **đen trắng**:

- Điểm **giảm** → trước đó họ **có** dùng màu.
- Điểm **không đổi** → họ **không hề** dùng màu.

Ta không muốn ảnh đen trắng, nó chỉ để kiểm tra. Phép xoay cũng vậy:

| Ví dụ trái cây | Với dữ liệu bảng |
|---|---|
| Màu sắc | Ý nghĩa riêng của từng cột |
| Chuyển sang đen trắng | **Xoay** (trộn các cột với nhau) |
| Điểm không đổi | Mô hình không tận dụng từng cột (**P1**) |

"Trộn cột" nghĩa là thay hai cột **Tuổi** và **Huyết áp** bằng hai cột kiểu **"Tuổi + Huyết áp"** và **"Huyết áp − Tuổi"**.

##### 4. Vì sao đó là nhược điểm?
Bảng có 3 cột: **Tuổi**, **Huyết áp**, **Mã hồ sơ**. Con người biết ngay mã hồ sơ là vô ích.

- **Cây quyết định** xét từng cột, thấy "Mã hồ sơ" không giúp gì thì **ít khi chọn nó**.
- **DNN thông thường** cộng trộn tất cả các cột ngay từ đầu, nên cột vô ích **lẫn vào** cột hữu ích. Nó cần **nhiều dữ liệu hơn** mới học được cách bỏ qua.

##### 5. ExcelFormer làm gì?
Hạn chế việc trộn cột: **SPA** không cho cột ít quan trọng truyền thông tin sang cột quan trọng hơn trong bước attention.

##### Chốt lại để thuyết trình
> "Vấn đề thứ nhất: DNN trộn các cột với nhau quá dễ dãi, nên bị cột vô ích làm nhiễu. ExcelFormer khắc phục bằng cách kiểm soát việc trộn đó."

#### 11. “Thiếu thuộc tính biến đổi xoay” nghĩa là sao

##### Tách cụm từ ra
| Từ | Nghĩa |
|---|---|
| **Xoay** | Trộn các cột gốc thành các cột mới |
| **Biến đổi xoay** | Xoay dữ liệu thì khả năng học của mô hình **thay đổi** |
| **Thiếu** thuộc tính đó | Xoay hay không, mô hình học **vẫn như nhau** (còn gọi là **bất biến xoay**) |

Vậy câu "DNN thiếu thuộc tính biến đổi xoay" nghĩa là: **DNN không quan tâm các cột còn nguyên hay đã bị trộn.**

##### Vì sao DNN không quan tâm?
Vì bước đầu tiên của DNN vốn đã là **cộng các cột lại với trọng số**.

Lấy bệnh nhân A: Tuổi = **70**, Huyết áp = 150. Ta trộn thành (bỏ hệ số √2 cho dễ tính):

- c1 = Tuổi + Huyết áp = 220
- c2 = Huyết áp − Tuổi = 80

Giả sử mô hình cần biết Tuổi:

| Dữ liệu | DNN tính | Kết quả |
|---|---|---|
| Bảng gốc | 1 × Tuổi + 0 × Huyết áp | **70** |
| Bảng đã trộn | 0,5 × c1 − 0,5 × c2 | **70** |

DNN chỉ cần **học bộ trọng số khác** là lấy lại được Tuổi. Với nó, hai bảng này như nhau.

##### Cây quyết định thì khác
Cây chỉ hỏi được **từng cột một**:

- Bảng gốc: "Tuổi > 60?" → một câu là xong.
- Bảng đã trộn: không có câu hỏi nào chỉ trên c1 hoặc c2 thay thế được. Cây phải hỏi nhiều câu và vẫn chỉ gần đúng.

Cây **bị ảnh hưởng** khi xoay, tức là cây **có** thuộc tính biến đổi xoay.

##### Sao "không bị ảnh hưởng" lại là điểm yếu?
Nghe thì giống ưu điểm, nhưng cái giá là DNN **không được lợi gì khi bảng đã sạch sẵn**:

- Bảng gốc đã cho sẵn cột "Tuổi" có ý nghĩa.
- DNN không mặc định tin vào cột đó. Nó vẫn phải **dùng dữ liệu để tìm** nên cộng các cột theo trọng số nào.
- Càng nhiều cột vô ích, càng nhiều trọng số phải học cách đưa về 0, nên càng **cần nhiều mẫu**.

##### Một câu để nhớ
> **Cây** đọc bảng theo từng cột. **DNN** trộn các cột ngay từ đầu, nên cột có bị trộn sẵn hay không cũng vậy. Đó là P1.

#### 12. Ví dụ chỉ bằng bảng số

**Bảng gốc**

| BN | Tuổi | Huyết áp | Phù hợp? |
|---|---|---|---|
| A | 70 | 110 | 0 |
| B | 50 | 150 | 1 |
| C | 65 | 150 | 0 |
| D | 40 | 110 | 1 |

**Bảng đã xoay** (c1 = Tuổi + Huyết áp, c2 = Huyết áp − Tuổi)

| BN | c1 | c2 | Phù hợp? |
|---|---|---|---|
| A | 180 | 40 | 0 |
| B | 200 | 100 | 1 |
| C | 215 | 85 | 0 |
| D | 150 | 70 | 1 |

---

**Cây, chỉ được hỏi 1 câu**

| BN | Gốc: `Tuổi ≤ 60?` | Xoay: `c1 ≤ 160?` | Đáp án |
|---|---|---|---|
| A | 0 ✅ | 0 ✅ | 0 |
| B | 1 ✅ | **0 ❌** | 1 |
| C | 0 ✅ | 0 ✅ | 0 |
| D | 1 ✅ | 1 ✅ | 1 |
| **Đúng** | **4/4** | **3/4** | |

---

**DNN, được cộng các cột**

| BN | Gốc: `Tuổi` | Xoay: `(c1 − c2) / 2` | Dự đoán (≤ 60 → 1) |
|---|---|---|---|
| A | 70 | (180 − 40) / 2 = **70** | 0 ✅ |
| B | 50 | (200 − 100) / 2 = **50** | 1 ✅ |
| C | 65 | (215 − 85) / 2 = **65** | 0 ✅ |
| D | 40 | (150 − 70) / 2 = **40** | 1 ✅ |
| **Đúng** | **4/4** | **4/4** | |

---

| Mô hình | Gốc → Xoay | Kết luận |
|---|---|---|
| Cây | 4/4 → 3/4 | **Có** biến đổi xoay |
| DNN | 4/4 → 4/4 | **Thiếu** biến đổi xoay (**P1**) |

#### 13. Sao phải xoay

**Không bắt buộc phải xoay.** Chạy ExcelFormer không cần xoay. Chỉ xoay khi muốn **kiểm tra**: mô hình có dựa vào từng cột gốc không?

**Sao lại chọn xoay để kiểm tra?** Vì nó **giữ nguyên thông tin**, chỉ làm **mất ranh giới giữa các cột**.

Bệnh nhân A:

| Cách đổi bảng | A trở thành | Còn lấy lại được Tuổi = 70? |
|---|---|---|
| Không đổi | Tuổi 70, HA 110 | ✅ có sẵn |
| Xóa cột Tuổi | HA 110 | ❌ mất thông tin |
| **Xoay** | c1 = 180, c2 = 40 | ✅ (180 − 40) / 2 = 70 |

Vì thông tin còn đủ, nếu điểm giảm thì **chỉ có thể do các cột đã bị trộn**:

| Mô hình | Gốc → Xoay | Suy ra |
|---|---|---|
| Cây | 4/4 → 3/4 | Trước đó **dựa vào từng cột** |
| DNN | 4/4 → 4/4 | **Không dựa vào từng cột** (P1) |

**Xoay = phép thử, không phải một bước của phương pháp.**

#### 14. Sao lại gọi là xoay (hình minh họa)

Vì **trộn cột kiểu này, nhìn trên hình, đúng là xoay**. Coi mỗi bệnh nhân là **một điểm**, mỗi cột là **một trục**.

**Bảng gốc:** ranh giới `Tuổi = 60` là đường **thẳng đứng**.

```
HA
150 |          B=1       |    C=0
    |                    |
110 |D=1                 |         A=0
    +--------------------+------------- Tuổi
                         60
```

**Sau khi đổi sang c1, c2:** vẫn 4 người đó, nhưng ranh giới **bị nghiêng 45°**.

```
c2
100 |                        B=1     /
 85 |                          /   C=0
 70 |    D=1             /
 55 |              /
 40 |        /       A=0
    +------------------------------------ c1
```

(Hai hình khác tỉ lệ. Công thức c1, c2 là xoay 45° kèm phóng to √2 lần.)

| | Cây (chỉ kẻ được đường **dọc** hoặc **ngang**) | DNN (kẻ được đường **nghiêng**) |
|---|---|---|
| Ranh giới đứng | 1 nhát là xong | Làm được |
| Ranh giới nghiêng | Phải cắt **bậc thang** | **Vẫn làm được** |

Vậy:

- **Xoay** = làm ranh giới đang thẳng thành nghiêng.
- Cây **bị ảnh hưởng**.
- DNN **không bị ảnh hưởng**, vì đường nghiêng hay đứng với nó như nhau (**P1**).
- Dữ liệu bảng thường có ranh giới **theo từng cột** (như `Tuổi = 60`), nên cây có lợi thế.

#### 15. Ví dụ đậu / rớt

##### Ví dụ: xét đậu / rớt

Quy tắc thật: **Toán ≥ 5 thì đậu** (Văn không ảnh hưởng).

**1. Bảng gốc**

| Học sinh | Toán | Văn | Kết quả |
|---|---|---|---|
| An | 3 | 5 | Rớt |
| Bình | 6 | 9 | Đậu |
| Chi | 4 | 9 | Rớt |
| Dũng | 7 | 6 | Đậu |

Hỏi **"Toán ≥ 5?"** → đúng **4/4**.

**2. Xoay (trộn hai cột)**

| Học sinh | c1 = Toán + Văn | c2 = Văn − Toán | Kết quả |
|---|---|---|---|
| An | 8 | 2 | Rớt |
| Bình | 15 | 3 | Đậu |
| **Chi** | **13** | 5 | **Rớt** |
| **Dũng** | **13** | −1 | **Đậu** |

**3. Cây quyết định** (mỗi câu chỉ hỏi một cột)

Hỏi **"c1 ≥ 14?"**:

| Học sinh | c1 | Cây đoán | Đúng? |
|---|---|---|---|
| An | 8 | Rớt | ✅ |
| Bình | 15 | Đậu | ✅ |
| Chi | 13 | Rớt | ✅ |
| Dũng | 13 | Rớt | ❌ |

Chi và Dũng có **cùng c1 = 13** nhưng kết quả khác nhau, nên một câu hỏi về c1 không thể tách được → **3/4**.

**4. DNN** (được cộng trừ các cột)

| Học sinh | (c1 − c2) / 2 | DNN đoán (≥ 5 là đậu) | Đúng? |
|---|---|---|---|
| An | (8 − 2) / 2 = 3 | Rớt | ✅ |
| Bình | (15 − 3) / 2 = 6 | Đậu | ✅ |
| Chi | (13 − 5) / 2 = 4 | Rớt | ✅ |
| Dũng | (13 + 1) / 2 = 7 | Đậu | ✅ |

→ **4/4**

**5. Kết luận**

| Mô hình | Trước → sau xoay | |
|---|---|---|
| Cây | 4/4 → **3/4** | Dựa vào cột "Toán" |
| DNN | 4/4 → **4/4** | Không cần cột "Toán" còn nguyên (**P1**) |

#### 16. Xoay để làm gì

**Để làm bằng chứng. Ngoài ra không để làm gì cả.**

Xoay **không** giúp mô hình đoán đúng hơn, và **không** nằm trong ExcelFormer.

##### Giống thử va chạm ô tô
Người ta đâm xe vào tường không phải để đi lại, mà để **chứng minh xe an toàn**. Tác giả xoay bảng không phải để dự đoán, mà để **chứng minh mô hình của mình có tận dụng từng cột**.

##### Tác giả cần chứng minh điều gì?
1. Họ nói: "DNN không tận dụng từng cột (P1)."
2. Họ nói: "Chúng tôi thêm SPA để sửa."
3. Người đọc hỏi: **"Làm sao biết là sửa được thật?"**
4. Họ trả lời bằng **phép xoay**: trộn các cột rồi xem điểm giảm bao nhiêu. **Giảm càng nhiều = trước đó dựa vào cột gốc càng nhiều.**

##### Kết quả của họ (Hình 5a, ước lượng từ biểu đồ)

| Mô hình | Bảng gốc | Bảng xoay | Mức giảm |
|---|---|---|---|
| FT-Transformer (chưa có SPA) | ~0,84 | ~0,80 | ~0,04 |
| ExcelFormer (có SPA, không tăng cường dữ liệu) | ~0,86 | ~0,79 | **~0,07** |

ExcelFormer giảm nhiều hơn, nên tác giả kết luận: **nó tận dụng từng cột nhiều hơn.**

##### Nếu thầy cô hỏi "xoay để làm gì?"
> "Dạ, đó chỉ là thí nghiệm kiểm chứng. Nhóm tác giả trộn các cột để xem mô hình có thực sự dựa vào từng cột hay không. Khi sử dụng thì không xoay."

#### 17. Bốn ý trong đoạn P1

##### P1: DNN thiếu tính biến đổi xoay
Đoạn P1 trong bài gồm 4 ý, theo đúng thứ tự:

| # | Bài báo nói | Ví dụ |
|---|---|---|
| 1 | Mỗi cột có **ý nghĩa riêng** | "Toán" khác "Văn", khác "Số báo danh" |
| 2 | Nên thuật toán **biến đổi xoay** (như cây quyết định) học bảng hiệu quả hơn | Cây hỏi thẳng "Toán ≥ 5?" |
| 3 | DNN lại **bất biến xoay**, nên cần càng nhiều mẫu khi càng nhiều cột vô ích | Thêm 100 cột kiểu "Số báo danh" thì DNN cần nhiều học sinh hơn mới học được |
| 4 | Người dùng thường đưa **cột vô ích** vào bảng | Số báo danh, màu bút, chỗ ngồi |

##### Chuỗi lập luận
**Mỗi cột có nghĩa riêng** → **DNN trộn cột, không tận dụng điều đó** → **dễ bị cột vô ích làm nhiễu** → **cần nhiều dữ liệu hơn**

##### Ví dụ cho ý 3
Bảng có cột **Toán** và 3 cột vô ích. Quy tắc thật: Toán ≥ 5 thì đậu.

DNN tính: `w1×Toán + w2×SBD + w3×Màu bút + w4×Chỗ ngồi`

| | w1 | w2 | w3 | w4 |
|---|---|---|---|---|
| Cần học được | 1 | 0 | 0 | 0 |
| Khi ít dữ liệu, có thể học ra (giả định) | 0,7 | 0,2 | −0,1 | 0,3 |

Càng nhiều cột vô ích, càng nhiều trọng số phải đưa về **0**, nên càng cần nhiều mẫu.

##### Nói trong 20 giây
> "Mỗi cột trong bảng có ý nghĩa riêng. Cây quyết định xét từng cột nên tận dụng được. Còn mạng nơ-ron trộn các cột với nhau, nên dễ bị cột vô ích làm nhiễu và cần nhiều dữ liệu hơn. Đó là vấn đề P1."

**Gợi ý sửa slide 7:** ghi đầy đủ là số mẫu cần, **trong trường hợp xấu nhất**, tăng **ít nhất** tuyến tính theo số cột vô ích.

#### 18. DNN có tính luôn các cột vô ích không

**Đúng, gần như vậy.** DNN đưa **tất cả cột** vào phép tính, kể cả cột vô ích. Nhưng cần thêm hai ý.

**1. DNN vẫn có thể học cách bỏ qua**, bằng cách đưa trọng số về gần 0. Muốn vậy nó cần **đủ dữ liệu**.

An: Toán = 3, Số báo danh = 100 → thực tế **rớt** (đậu khi điểm tính ≥ 5)

| Tình huống | Trọng số (Toán; SBD) | DNN tính | Kết quả |
|---|---|---|---|
| Nhiều dữ liệu | 1; **0** | 1×3 + 0×100 = 3 | Rớt ✅ |
| Ít dữ liệu (giả định) | 1; **0,05** | 1×3 + 0,05×100 = 8 | Đậu ❌ |

*(Thực tế dữ liệu được chuẩn hóa nên không chênh lớn như vậy, đây chỉ để dễ thấy.)*

**2. Gốc của vấn đề là DNN không mặc định xét riêng từng cột.** Vì trộn các cột ngay từ đầu, nó phải tự học xem nên bỏ cái gì. Cây quyết định thì chọn từng cột, cột nào không giúp ích thường **không được chọn**.

##### Câu chuẩn để nói
> "P1: DNN trộn tất cả các cột, kể cả cột không liên quan đến đầu ra. Nó cần nhiều dữ liệu mới học được cách bỏ qua chúng, nên khi dữ liệu ít thì dễ bị nhiễu."

#### 19. Sao không bỏ cột vô ích từ đầu

Câu hỏi hay. **Cột rõ ràng vô ích** (như số báo danh) thì **nên bỏ**. Nhưng không phải lúc nào cũng làm được:

**1. Không biết trước cột nào vô ích.** Bảng có hàng chục, hàng trăm cột với tên khó hiểu.

**2. Cột trông vô ích khi đứng một mình, nhưng hữu ích khi đi cùng cột khác.**

| Uống thuốc X | Uống thuốc Y | Bị tác dụng phụ? |
|---|---|---|
| Không | Không | Không |
| Không | Có | **Có** |
| Có | Không | **Có** |
| Có | Có | Không |

- Chỉ nhìn X: nửa có, nửa không → **trông vô ích**.
- Chỉ nhìn Y: cũng vậy.
- Nhìn **cả hai**: đoán đúng 100% (khác nhau thì bị).

Nếu bỏ từng cột vì "trông vô ích", ta mất luôn câu trả lời.

**3. "Ít thông tin" không có nghĩa là "không có thông tin".** Một cột yếu vẫn có thể giúp ở vài trường hợp, và đặt ngưỡng để bỏ lại là một thứ phải chọn.

##### ExcelFormer chọn cách ở giữa

| Cách | Làm gì | Rủi ro |
|---|---|---|
| Bỏ hẳn | Xóa cột trước khi huấn luyện | Xóa nhầm, mất thông tin |
| DNN thường | Cho mọi cột trộn tự do | Dễ bị nhiễu |
| **SPA** | **Giữ cột**, nhưng không cho cột yếu truyền sang cột mạnh hơn | Vẫn phụ thuộc vào việc đo độ quan trọng đúng hay không |

**Lưu ý khi hỏi đáp:** mình không thấy bài báo so sánh với cách **lọc bỏ cột trước**. Nhóm bạn có thể thử trong phần demo: XGBoost, MLP hoặc ExcelFormer, **có và không lọc cột**. Đây cũng là một "thực nghiệm khác với tài liệu" cho mục 4.4.

#### 20. Một câu giải thích P1

> **P1:** Mỗi cột trong bảng có ý nghĩa riêng, nhưng DNN lại trộn các cột với nhau thay vì tận dụng điều đó (bất biến xoay), nên dễ bị các cột ít thông tin làm nhiễu và càng nhiều cột như vậy thì càng cần nhiều dữ liệu để học đúng.

#### 21. DNN trộn cột như thế nào

**DNN trộn cột bằng cách cộng tất cả cột lại, mỗi cột nhân một trọng số.**

An có Toán = 3, Văn = 5, SBD = 2 *(số và trọng số đều là giả định)*.

##### Lớp đầu tiên của MLP

| Nơ-ron | Toán | Văn | SBD | Tổng | Sau ReLU |
|---|---|---|---|---|---|
| h1 | 0,5×3 | + 0,3×5 | + 0,2×2 | **3,4** | 3,4 |
| h2 | 0,1×3 | − 0,4×5 | + 0,6×2 | **−0,5** | 0 |

```
Toán ─┬──► h1 ──┐
      │ ╲╱      │
Văn  ─┼─╱╲──────┼──► kết quả
      │╱  ╲     │
SBD  ─┴──► h2 ──┘
```

Lớp sau chỉ thấy **h1, h2**, không còn thấy riêng Toán, Văn, SBD.

##### Hậu quả: chỉ đổi SBD từ 2 thành 12

| | SBD = 2 | SBD = 12 |
|---|---|---|
| h1 | 3,4 | **5,4** |
| h2 | 0 | **5,5** |

Điểm Toán và Văn giữ nguyên, nhưng cả h1 và h2 đều đổi vì **cột vô ích đã lẫn vào**.

Cây quyết định hỏi `Toán ≥ 5?`, nên đổi SBD **không ảnh hưởng gì**.

##### Với Transformer (FT-Transformer, ExcelFormer)
Mỗi cột được mã hóa **riêng** trước, rồi mới trộn ở bước **attention**:

`Toán mới = 0,6×Toán + 0,3×Văn + 0,1×SBD`

**SPA** đặt trọng số của SBD trong dòng này thành **0**, nếu SBD được đo là kém quan trọng hơn Toán.

#### 22. Nếu cột là chữ thì sao

**Phải đổi chữ thành số trước**, vì DNN chỉ tính được với số. ExcelFormer dùng **CatBoost Encoder** (Mục 3.3).

**Ý tưởng:** thay mỗi giá trị chữ bằng **tỉ lệ đậu** của nhóm đó.

##### Ví dụ: cột "Trường" (A, B)
Tỉ lệ đậu chung = 0,5 *(dữ liệu giả định)*

###### Khi huấn luyện: chỉ nhìn các dòng **phía trên**
`số = (số bạn đậu cùng trường ở trên + 0,5) / (số bạn cùng trường ở trên + 1)`

| Học sinh | Trường | Kết quả | Tính | Số thay thế |
|---|---|---|---|---|
| An | A | Rớt (0) | (0 + 0,5) / (0 + 1) | **0,50** |
| Bình | B | Đậu (1) | (0 + 0,5) / (0 + 1) | **0,50** |
| Chi | A | Rớt (0) | (0 + 0,5) / (1 + 1) | **0,25** |
| Dũng | B | Đậu (1) | (1 + 0,5) / (1 + 1) | **0,75** |

Không dùng kết quả của chính dòng đó, để tránh **lộ đáp án**.

###### Khi dự đoán học sinh mới: dùng cả tập huấn luyện

| Trường | Tính | Số thay thế |
|---|---|---|
| A | (0 + 0,5) / (2 + 1) | **0,17** |
| B | (2 + 0,5) / (2 + 1) | **0,83** |
| C (chưa gặp) | lấy tỉ lệ chung | **0,50** |

##### Sao không đặt A = 1, B = 2, C = 3?
Vì mô hình sẽ hiểu nhầm rằng **C > B > A**, trong khi tên trường không có thứ tự.

##### Sau đó
Cột "Trường" đã thành số, nên được **trộn như mọi cột khác**:

`h1 = 0,5×Toán + 0,3×Văn + 0,2×Trường`

**Lưu ý:** cách này dành cho cột **phân loại** (giới tính, trường, tỉnh). Với **văn bản dài** như câu nhận xét, bài báo không đề cập cách xử lý.

#### 23. DNN làm sao biết đổi chữ thành số

**DNN không tự biết.** Phải có một **bước đổi chữ thành số đặt trước** DNN, do người lập trình chọn.

```
"Trường = A"  ──►  [ Bộ mã hóa ]  ──►  0,17  ──►  [ DNN ]  ──► kết quả
   (chữ)           (bước riêng)        (số)       (chỉ thấy số)
```

DNN **không biết** 0,17 từng là chữ "A".

##### Bộ mã hóa lấy số từ đâu?

**Cách 1: One-hot** (quy tắc đặt sẵn, mỗi giá trị một cột 0/1)

| Trường | là A? | là B? | là C? |
|---|---|---|---|
| A | 1 | 0 | 0 |
| B | 0 | 1 | 0 |
| C | 0 | 0 | 1 |

**Cách 2: CatBoost Encoder** (tính từ tỉ lệ đậu, **ExcelFormer dùng cách này**)

| Trường | Số |
|---|---|
| A | 0,17 |
| B | 0,83 |

**Cách 3: Lớp embedding** (mạng **tự học** số)

| Trường | Ban đầu (ngẫu nhiên) | Sau huấn luyện (giả định) |
|---|---|---|
| A | [0,4; −0,2] | [−0,9; 0,1] |
| B | [0,1; 0,7] | [0,8; 0,3] |

Chương trình tra bảng: gặp chữ "A" thì lấy dòng A. Mạng chỉ chỉnh **các con số** trong bảng để bớt đoán sai.

##### Trong ExcelFormer

```
chữ "A" ─► CatBoost Encoder ─► 0,17 ─► lớp embedding ─► vector ─► SPA, GLU
```

##### Một câu trả lời
> "Mạng nơ-ron chỉ tính trên số. Việc đổi chữ thành số do bước tiền xử lý đảm nhận; ExcelFormer dùng CatBoost Encoder."

---

### D. P2 và Hình 1

#### 24. P2: DNN cần nhiều dữ liệu

##### P2: DNN cần nhiều dữ liệu
**DNN có thể học ra rất nhiều quy tắc khác nhau**, nên khi ít mẫu, nó dễ chọn nhầm quy tắc.

##### Ví dụ
Quy tắc thật: **Toán ≥ 5 thì đậu** (mô hình không được biết trước).

**Tập huấn luyện chỉ có 4 bạn:**

| Học sinh | Toán | SBD | Kết quả |
|---|---|---|---|
| An | 3 | 100 | Rớt |
| Bình | 6 | 201 | Đậu |
| Chi | 4 | 102 | Rớt |
| Dũng | 7 | 203 | Đậu |

**Hai quy tắc đều đúng 4/4:**

- Quy tắc 1: `Toán ≥ 5` thì đậu
- Quy tắc 2: `SBD lẻ` thì đậu

**Gặp bạn mới:** Hà, Toán = 8, SBD = 104, thực tế **đậu**.

| Quy tắc | Dự đoán | |
|---|---|---|
| Toán ≥ 5 | Đậu | ✅ |
| SBD lẻ | Rớt | ❌ |

**Thêm Hà vào tập huấn luyện** thì quy tắc 2 bị loại. Càng nhiều dữ liệu, càng ít quy tắc sai còn "sống sót".

##### Thuật ngữ trong bài
**Không gian giả thuyết** = tập hợp mọi quy tắc mà mô hình có thể học ra. DNN có không gian này **lớn**, nên cần **nhiều dữ liệu** để chọn đúng.

##### Bằng chứng: Hình 1
Tác giả huấn luyện với 1% đến 100% dữ liệu trên 3 tập lớn:

| Lượng dữ liệu | Xu hướng |
|---|---|
| Ít | GBDT (XGBoost, CatBoost) thường **tốt hơn** |
| Nhiều | DNN thường **đuổi kịp hoặc vượt** |

##### Cách giải quyết
**Tạo thêm mẫu** bằng cách trộn hai mẫu: **Hid-Mix** và **Feat-Mix**.

##### Một câu để nói
> "P2: DNN có thể học ra rất nhiều quy tắc, nên cần nhiều dữ liệu mới chọn đúng; khi dữ liệu ít, nó thường thua các mô hình cây."

#### 25. Hình 1 cho biết gì

##### Hình 1 cho biết gì?
**Lượng dữ liệu huấn luyện thay đổi thì mỗi mô hình tốt lên thế nào.** Đây là bằng chứng cho **P2**.

##### Cách đọc

| Thành phần | Ý nghĩa |
|---|---|
| **3 biểu đồ** | 3 tập dữ liệu; số trong ngoặc là số mẫu huấn luyện khi dùng 100% |
| **Trục ngang** | Dùng bao nhiêu % tập huấn luyện (1% → 100%) |
| **Trục dọc** | AUC, −RMSE, Accuracy: **càng cao càng tốt** |
| **Xanh nhạt, xanh đậm** | GBDT: XGBoost, CatBoost |
| **Cam, hồng, đỏ** | DNN: MLP, SAINT, FT-Transformer |

##### Kết quả *(số ước lượng từ hình)*

| Tập dữ liệu | Dùng **1%**: tốt nhất | Dùng **100%**: tốt nhất |
|---|---|---|
| higgs-small (63K), AUC | **CatBoost** ~70,8 | **FT-Transformer** ~80,5 |
| segmm-gpu (155K), −RMSE | **XGBoost** ~−0,023 | **SAINT** ~−0,016 |
| jannis (54K), Accuracy | **XGBoost** ~62,8 | **FT-Transformer** ~73,3 |

**Ít dữ liệu thì GBDT đứng đầu, đủ dữ liệu thì một DNN đứng đầu.**

##### Ví dụ rõ nhất: SAINT trên segmm-gpu

| Dữ liệu | SAINT | XGBoost | Vị trí của SAINT |
|---|---|---|---|
| 1% | ~−0,066 | ~−0,023 | **Kém nhất** |
| 20% | vượt XGBoost | | Lên đầu |
| 100% | ~−0,016 | ~−0,018 | **Tốt nhất** |

##### Cẩn thận khi trình bày
- **Trục không chia đều.** Ở higgs-small, đoạn 79–81 bị phóng to khoảng 3 lần so với đoạn 71–79, nên chênh lệch ở đỉnh trông lớn hơn thực tế.
- **Không phải DNN nào cũng thắng khi đủ dữ liệu.** Trên segmm-gpu ở 100%, XGBoost vẫn ngang hoặc nhỉnh hơn FT-Transformer.
- **Khi ít dữ liệu, khoảng cách không phải lúc nào cũng lớn.** FT-Transformer khá sát GBDT trên higgs-small và jannis.
- Chỉ có **3 tập**, hình **không vẽ độ lệch chuẩn**, và **không có ExcelFormer**.

##### Một câu để nói
> "Hình 1 cho thấy khi ít dữ liệu, mô hình cây thường tốt hơn; khi dữ liệu nhiều lên, mạng nơ-ron cải thiện nhanh và có thể vượt lên. Vì vậy cần giải quyết bài toán thiếu dữ liệu, tức P2."

#### 26. Legend là gì

**Gần đúng.** **Legend** là **bảng chú thích**, cho biết mỗi màu đường ứng với mô hình nào. Cả 5 đều là mô hình **khác ExcelFormer**, nhưng **không phải cái nào cũng là mạng nơ-ron**.

| Màu | Mô hình | Loại | Là mạng nơ-ron? |
|---|---|---|---|
| Xanh nhạt | XGBoost | Cây quyết định tăng cường (GBDT) | ❌ |
| Xanh đậm | CatBoost | Cây quyết định tăng cường (GBDT) | ❌ |
| Cam | MLP | DNN cơ bản, các lớp nối đầy đủ | ✅ |
| Hồng | SAINT | DNN kiểu Transformer: attention theo cột và theo hàng | ✅ |
| Đỏ | FT-Transformer | DNN kiểu Transformer: attention giữa các cột | ✅ |

**Mẹo nhớ:** tông **xanh** là **cây**, tông **ấm** (cam, hồng, đỏ) là **mạng nơ-ron**.

#### 27. Trục ngang và trục dọc

**Ngược lại nhé**, và trục dọc cũng không phải độ tin tưởng.

| Trục | Ý nghĩa |
|---|---|
| **Ngang** (→) | **% tập huấn luyện** được đem ra train |
| **Dọc** (↑) | **Điểm hiệu năng**: mô hình dự đoán tốt đến đâu trên dữ liệu kiểm tra |

```
Điểm (càng cao càng tốt)
  ↑
  │                    ●────────●
  │           ●───────
  │      ●───
  │   ●
  └───┴──┴───┴─────────┴────────┴──→  % dữ liệu train
      1% 5% 10%  ...  50%     100%
```

##### Đọc thử một điểm
Biểu đồ **jannis**, đường XGBoost, tại **1%**:

- **Ngang = 1%:** train bằng khoảng **540 mẫu** (1% của 54K).
- **Dọc ≈ 62,8:** đoán đúng khoảng **63 trên 100 mẫu** kiểm tra.

##### Trục dọc mỗi biểu đồ một độ đo

| Tập | Độ đo | Hiểu đơn giản |
|---|---|---|
| higgs-small | **AUC** | Lấy ngẫu nhiên 1 mẫu lớp dương và 1 mẫu lớp âm, khả năng mô hình chấm mẫu dương cao hơn |
| segmm-gpu | **−RMSE** | Sai số khi đoán một con số, thêm dấu trừ nên càng gần 0 càng tốt |
| jannis | **Accuracy** | Tỉ lệ đoán đúng |

#### 28. Ba đồ thị đang thể hiện điều gì

**DNN cần nhiều dữ liệu hơn mô hình cây (P2).**

```
Điểm
  ↑                                 ╭── DNN (vượt lên)
  │              ╭──────────────────┴── Cây
  │        ╭────╱
  │  Cây ─╯    ╱
  │           ╱
  │  DNN ────╯
  └──────────────────────────────────→  Dữ liệu train
     ít                          nhiều
```

*(Hình phác xu hướng chung, không phải số thật.)*

##### Ba ý rút ra
1. **Thêm dữ liệu** thì mô hình nào cũng **tốt lên**.
2. **Ít dữ liệu** (1%): **cây** đứng đầu ở cả 3 biểu đồ.
3. **Đủ dữ liệu** (100%): một **DNN** đứng đầu ở cả 3 biểu đồ.

##### Sao cần tới 3 đồ thị?
Để cho thấy xu hướng này **lặp lại ở ba loại bài toán**:

| Đồ thị | Loại bài toán | Đứng đầu: 1% → 100% |
|---|---|---|
| higgs-small | Phân loại nhị phân | CatBoost → FT-Transformer |
| segmm-gpu | Hồi quy | XGBoost → SAINT |
| jannis | Phân loại đa lớp | XGBoost → FT-Transformer |

**Lưu ý:** đây là xu hướng của mô hình **đứng đầu**, không phải DNN nào cũng thắng cây. Ví dụ MLP trên jannis ở 100% vẫn không vượt XGBoost.

##### Một câu để nói
> "Cả ba đồ thị cho thấy: dữ liệu ít thì mô hình cây tốt hơn, dữ liệu càng nhiều thì mạng nơ-ron càng bứt lên. Đó là lý do tác giả đề xuất tạo thêm dữ liệu bằng Hid-Mix và Feat-Mix."

#### 29. Ba biểu đồ có phải là ba vấn đề không

**Không.** Cả 3 biểu đồ cùng nói về **một vấn đề duy nhất: P2**. Chúng chỉ là **3 tập dữ liệu khác nhau** để chứng minh cùng một điều.

| Biểu đồ | ❌ Không phải | ✅ Thực ra là |
|---|---|---|
| higgs-small | P1 | **P2** trên bài toán phân loại nhị phân |
| segmm-gpu | P2 | **P2** trên bài toán hồi quy |
| jannis | P3 | **P2** trên bài toán phân loại đa lớp |

Giống như thử một loại thuốc trên **3 bệnh nhân**: 3 kết quả, nhưng cùng trả lời **một câu hỏi**.

##### Vậy P1 và P3 xem ở đâu?

| Vấn đề | Hình minh họa trong bài |
|---|---|
| **P1:** thiếu tính biến đổi xoay | **Hình 5** (Phụ lục B) |
| **P2:** cần nhiều dữ liệu | **Hình 1** |
| **P3:** lời giải quá mượt | **Hình 3** (ranh giới lởm chởm trên tập Higgs) |

#### 30. Cách đọc biểu đồ thật chi tiết

##### Đọc theo 6 bước, lấy **jannis** làm mẫu

###### Bước 1: Đọc tiêu đề
`jannis (54K)` = tập tên jannis, dùng **100%** thì có khoảng **54.000 mẫu huấn luyện**.

###### Bước 2: Đọc trục ngang (lượng dữ liệu)

| Mốc | 1% | 5% | 10% | 20% | 50% | 100% |
|---|---|---|---|---|---|---|
| Số mẫu (xấp xỉ) | 540 | 2.700 | 5.400 | 10.700 | 27.000 | 54.000 |

###### Bước 3: Đọc trục dọc (điểm)
`Acc.` = tỉ lệ đoán đúng (%). **Càng cao càng tốt.**

Các mốc 62, 64, 71, 74 **không chia đều**: đoạn 62→64 bị kéo giãn khoảng **gấp đôi** đoạn 64→71.

###### Bước 4: Đọc chú thích
Xanh = cây (XGBoost, CatBoost). Cam, hồng, đỏ = mạng nơ-ron (MLP, SAINT, FT-Transformer).

###### Bước 5: Lần theo từng đường, trái sang phải
*(Số ước lượng từ hình)*

| Dữ liệu | XGBoost | FT-Transformer | Ai cao hơn? |
|---|---|---|---|
| 1% | 62,8 | 62,4 | XGBoost (+0,4) |
| 5% | 66,6 | 65,1 | XGBoost (+1,5) |
| 10% | 68,4 | 67,9 | XGBoost (+0,5) |
| 20% | 70,2 | 70,3 | Gần như bằng |
| 50% | 71,6 | 71,9 | FT-Transformer (+0,3) |
| 100% | 72,6 | 73,3 | FT-Transformer (+0,7) |

###### Bước 6: So sánh theo 3 cách

| Cách nhìn | Câu hỏi | Trên jannis |
|---|---|---|
| **Dọc** (cùng một mốc %) | Đường nào ở trên? | Ở 1% là XGBoost, ở 100% là FT-Transformer |
| **Độ dốc** | Thêm dữ liệu lợi bao nhiêu? | Dốc mạnh trước 20%, sau đó thoải dần |
| **Giao nhau** | Khi nào đổi vị trí dẫn đầu? | Khoảng **20%** |

##### Áp dụng cho hai biểu đồ còn lại

| | higgs-small | segmm-gpu |
|---|---|---|
| Trục dọc | AUC | −RMSE (**số âm**: −0,016 tốt hơn −0,066) |
| Dẫn đầu ở 1% | CatBoost | XGBoost |
| Dẫn đầu ở 100% | FT-Transformer | SAINT |

##### Lưu ý
Khoảng cách trên jannis **khá nhỏ** (dưới 2 điểm ở các mốc trong bảng), và hình **không có độ lệch chuẩn**, nên đừng nói DNN "thắng áp đảo".

##### Nói khi chỉ vào hình
> "Trục ngang là tỉ lệ dữ liệu huấn luyện, trục dọc là độ chính xác. Bên trái, khi dữ liệu ít, đường XGBoost nằm trên. Đến khoảng 20% hai đường gặp nhau. Sang phải, FT-Transformer vượt lên."

#### 31. P2 và “độ tin cậy”

**Đúng**, nhưng cần nói rõ hai chỗ: đó là **DNN**, và **so với mô hình cây**.

| Cách nói | Đánh giá |
|---|---|
| "P2 là cần nhiều dữ liệu mới có độ tin cậy cao" | Thiếu chủ ngữ, vì mô hình nào cũng tốt lên khi thêm dữ liệu |
| "P2 là **DNN** cần **nhiều dữ liệu hơn** mới đạt **hiệu năng tốt và ổn định**; ít dữ liệu thì thường **thua mô hình cây**" | ✅ Đầy đủ |

##### Về chữ "độ tin cậy"
Bài gốc viết *robust performances*, nghĩa là **hiệu năng tốt và ổn định**. Nó **không phải** độ tự tin hay xác suất mà mô hình đưa ra.

Hình 1 chỉ cho thấy **điểm hiệu năng** (AUC, −RMSE, Accuracy), **không đo độ ổn định** vì không có độ lệch chuẩn. Khi chỉ vào hình, bạn nên nói **"hiệu năng"**.

##### Ví dụ trên jannis *(ước lượng từ hình)*

| Dữ liệu | XGBoost (cây) | FT-Transformer (DNN) |
|---|---|---|
| 5% | **66,6** | 65,1 |
| 100% | 72,6 | **73,3** |

##### Câu chuẩn
> "P2: DNN cần nhiều dữ liệu huấn luyện mới đạt hiệu năng tốt; khi dữ liệu ít, nó thường kém mô hình cây."

---

### E. P3: Lời giải quá mượt

#### 32. P3 là gì

##### P3: Lời giải quá mượt
**DNN thích đường dự đoán thay đổi từ từ**, trong khi dữ liệu bảng thường **nhảy đột ngột** tại một ngưỡng.

##### Ví dụ
Quy tắc thật: liệu pháp chỉ phù hợp với người **từ 18 đến 60 tuổi**.

**Thực tế (cây quyết định bắt được):**

```
 1 |            ┌────────────┐
   |            │            │
 0 |────────────┘            └──────────
   +------------18-----------60-------- Tuổi
```

**DNN quá mượt:**

```
 1 |                .------.
   |            .-'          '-.
 0 |___....---'                  '---..
   +------------18-----------60-------- Tuổi
```

**Hệ quả** *(xác suất giả định, ≥ 0,5 là phù hợp)*:

| Tuổi | Đáp án | Cây | DNN quá mượt | DNN đoán |
|---|---|---|---|---|
| 17 | 0 | 0 ✅ | 0,55 | 1 ❌ |
| 19 | 1 | 1 ✅ | 0,64 | 1 ✅ |
| 59 | 1 | 1 ✅ | 0,62 | 1 ✅ |
| 61 | 0 | 0 ✅ | 0,53 | 1 ❌ |

DNN sai ở **gần ranh giới**.

**Lưu ý:** DNN **có thể** học được đường gấp khúc nếu đủ dữ liệu, nhưng nó **có xu hướng** làm mượt.

##### Trong bài báo
**Hình 3:** trên tập Higgs, ranh giới giữa hai lớp rất **lởm chởm**, xen kẽ nhau.

##### Cách giải quyết: GLU
Thay mạng truyền thẳng bằng **GLU**: `z' = tanh(a) × b`

Hai nhánh **nhân** với nhau, giúp mô hình khớp tốt hơn các ranh giới bất thường. Theo bảng ablation (Bảng 4), thêm GLU cải thiện hạng từ **4,31 xuống 3,71** (càng thấp càng tốt).

##### Tóm cả ba

| | Vấn đề | Giải pháp |
|---|---|---|
| **P1** | Trộn cột, dễ bị cột vô ích làm nhiễu | SPA (kèm khởi tạo giảm tương tác) |
| **P2** | Cần nhiều dữ liệu | Hid-Mix, Feat-Mix |
| **P3** | Dự đoán quá mượt | GLU |

##### Một câu để nói
> "P3: DNN có xu hướng dự đoán thay đổi từ từ, nên khó bắt được các ranh giới đột ngột và bất thường của dữ liệu bảng."

---

### F. Mục 2: Công trình liên quan

#### 33. Giải thích Mục 2

Mình hiểu là **Mục 2 của bài báo: Related Work (Công trình liên quan)**, tức là **người khác đã làm gì và còn thiếu gì**.

##### 2.1 Dự đoán dữ liệu bảng

| Hướng nghiên cứu | Ý tưởng | Còn thiếu |
|---|---|---|
| **GBDT** (XGBoost) | Cây tăng cường | Vẫn được ưa dùng, nhất là bảng nhỏ |
| **Khối mạng mới** | Xử lý tương tác giữa các cột khác loại | Chưa vượt GBDT |
| **Mô phỏng cây** (TabNet, NODE) | DNN đi theo "đường quyết định" | Chưa vượt GBDT |
| **Phương pháp truyền thống, chính quy hóa** | Wide & Deep, DeepFM, TANGOS | Chưa vượt GBDT |
| **Biểu diễn đặc trưng** | Embedding, rời rạc hóa cột số | Chưa vượt GBDT |
| **Tự giám sát, huấn luyện trước** (XTab) | Học trước trên nhiều bảng | Khó chuyển giữa các lĩnh vực; XTab cải thiện ít |
| **TabPFN** | Huấn luyện trước cho bảng nhỏ | Tốt khi phân loại bảng nhỏ; kém hiệu quả với bảng lớn và hồi quy |

→ **Kết luận:** DNN vẫn kém GBDT, nhất là trên **bảng nhỏ**.

##### 2.2 Mixup và các cách tăng cường dữ liệu

**Mixup:** trộn trung bình hai mẫu.

| Mẫu | Tuổi | Phù hợp liệu pháp? |
|---|---|---|
| Ông cụ | 70 | Không |
| Cậu bé | 10 | Không |
| **Mẫu trộn** | (70 + 10) / 2 = **40** | **Không** (nhãn trộn), nhưng thực tế có thể **Có** ❌ |

| Phương pháp | Cách làm | Vấn đề |
|---|---|---|
| **Mixup** | Trộn trung bình đầu vào | Làm mô hình quá mượt |
| **ManifoldMix** | Trộn ở tầng ẩn | Tương tự Mixup |
| **CutMix** | Cắt ghép một phần (SAINT dùng cho bảng) | Bị cột vô ích ảnh hưởng nhiều |
| **SaliencyMix, PuzzleMix...** | Cắt ghép vùng ảnh | Không áp dụng trực tiếp cho bảng |
| **Kadra và cộng sự** | Thử nhiều kiểu tăng cường cho MLP | Chỉ hiệu quả trên ít tập, tốn công thử |

→ Vì vậy tác giả đề xuất **Hid-Mix** và **Feat-Mix**.

##### Một câu để nói
> "Đã có nhiều hướng cải tiến DNN cho dữ liệu bảng nhưng vẫn khó vượt mô hình cây, nhất là khi ít dữ liệu; còn các cách trộn dữ liệu từ thị giác máy tính lại không hợp với bảng."

#### 34. Các phương pháp ở 2.2 thuộc loại gì

**Không phải cả hai.** Chúng là **tăng cường dữ liệu (data augmentation)**: **tạo thêm mẫu huấn luyện mới** từ mẫu có sẵn.

| Loại | Làm gì | Dùng khi nào | Ví dụ trong bài |
|---|---|---|---|
| **Tiền xử lý** | Đổi **dạng** dữ liệu, không thêm mẫu | Cả huấn luyện lẫn kiểm tra | CatBoost Encoder, quantile transform |
| **Tăng cường dữ liệu** | **Thêm** mẫu mới | **Chỉ** khi huấn luyện | Mixup, CutMix, Feat-Mix, Hid-Mix |
| **Độ đo** | **Chấm điểm** mô hình | Khi đánh giá | AUC, Accuracy, nRMSE |

##### Vị trí trong quy trình

```
Bảng gốc ─► [Tiền xử lý] ─► [Tăng cường dữ liệu] ─► [Mô hình] ─► [Độ đo]
                              (chỉ khi train)                    (chấm điểm)
```

*(Riêng ManifoldMix và Hid-Mix trộn **bên trong** mô hình, sau khi dữ liệu đã đi qua một vài lớp.)*

##### Ví dụ
| | Mẫu 1 | Mẫu 2 | Mẫu mới (trộn 50/50) |
|---|---|---|---|
| Toán | 4 | 8 | 6 |
| Nhãn (đậu) | 0 | 1 | 0,5 |

Từ **2** mẫu có thêm mẫu **thứ 3** (đây là Mixup).

**Liên hệ:** các phương pháp này nhằm giải quyết **P2** (thiếu dữ liệu).

#### 35. Cách tăng cường dữ liệu của từng phương pháp

Dùng **cùng hai mẫu** để so sánh, tỉ lệ trộn **50/50** *(số giả định)*:

| Mẫu | Toán | Văn | SBD | Chỗ ngồi | Đậu |
|---|---|---|---|---|---|
| **A** | 4 | 8 | 100 | 2 | 0 |
| **B** | 8 | 6 | 200 | 6 | 1 |

##### 1. Mixup: **lấy trung bình** mọi cột
| Toán | Văn | SBD | Chỗ | Nhãn |
|---|---|---|---|---|
| 6 | 7 | 150 | 4 | **0,5** |

##### 2. ManifoldMix: lấy trung bình **ở tầng ẩn**
| A (ẩn) | B (ẩn) | Mẫu trộn | Nhãn |
|---|---|---|---|
| [0,2; 0,8] | [0,6; 0,4] | [0,4; 0,6] | **0,5** |

##### 3. CutMix: **tráo nguyên cột**
Lấy *Toán, SBD* từ A, còn lại từ B:

| Toán | Văn | SBD | Chỗ | Nhãn |
|---|---|---|---|---|
| **4** | 6 | **100** | 6 | 2/4 cột từ A → **0,5** |

##### 4. Feat-Mix (đề xuất): tráo cột, **tính độ quan trọng**
Độ quan trọng: Toán 0,6; Văn 0,3; SBD 0,05; Chỗ 0,05

| Toán | Văn | SBD | Chỗ | Nhãn |
|---|---|---|---|---|
| **4** | 6 | **100** | 6 | A góp 0,65 → 0,65×0 + 0,35×1 = **0,35** |

##### 5. Hid-Mix (đề xuất): **tráo chiều embedding**
Vector của cột Toán:

| A | B | Mẫu trộn | Nhãn |
|---|---|---|---|
| [**0,2**; 0,8; **0,5**; 0,1] | [0,9; **0,3**; 0,7; **0,6**] | [0,2; 0,3; 0,5; 0,6] | **0,5** |

Khác ManifoldMix: **tráo** từng số, không lấy trung bình.

##### 6. Các biến thể dành cho **ảnh**
*(Bài báo chỉ nhắc gộp; mô tả cách làm là kiến thức chung.)*

| Phương pháp | Cách chọn mảnh ảnh để ghép |
|---|---|
| AttentiveMix | Vùng mà một mạng chú ý nhiều nhất |
| SaliencyMix | Vùng nổi bật nhất |
| ResizeMix | Thu nhỏ cả ảnh rồi dán vào ảnh kia |
| PuzzleMix | Tối ưu vị trí ghép theo độ nổi bật và đặc điểm cục bộ |

Bảng không có "vùng ảnh" lân cận nhau, nên **không áp dụng trực tiếp**.

##### 7. Kadra và cộng sự
Không phải một cách trộn mới, mà là **thử và chọn tổ hợp** nhiều kỹ thuật có sẵn cho MLP.

##### Tóm lại

| Phương pháp | Trộn ở đâu | Cách trộn |
|---|---|---|
| Mixup | Đầu vào | Trung bình |
| ManifoldMix | Tầng ẩn | Trung bình |
| CutMix | Đầu vào | Tráo cột |
| **Feat-Mix** | Đầu vào | Tráo cột, nhãn theo độ quan trọng |
| **Hid-Mix** | Embedding | Tráo chiều |

---

### G. Mục 3: ExcelFormer

#### 36. Mục 3 và 3.1

##### Mục 3: ExcelFormer tổng quan (Hình 2)

```
Bảng ─► Tiền xử lý ─► Embedding ─► [ SPA ─► GLU ] × L ─► Đầu dự đoán ─► p
        (đổi thành số)  (mỗi cột      (lặp lại, L = 3)
                        thành 1 vector)
```

| Thành phần | Nhiệm vụ | Giải quyết |
|---|---|---|
| Embedding | Mỗi cột thành một vector (*token*) | |
| **SPA** | Cho các cột trao đổi thông tin **có kiểm soát** | P1 |
| **GLU** | Biến đổi từng vector | P3 |
| Đầu dự đoán | Ra kết quả | |

##### Mục 3.1: Giải quyết P1
**Vấn đề:** cột ít thông tin đóng góp ít, nhưng mô hình lại tốn thêm mẫu để học cách bỏ qua nó. Có **2 giải pháp**.

##### A. SPA
`z' = softmax( ((z·Wq)(z·Wk)ᵀ ⊕ M) / √d ) (z·Wv)`

| Ký hiệu | Nghĩa |
|---|---|
| `z` | Bảng vector: *f* cột × *d* chiều |
| `Wq, Wk, Wv` | Ma trận trọng số **học được** |
| `M` | Mặt nạ **cố định**: `−∞` (cài đặt dùng −10⁵) nếu I(cột nhận) > I(cột gửi), ngược lại `0` |
| `I(·)` | Độ quan trọng, đo bằng mutual information |

**Ví dụ** *(số giả định)*: Toán (0,6) > Văn (0,3) > SBD (0,05)

| Cột nhận | Điểm attention (Toán, Văn, SBD) | Sau mặt nạ | Sau softmax |
|---|---|---|---|
| Toán | 0, 1, 2 | 0, −∞, −∞ | **1; 0; 0** |
| Văn | 1, 1, 2 | 1, 1, −∞ | **0,5; 0,5; 0** |
| SBD | 1, 0, 0 | 1, 0, 0 | **0,58; 0,21; 0,21** |

Với vector giá trị Toán = [6, 0], Văn = [2, 4], SBD = [10, 10]:

| Cột | Đầu ra |
|---|---|
| Toán | **[6, 0]** |
| Văn | 0,5×[6, 0] + 0,5×[2, 4] = **[4, 2]** |
| SBD | **[6; 2,97]** |

Mặc định dùng **32 đầu attention** (multi-head).

##### B. Khởi tạo giảm tương tác (IAI)
`Var(w) = γ · Var_prev(w)`, với **γ = 10⁻⁴**

Trọng số SPA **lúc bắt đầu** được thu rất nhỏ (phương sai của He hoặc Xavier nhân γ), trung bình vẫn bằng 0.

| | Độ lệch chuẩn của trọng số *(giả định)* |
|---|---|
| Khởi tạo thường | 0,1 |
| IAI | 0,1 × √10⁻⁴ = **0,001** |

Vì có đường tắt `đầu ra = x + F(x)`:

| Giai đoạn | F(x) (phần SPA) | Mô hình |
|---|---|---|
| Đầu huấn luyện | ≈ 0 | Mỗi cột gần như **xử lý riêng** |
| Về sau | Lớn dần **nếu dữ liệu cho thấy có ích** | Chỉ bật các tương tác cần thiết |

**Khác ReZero, LayerScale:** hai cách đó nhân cả nhánh với một hệ số học được; IAI **làm nhỏ trực tiếp từng trọng số**.

##### Một câu để nói
> "SPA chặn cột kém quan trọng truyền thông tin sang cột quan trọng hơn; IAI làm cho tương tác giữa các cột ban đầu rất yếu, rồi chỉ tăng khi dữ liệu cần."

#### 37. SPA là gì (ví dụ đơn giản)

**SPA (Semi-Permeable Attention, attention bán thấm)** là attention **chỉ cho thông tin đi một chiều**: từ cột **quan trọng hơn** sang cột **kém quan trọng hơn**.

- **Attention:** mỗi cột "nhìn" các cột khác để lấy thêm thông tin.
- **Bán thấm:** một số hướng nhìn bị chặn.

##### Ví dụ
Độ quan trọng: **Toán > Văn > Số báo danh**
Giá trị: Toán = 6, Văn = 9, Số báo danh = 100 (nhiễu)

*(Đã đơn giản hóa: thực tế mỗi cột là một vector, và điểm attention do mô hình học.)*

**Attention thường:** cột nào cũng nhìn mọi cột, giả sử chia đều.

| Cột nhận | Toán | Văn | SBD | Giá trị mới |
|---|---|---|---|---|
| Toán | 1/3 | 1/3 | 1/3 | (6 + 9 + 100) / 3 = **38,3** |
| Văn | 1/3 | 1/3 | 1/3 | **38,3** |
| SBD | 1/3 | 1/3 | 1/3 | **38,3** |

→ Số báo danh làm hỏng cả Toán và Văn.

**SPA:** chỉ được nhìn cột **quan trọng bằng hoặc hơn** mình.

| Cột nhận | Toán | Văn | SBD | Giá trị mới |
|---|---|---|---|---|
| Toán | 1 | ❌ 0 | ❌ 0 | **6** |
| Văn | 1/2 | 1/2 | ❌ 0 | (6 + 9) / 2 = **7,5** |
| SBD | 1/3 | 1/3 | 1/3 | **38,3** |

→ Toán và Văn **không bị** số báo danh làm nhiễu.

##### Công thức trong bài
`z' = softmax((Q·Kᵀ + M) / √d) · V`

- `M = −∞` nếu cột nhận quan trọng hơn cột gửi, nên trọng số thành **0**.
- `M = 0` trong các trường hợp còn lại: giữ nguyên.
- Độ quan trọng đo bằng **mutual information** (mức độ một cột cho biết thông tin về nhãn).

##### Liên hệ với P1
SPA khiến mô hình **đối xử với các cột khác nhau**, thay vì trộn tất cả như nhau. Nhờ đó nó tận dụng được ý nghĩa riêng của từng cột.

#### 38. Vì sao cần khởi tạo giảm tương tác (IAI)

Mình hiểu **ppB** là **phương pháp B: Khởi tạo giảm tương tác (IAI)**.

##### Vì SPA chỉ chặn **một chiều**
Các đường còn lại vẫn mở, ví dụ Toán → Văn, Toán → SBD. Lúc **mới bắt đầu**, trọng số là **ngẫu nhiên**, nên các đường này trộn **lung tung** dù chưa biết có ích hay không.

##### Ví dụ: cột Văn = 5
*(Số giả định; Văn được nhận từ Toán và chính nó.)*

`Văn mới = Văn + F` (F là phần trộn từ attention)

| Lúc mới bắt đầu | F | Văn mới | Nhận xét |
|---|---|---|---|
| Chỉ có SPA | +3,2 (ngẫu nhiên) | **8,2** | Bị méo ngay từ đầu |
| SPA + **IAI** | +0,032 | **5,032** | Gần như **giữ nguyên** |

##### Sau đó thì sao?

| Tương tác | Dữ liệu cho thấy | Trọng số |
|---|---|---|
| Toán → Văn **có ích** | Dùng thì bớt sai | **Lớn dần** |
| Toán → SBD **vô ích** | Dùng không giúp gì | Thường **vẫn nhỏ** |

Nguyên tắc: **mặc định không trộn, chỉ trộn khi cần.**

##### Hai phương pháp bổ sung nhau

| | SPA | IAI |
|---|---|---|
| Kiểm soát | **Hướng nào** được truyền | **Mạnh bao nhiêu** lúc đầu |
| Tính chất | Cố định suốt quá trình | Chỉ đặt lúc đầu, sau đó học tiếp |

##### Sao không bỏ hẳn tương tác?
Vì tương tác giữa các cột **vẫn cần thiết**. Trong ví dụ thuốc X, Y trước đó, phải xét **cả hai** mới đoán được.

##### Bằng chứng: Bảng 4 (hạng càng thấp càng tốt)

| Cấu hình | Hạng |
|---|---|
| Gốc | 4,31 |
| + IAI | 3,87 |
| + SPA | 3,73 |
| **+ SPA + IAI** | **2,45** |

Dùng **cả hai** tốt hơn hẳn dùng riêng từng cái.

##### Một câu để nói
> "SPA chỉ chặn một chiều, nên cần thêm IAI để lúc đầu các cột gần như không trộn với nhau; mô hình chỉ tăng tương tác khi dữ liệu cho thấy có ích."

#### 39. 3.2: Lớp GLU

##### 3.2: Giải quyết P3 bằng lớp GLU

**Vấn đề:** dữ liệu bảng có ranh giới bất thường. Mạng truyền thẳng (**FFN**) trong Transformer **khớp phi tuyến kém hơn**, nên tác giả **thay FFN bằng GLU**.

##### Công thức

| | Công thức |
|---|---|
| **FFN thường** | `z' = Linear1( ReLU( Linear2(z) ) )` |
| **GLU** | `z' = tanh( Linear1(z) ) ⊙ Linear2(z)` |

- `⊙` là **nhân từng phần tử**.
- Cả hai đều có **2 lớp kết nối đầy đủ**, nên chi phí tương đương.
- GLU chuẩn dùng **sigmoid** (0 đến 1); bài này dùng **tanh** (−1 đến 1) vì dễ tối ưu hơn.

##### Ví dụ: vì sao GLU uốn được nhiều hơn?
Một đơn vị GLU *(trọng số giả định)*: `tanh(x − 5) × (x − 8)`

| x | tanh(x − 5) | x − 8 | Kết quả | Dấu |
|---|---|---|---|---|
| 3 | −0,96 | −5 | **4,82** | + |
| 6,5 | 0,91 | −1,5 | **−1,36** | − |
| 10 | 1,00 | 2 | **2,00** | + |

Kết quả đổi **+ → − → +**, tức **hai lần**.

FFN chỉ có **một** nơ-ron ẩn `w × ReLU(x − c) + b` thì chỉ đi **một chiều**, đổi dấu nhiều nhất **một lần**.

*(FFN nhiều nơ-ron vẫn tạo được đường này. Ví dụ chỉ cho thấy sức uốn của từng đơn vị.)*

##### GLU còn dùng ở lớp embedding
`zᵢ = tanh(fᵢ·Wᵢ,₁ + bᵢ,₁) ⊙ (fᵢ·Wᵢ,₂ + bᵢ,₂)`

Cột Toán sau chuẩn hóa `f = 0,5`, đổi thành vector 2 chiều:

| Bước | Chiều 1 | Chiều 2 |
|---|---|---|
| Nhánh tanh: tanh([1; −0,5]) | 0,76 | −0,46 |
| Nhánh còn lại | 3 | 1 |
| **Nhân lại** | **2,28** | **−0,46** |

Mỗi cột có **trọng số riêng**.

##### Vị trí trong mô hình
```
Embedding (GLU) ─► [ SPA ─► GLU ] ─► [ SPA ─► GLU ] ─► [ SPA ─► GLU ] ─► Dự đoán
                    trộn cột  biến đổi từng cột
```

##### Bằng chứng: Bảng 4 (hạng càng thấp càng tốt)

| Cấu hình | Hạng |
|---|---|
| Gốc | 4,31 |
| + GLU | **3,71** |
| + SPA + IAI | 2,45 |
| + SPA + IAI + GLU | **2,31** |

##### Một câu để nói
> "Tác giả thay mạng truyền thẳng bằng GLU, trong đó hai nhánh tuyến tính nhân với nhau qua hàm tanh, giúp khớp tốt hơn các ranh giới bất thường mà chi phí gần như không đổi."

#### 40. FFN làm gì và vì sao thay bằng GLU

##### FFN làm gì?
Sau khi attention **trộn giữa các cột**, FFN **biến đổi vector của từng cột**. Bước này **không trộn cột**.

```
              Attention (SPA)              FFN
Toán  ─►  ┐                  ┌─► Toán'  ─► FFN ─► Toán''
Văn   ─►  ├─ trao đổi nhau ──┼─► Văn'   ─► FFN ─► Văn''
SBD   ─►  ┘                  └─► SBD'   ─► FFN ─► SBD''
```

| Bước | Ví như |
|---|---|
| Attention | **Hỏi nhau** lấy thông tin |
| FFN | Mỗi người **tự suy nghĩ** về thông tin vừa nhận |

##### Ví dụ với vector z = [2; −1]
*(Cho các lớp tuyến tính giữ nguyên số, để dễ thấy.)*

| | Bước tính | Kết quả |
|---|---|---|
| **FFN** | ReLU([2; −1]) | **[2; 0]**: số âm bị **bỏ** |
| **GLU** | tanh([2; −1]) ⊙ [2; −1] = [0,96; −0,76] ⊙ [2; −1] | **[1,93; 0,76]** |

##### Tại sao thay bằng GLU?

| Lý do | Giải thích |
|---|---|
| **Dữ liệu bảng có ranh giới bất thường** (P3) | Cần mô hình uốn được linh hoạt hơn |
| **GLU phi tuyến mạnh hơn** | Hai nhánh **nhân** nhau: một nhánh điều khiển nhánh kia cho qua nhiều, ít, hoặc đảo dấu |
| **Chi phí tương đương** | Vẫn 2 lớp tuyến tính |
| **Thực nghiệm tốt hơn** | Bảng 4: hạng **4,31 → 3,71** |

**Lưu ý khi hỏi đáp:** bài báo **không chứng minh bằng lý thuyết** rằng GLU khớp ranh giới bất thường tốt hơn. Bằng chứng là **thực nghiệm** (bảng ablation). GLU cũng **không phải** ý mới của tác giả.

##### Một câu để nói
> "FFN xử lý riêng vector của từng cột sau attention. Tác giả thay nó bằng GLU vì phép nhân hai nhánh giúp mô hình linh hoạt hơn, kết quả tốt hơn mà chi phí gần như không đổi."

#### 41. 3.3: Phần còn lại của ExcelFormer

##### 3.3: Phần còn lại của ExcelFormer
Gồm **tiền xử lý** ở đầu và **đầu dự đoán** ở cuối.

```
Bảng ─► [Tiền xử lý] ─► Embedding ─► (SPA + GLU) × 3 ─► [Đầu dự đoán] ─► p
         ▲ 3.3                                           ▲ 3.3
```

##### A. Tiền xử lý
Làm tương tự các công trình trước (ví dụ FT-Transformer).

| Loại cột | Cách xử lý |
|---|---|
| **Số** | **Quantile transformation** |
| **Phân loại (chữ)** | **CatBoost Encoder** |

**Cột số:** thay giá trị bằng **vị trí xếp hạng** của nó *(minh họa với thang 0 đến 1)*.

| Thu nhập (triệu) | 5 | 6 | 7 | 8 | **100** |
|---|---|---|---|---|---|
| Sau biến đổi | 0 | 0,25 | 0,5 | 0,75 | **1** |

→ Giá trị bất thường **100** không còn quá chênh lệch.

**Cột chữ:**

| Trường | A | B |
|---|---|---|
| Số thay thế | 0,17 | 0,83 |

##### B. Đầu dự đoán
Nhận đầu ra của khối cuối cùng.

`p = φ( Linear_d( P-ReLU( Linear_f( z^(L) ) ) ) )`

| Bước | Làm gì | Kích thước |
|---|---|---|
| `z^(L)` | Mỗi cột một vector | f × d |
| `Linear_f` | **Gộp thông tin các cột** | C × d |
| `P-ReLU` | Số âm được **nhân hệ số học được** (không bỏ hẳn) | C × d |
| `Linear_d` | **Nén chiều vector** | C |
| `φ` | Đổi thành kết quả | C |

##### Ví dụ: 3 cột, vector 2 chiều, đậu / rớt (C = 1)
*(Trọng số giả định.)*

**Đầu vào:** Toán = [2; 1], Văn = [1; −1], SBD = [0; 3]

| Bước | Tính | Kết quả |
|---|---|---|
| 1. `Linear_f` | 1×Toán + 0,5×Văn − 0,5×SBD | [2,5; −1] |
| 2. `P-ReLU` (hệ số 0,25) | −1 × 0,25 | [2,5; −0,25] |
| 3. `Linear_d` | 1×2,5 + 2×(−0,25) − 1 | 1,0 |
| 4. `sigmoid` | sigmoid(1,0) | **0,73 → Đậu** |

##### Hàm φ theo loại bài toán

| Bài toán | C | φ |
|---|---|---|
| Phân loại nhị phân | 1 | sigmoid |
| Phân loại đa lớp | Số lớp | softmax, ví dụ điểm [2; 1; 0] → [0,67; 0,24; 0,09] |
| Hồi quy | 1 | sigmoid *(theo bài báo)* |

**Lưu ý hỏi đáp:** sigmoid chỉ cho ra số từ 0 đến 1, nên dùng cho **hồi quy** là **bất thường**, và bài báo không giải thích.

##### Một câu để nói
> "Trước khi vào mô hình, cột số được biến đổi quantile và cột chữ được mã hóa bằng CatBoost Encoder; cuối cùng đầu dự đoán gộp thông tin giữa các cột, nén vector và cho ra kết quả."

#### 42. 3.3 phần A: từng cách xử lý

Phần A có **2 cách xử lý**.

##### 1. Quantile transformation (cho cột **số**)
**Ý tưởng:** quan tâm giá trị **đứng thứ mấy**, không quan tâm nó lớn bao nhiêu.

**Cột thu nhập (triệu):** 7, 5, **100**, 6, 8

| Bước | Làm gì | Kết quả |
|---|---|---|
| 1 | Sắp xếp | 5, 6, 7, 8, 100 |
| 2 | Đánh thứ hạng từ 0 | 0, 1, 2, 3, 4 |
| 3 | Chia cho (số mẫu − 1) = 4 | 0; 0,25; 0,5; 0,75; 1 |

**So với co giãn thông thường** `(x − 5) / 95`:

| Thu nhập | 5 | 6 | 7 | 8 | 100 |
|---|---|---|---|---|---|
| Co giãn thường | 0 | 0,01 | 0,02 | 0,03 | 1 |
| **Quantile** | 0 | **0,25** | **0,5** | **0,75** | 1 |

→ Cách thường làm 4 người đầu **dính chùm**; quantile **giãn đều** họ.

**Gặp giá trị mới** (dựa trên tập huấn luyện):

| Giá trị mới | Vị trí | Kết quả |
|---|---|---|
| 6,5 | Giữa 6 và 7 | **0,375** |
| 200 | Vượt lớn nhất | **1** |

*(Thư viện còn có thể đổi tiếp sang phân phối chuẩn, ví dụ 0,25 → −0,67; 0,5 → 0; 0,75 → 0,67. Bài báo không nói chọn kiểu nào.)*

##### 2. CatBoost Encoder (cho cột **chữ**)
**Ý tưởng:** thay mỗi chữ bằng **trung bình nhãn** của nhóm đó.

`số = (tổng nhãn của nhóm + trung bình chung) / (số mẫu của nhóm + 1)`

**Khi huấn luyện** chỉ tính trên các dòng **phía trên** (trung bình chung = 0,5):

| Dòng | Trường | Đậu | Tính | Số |
|---|---|---|---|---|
| 1 | A | 0 | (0 + 0,5) / 1 | 0,50 |
| 2 | B | 1 | (0 + 0,5) / 1 | 0,50 |
| 3 | A | 0 | (0 + 0,5) / 2 | 0,25 |
| 4 | B | 1 | (1 + 0,5) / 2 | 0,75 |

**Khi kiểm tra** dùng toàn bộ tập huấn luyện:

| Trường | Tính | Số |
|---|---|---|
| A | (0 + 0,5) / 3 | **0,17** |
| B | (2 + 0,5) / 3 | **0,83** |
| C (mới) | trung bình chung | **0,50** |

**Vì sao chỉ nhìn dòng phía trên?** Nếu tính cả dòng hiện tại, con số sẽ **chứa luôn đáp án** của dòng đó (**rò rỉ nhãn**), mô hình học vẹt.

##### So sánh

| | Quantile | CatBoost Encoder |
|---|---|---|
| Cột | Số | Chữ |
| Dựa vào | Thứ hạng | Nhãn trung bình |
| Có dùng đáp án? | ❌ | ✅ |
| Kết quả | Một số | Một số |

##### Một câu để nói
> "Cột số được đổi theo thứ hạng để giá trị bất thường không làm lệch dữ liệu; cột chữ được thay bằng trung bình nhãn của từng nhóm, tính sao cho không lộ đáp án."

---

### H. Mục 4 đến Phụ lục

#### 43. Tóm tắt chi tiết phần còn lại

##### Phần còn lại của bài báo: Mục 4 → Phụ lục
*(Ví dụ có ghi "giả định" là số tự đặt; số trong các bảng kết quả lấy từ bài báo.)*

###### Mục 4: Giải quyết P2 bằng tăng cường dữ liệu
**Lý do:** Mixup ép mô hình thay đổi **tuyến tính** giữa hai mẫu, trái với ranh giới bất thường của bảng (Hình 3). Tác giả đề xuất 2 cách khác.

`λ` được lấy ngẫu nhiên từ phân phối **Beta(α, α)**.

###### Hid-Mix: tráo **chiều embedding**
`z_m = S_H ⊙ z₁ + (1 − S_H) ⊙ z₂`  `y_m = λ·y₁ + (1 − λ)·y₂`

**Ví dụ** (giả định): d = 4, λ = 0,75, nên lấy 3 chiều từ mẫu 1; y₁ = 0, y₂ = 1.

| | Chiều 1 | Chiều 2 | Chiều 3 | Chiều 4 | Nhãn |
|---|---|---|---|---|---|
| Mẫu 1 | **0,2** | **0,8** | **0,5** | 0,1 | 0 |
| Mẫu 2 | 0,9 | 0,3 | 0,7 | **0,6** | 1 |
| Mẫu mới | 0,2 | 0,8 | 0,5 | 0,6 | **0,25** |

Mọi cột đều tráo ở **cùng vị trí chiều**. Tác giả cho rằng nó hoạt động giống **bagging**, giúp giảm nhiễu.

###### Feat-Mix: tráo **cột**, nhãn theo **độ quan trọng**
`x_m = s_F ⊙ x₁ + (1 − s_F) ⊙ x₂`  `y_m = Λ·y₁ + (1 − Λ)·y₂`
`Λ = tổng độ quan trọng các cột lấy từ mẫu 1 / tổng độ quan trọng mọi cột`

**Ví dụ** (giả định): λ = 0,5, lấy 2/4 cột từ mẫu 1.

| | Toán (0,6) | Văn (0,3) | SBD (0,05) | Chỗ (0,05) | Nhãn |
|---|---|---|---|---|---|
| Mẫu 1 | **4** | 8 | **100** | 2 | 0 |
| Mẫu 2 | 8 | **6** | 200 | **6** | 1 |
| Mẫu mới | 4 | 6 | 100 | 6 | Λ = 0,65 → **0,35** |

###### Mục 5: Huấn luyện và hàm mất mát
- Có thể dùng nối tiếp (Feat-Mix → embedding → Hid-Mix), nhưng trên mỗi tập tác giả **chỉ dùng một** cách.

| Bài toán | Hàm mất mát | Ví dụ (giả định) |
|---|---|---|
| Phân loại | Cross-entropy | Đoán 0,73, nhãn 1: −ln 0,73 = **0,31**. Nhãn trộn 0,35: **0,96** |
| Hồi quy | MSE | Đoán 7,5, thật 8: (−0,5)² = **0,25** |

###### Mục 6: Thực nghiệm

###### 6.1 Thiết lập

| Mục | Giá trị |
|---|---|
| Kiến trúc | L = 3, d = 256, 32 đầu attention, dropout 0,3 |
| Huấn luyện | AdamW, tốc độ học 10⁻⁴, không weight decay, α = 0,5, dừng sớm (patience 32) |
| Dữ liệu | **96** bảng nhỏ (< 10.000 mẫu), **21** bảng lớn (đến 581.835) |
| Chia dữ liệu | 1.000 mẫu → **640** train, **160** validation, **200** test |
| Tinh chỉnh | Optuna. **Mix Tuned:** chỉ phần trộn. **Fully Tuned:** tất cả |
| So sánh | XGBoost, CatBoost, FTT, SAINT, MLP, DCN v2, AutoInt, TabPFN, TransTab, XTab |
| Độ đo | AUC, ACC, nRMSE; tổng hợp bằng **hạng trung bình** |

**Ví dụ hạng trung bình** (giả định):

| Mô hình | Tập 1 | Tập 2 | Hạng TB |
|---|---|---|---|
| A | 1 | 2 | **1,5** (tốt nhất) |
| B | 2 | 1 | **1,5** |
| C | 3 | 3 | **3** |

###### 6.2 Kết quả chính *(hạng càng thấp càng tốt)*

**Bảng 1: 96 tập nhỏ**

| Cấu hình ExcelFormer | ExcelFormer | XGBoost đã tinh chỉnh |
|---|---|---|
| Không tăng cường (tinh chỉnh) | 4,11 | 4,20 |
| Feat-Mix (mặc định) | 3,91 | 4,21 |
| Hid-Mix (mặc định) | 3,62 | 4,29 |
| **Mix Tuned** | **3,20** | 4,34 |
| Fully Tuned | 3,41 | 4,28 |

**Bảng 2: 21 tập lớn**

| Mô hình | Mặc định | Đã tinh chỉnh |
|---|---|---|
| XGBoost | 8,52 | 4,29 |
| CatBoost | 7,52 | 6,24 |
| FTT | 6,71 | 5,19 |
| ExcelFormer | Feat-Mix 6,62; Hid-Mix **4,76** | Mix 2,38; Fully **2,05** |

###### 6.3 Có "chắc ăn" không? (Bảng 3)
Chia nhóm theo **loại bài toán, số mẫu, số cột**.

| Nhóm | Hid-Mix (mặc định) | Đối thủ tốt nhất |
|---|---|---|
| Phân loại | **3,88** | TabPFN 4,01 |
| Hồi quy | 3,81 | **XGBoost 3,43** |
| Từ 16 cột trở lên | **3,62** | CatBoost 4,17 |

Bản **Mix Tuned đứng đầu mọi nhóm**.

###### 6.4 Ablation (bỏ hoặc thêm từng phần)

**Bảng 4:** gốc 4,31 → IAI 3,87 → SPA 3,73 → GLU 3,71 → SPA+IAI 2,45 → **đủ cả 2,31**

**Bảng 5** (so sánh trong cùng một kiến trúc):

| Tăng cường | Trên FT-Transformer | Trên ExcelFormer |
|---|---|---|
| Không | 3,28 | 3,68 |
| Mixup | 3,80 | 3,46 |
| CutMix | 2,91 | 2,88 |
| Feat-Mix | 2,50 | 2,38 |
| **Hid-Mix** | **2,24** | **2,36** |

###### Mục 7: Kết luận
SPA + IAI, GLU, Hid-Mix và Feat-Mix tạo nên ExcelFormer, được tác giả cho là **vượt GBDT và DNN mà không cần tinh chỉnh**.

###### Phụ lục

###### A. Feat-Mix hơn CutMix? (Bảng 6, thêm cột nhiễu)

| Tập (AUC) | CutMix: sạch → nhiễu | Feat-Mix: sạch → nhiễu |
|---|---|---|
| Diabetes | 0,822 → 0,809 | 0,837 → **0,834** |
| Campus | 0,972 → 0,938 | 0,980 → **0,969** |

Feat-Mix cao hơn và **giảm ít hơn**.

###### B. Thử xoay dữ liệu (Hình 5)
Cây giảm mạnh nhất; ExcelFormer giảm **nhiều hơn FTT**, tức là dựa vào từng cột nhiều hơn.

###### C. Không gian tinh chỉnh (Bảng 8–10)
ExcelFormer tinh chỉnh **50** lần; không gian của XGBoost, CatBoost ghi **500** lần.

###### D. Thời gian (Bảng 7, trung bình 5 tập)

| XGBoost (tinh chỉnh) | CatBoost (tinh chỉnh) | ExcelFormer (mặc định) |
|---|---|---|
| 790 giây | 1.407 giây | **96 giây** |

###### E. Cách tính độ đo
- Độ quan trọng cột: mutual information của `sklearn`.
- AUC chuẩn hóa: điểm 0,80; 0,85; 0,90 → **0; 0,5; 1**.

###### F, G. Dữ liệu và kết quả chi tiết
Bảng 11–13 mô tả 117 tập; Bảng 14–15 ghi điểm từng tập.

###### ⚠️ Chỗ dễ bị hỏi

| Vấn đề | Chi tiết |
|---|---|
| "Không cần tinh chỉnh" | Bảng lớn: mặc định 4,76 **thua** XGBoost tinh chỉnh 4,29 |
| Vẫn phải chọn Hid-Mix hay Feat-Mix | Đây cũng là một lựa chọn cần tinh chỉnh |
| Mixup "có hại" | Hại trên FTT, nhưng trên ExcelFormer lại **tốt hơn không dùng** |
| Số lần tinh chỉnh | Mục 6.1 nói bảng nhỏ 50 lần, Bảng 9–10 ghi 500: **chưa rõ** |
| Nhanh hơn 8–15 lần | Là tỉ số trung bình; riêng higgs-small chỉ khoảng 2,7–4,5 lần |
| Lỗi nhỏ | "GRU" phải là GLU; chú thích Hình 5 không khớp trục (20 và 15 seed) |
| Dữ liệu | Có vẻ có tập **trùng lặp** trong 96 tập nhỏ |
