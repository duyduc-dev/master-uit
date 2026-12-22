# Giải thích từng tab của explainer.html

Các số trong hình là số ví dụ, không phải trọng số đã huấn luyện. Nguồn: báo cáo tái hiện ExcelFormer (§3.3–3.5, Table 3–4).

## 0. Transformer là gì

Một kiểu mạng nơ-ron, ban đầu dùng cho văn bản. Điểm chính là **attention**: cho các phần tử đầu vào trao đổi thông tin với nhau.

**Token** là một dãy số. Với văn bản, mỗi token là một từ hoặc mảnh từ. Với bảng (ExcelFormer), mỗi cột của một hàng thành một token.

**Một khối Transformer có 2 bước:**

```
token vào
① Attention   các token hỏi nhau       (trao đổi GIỮA các cột)
② FFN         mỗi token tự xử lý       (RIÊNG từng token)
token ra  →  lặp nhiều khối  →  dự đoán
```

Ví dụ attention (số tự chọn): token "thu nhập" chú ý đến thu nhập 0,5, tuổi 0,1, trễ hạn 0,4 rồi trộn theo tỉ lệ đó.

**ExcelFormer sửa gì:**

| Phần | Transformer cho bảng thường | ExcelFormer |
|---|---|---|
| Tạo token | Linear | GLU |
| Attention | token nào cũng hỏi được token nào | **SPA** (Semi-Permeable Attention): cột quan trọng không lấy thông tin từ cột kém quan trọng hơn |
| Sau attention | FFN | **GLU** |

Khối SPA + GLU lặp 3 lần, rồi qua prediction head.

## 1. GLU

- **GLU** = **Gated Linear Unit** (đơn vị tuyến tính có cổng).
- **FFN** = **Feed-Forward Network** (mạng truyền thẳng).

### Ba phép tính cơ bản

**Linear: cộng điểm có trọng số**, `Linear(z) = W·z + b`

```
tuổi = 30, thu nhập = 10 (triệu)
điểm = 0,1 × 30 + 0,5 × 10 − 6 = 2
```

`0,1` và `0,5` là trọng số (W), `−6` là bias (b); mô hình tự học các số này. Trong mô hình thật, đầu vào là các số trong token, không phải tuổi hay thu nhập trực tiếp.

**ReLU và tanh**

| x | −3 | −1 | 0 | 1 | 3 |
|---|---|---|---|---|---|
| ReLU(x): số âm thành 0 | 0 | 0 | 0 | 1 | 3 |
| tanh(x): ép về −1 đến 1 | −0,995 | −0,76 | 0 | 0,76 | 0,995 |

### FFN là gì

Phần đứng sau attention trong mỗi khối Transformer, xử lý riêng từng token: **Linear → ReLU → Linear**.

```
đầu vào [30, 10]
Linear  →  [2, −3]    tính 2 điểm trung gian
ReLU    →  [2,  0]    bỏ điểm âm
Linear  →  1,5        gộp lại: 0,75 × 2 + 1 × 0
```

ReLU cần thiết vì xếp nhiều Linear liền nhau vẫn chỉ ra một Linear.

### GLU là gì

Hai nhánh Linear chạy song song (trọng số riêng) rồi **nhân** từng phần tử (⊙):

```
z′ = tanh( Linear₁(z) ) ⊙ Linear₂(z)
     └──── cổng ──────┘   └ giá trị ┘
```

Cổng quyết định cho qua bao nhiêu: gần 0 thì chặn, gần ±1 thì cho qua (−1 là đảo dấu).

```
z = [2, −1]   (trọng số tự chọn, b = 0)
① Linear₁(z) = [3, 0]
② tanh       = [0,995 ; 0]      ← cổng: ô 1 mở, ô 2 đóng
③ Linear₂(z) = [4, 5]           ← giá trị
④ ② ⊙ ③      = [3,98 ; 0]       ← 5 bị chặn vì cổng bằng 0
```

### Tại sao GLU thay FFN

Dữ liệu bảng hay đổi **đột ngột tại một ngưỡng**, còn FFN **có xu hướng** cho đường **quá mượt** (vấn đề **P3**).

```
Thực tế cần:           FFN hay vẽ ra:

        ┌──────                  ╱‾‾‾
        │                      ╱
────────┘                ____╱
        22                       22
```

Ví dụ: từ 22 tuổi mới dễ được vay. Đường quá mượt sẽ chấm người 21 tuổi và 23 tuổi gần giống nhau.

### GLU giải quyết như thế nào

Cổng tanh **tự dừng** ở −1 và +1, nên dễ tạo kiểu "bật/tắt tại ngưỡng", giống một lần chia của cây quyết định. GLU vẫn có 2 lớp tuyến tính nên chi phí gần như FFN.

Ví dụ (số tự chọn): khả năng duyệt = 0,5 + 0,3 · tanh(1,3·(tuổi − 22))

| Tuổi | 18 | 21 | 23 | 26 |
|---|---|---|---|---|
| Cổng | −1,00 | −0,86 | +0,86 | +1,00 |
| Khả năng duyệt | 0,20 | 0,24 | 0,76 | 0,80 |

### Kết quả

Hạng trung bình, thấp hơn là tốt hơn:

| | Không GLU | Có GLU |
|---|---|---|
| Paper | 4,31 | 3,71 |
| Nhóm, 48 bộ nhỏ | 3,55 | 4,06 |
| Nhóm, 5 bộ lớn | 4,20 | 5,80 |

Paper không chứng minh lý thuyết, chỉ có ablation. Nhóm **chưa tái hiện được** lợi ích của GLU.

### Script thuyết trình (slide 14–15, khoảng 2 phút)

**Slide 14: GLU thay mạng truyền thẳng**

> Phần tiếp theo là cách ExcelFormer giải quyết vấn đề P3: lời giải quá mượt.
>
> Trong Transformer thông thường, sau attention là **FFN, Feed-Forward Network**, tức mạng truyền thẳng. Nó gồm hai lớp tuyến tính nối tiếp, ở giữa là ReLU. FFN có xu hướng cho đường thay đổi từ từ, trong khi dữ liệu bảng hay đổi đột ngột tại một ngưỡng.
>
> Vì vậy tác giả thay FFN bằng **GLU, Gated Linear Unit**, tức đơn vị tuyến tính có cổng. GLU có hai nhánh chạy song song.
>
> Mỗi nhánh bắt đầu bằng một lớp **Linear**, nghĩa là nhân đầu vào với trọng số rồi cộng bias. Hai lớp này có trọng số riêng.
>
> Nhánh thứ nhất đi qua **tanh**, hàm ép mọi số về khoảng từ âm 1 đến 1. Nhánh này đóng vai trò **cái cổng**. Nhánh thứ hai là **giá trị**, tức nội dung cần truyền đi.
>
> Hai nhánh nhân với nhau từng phần tử. Cổng gần 0 thì thông tin bị chặn, cổng gần 1 hoặc âm 1 thì thông tin đi qua, với âm 1 là đảo dấu.
>
> GLU vẫn chỉ có hai lớp tuyến tính, nên chi phí gần như FFN.
>
> Ở cột bên phải, cơ chế cổng này còn được dùng để biến mỗi giá trị trong bảng thành một token. Mỗi cột có bộ trọng số riêng.

**Slide 15: ví dụ duyệt vay theo tuổi**

> Để dễ hình dung, xét khả năng được duyệt vay theo tuổi. Dưới 22 tuổi thì thấp, từ 22 đến 60 thì cao, trên 60 lại thấp. Đây là hai bậc thang.
>
> Với FFN, mỗi đơn vị ReLU chỉ gấp đường tại một chỗ, nên hai đơn vị không đủ để tạo hai bậc.
>
> Với GLU, ta dùng hai cổng. Cổng thứ nhất đổi từ âm 1 sang 1 quanh tuổi 22, cổng thứ hai đổi quanh tuổi 60.
>
> Thay vào công thức: người 15 tuổi được **0,2**, người 40 tuổi được **0,8**, người 70 tuổi được **0,3**.
>
> Như vậy mỗi cổng hoạt động giống một lần chia của cây quyết định. Em xin lưu ý đây là ví dụ minh họa với tham số chọn tay, và trong thực nghiệm nhóm em chưa tái hiện được lợi ích của GLU. Em sẽ nói rõ ở phần kết quả.

**Nếu thầy hỏi**

| Câu hỏi | Trả lời |
|---|---|
| FFN không làm được bậc thang sao? | Làm được nếu đủ đơn vị và trọng số lớn. GLU chỉ làm việc đó dễ hơn. |
| Sao dùng tanh mà không dùng sigmoid? | Paper nói tanh có tính chất tối ưu tốt hơn, dẫn LeCun et al. |
| Sao nhóm không thấy GLU có lợi? | Nhóm chưa xác định được nguyên nhân. Quy mô nhỏ hơn paper nên chỉ xem là xu hướng, chưa đủ để kết luận GLU không có tác dụng. |

#### Giải thích chi tiết (để hiểu, không cần đọc khi thuyết trình)

**1. FFN không làm được bậc thang sao?**

Làm được. Một bậc cần 2 đơn vị ReLU: một cái bắt đầu đi lên, một cái chặn lại.

`y = ReLU(10·(tuổi−22)) − ReLU(10·(tuổi−22) − 1)`

| Tuổi | 21 | 22 | 22,1 | 30 |
|---|---|---|---|---|
| ReLU thứ nhất | 0 | 0 | 1 | 80 |
| ReLU thứ hai | 0 | 0 | 0 | 79 |
| Hiệu | 0 | 0 | 1 | 1 |

Hai đơn vị phải khớp nhau chính xác, còn cổng tanh tự phẳng sẵn.

**2. Sao dùng tanh mà không dùng sigmoid?**

GLU gốc dùng sigmoid, tác giả đổi sang tanh.

| | sigmoid | tanh |
|---|---|---|
| Khoảng giá trị | 0 đến 1 | −1 đến 1 |
| Đầu vào bằng 0 | cho qua 0,5 | cho qua 0 |
| Đảo dấu giá trị được không | không | được |
| Độ dốc lớn nhất | 0,25 | 1 |

LeCun et al. cho rằng hàm có đầu ra cân quanh 0 và dốc hơn thì huấn luyện thuận lợi hơn. Paper chỉ dẫn lại ý này, không có thí nghiệm so hai hàm.

**3. Sao nhóm không thấy GLU có lợi?**

Chưa biết chắc. Các giả thuyết chưa kiểm:

- Ít dữ liệu hơn: 48 bộ nhỏ thay vì 96, 3 lần chạy thay vì 5 trên bộ lớn.
- Dao động lớn trên bộ nhỏ: 3,55 ± 1,76 so với 4,06 ± 1,93.
- Khác cài đặt: code của tác giả khởi tạo nhỏ cả trọng số của GLU, không chỉ attention. Cần xem biến thể "+GLU" của nhóm khởi tạo thế nào (hỏi Hồ Sĩ Đức).

Không nên chỉ nói "do ít tập dữ liệu": trên bộ lớn +GLU đứng cuối khá ổn định (5,80 ± 0,45).

## 2. Prediction Head

**Việc nó làm:** sau 3 khối SPA+GLU còn một ma trận 4 đặc trưng × 4 chiều. Head biến nó thành **một dự đoán**.

```
z (4×4) → ① Linear_f (trộn 4 đặc trưng) → 1×4
        → ② P-ReLU (số âm × a)
        → ③ Linear_d (4 chiều → C)
        → ④ sigmoid / softmax → p
```

**Trong HTML:**

- **Thanh trượt w_f:** mức đóng góp của từng đặc trưng (thu nhập, tuổi, trễ hạn, nợ). Kéo là thấy p đổi.
- **Thanh a:** độ dốc phần âm của P-ReLU.
- **Nút nhị phân / đa lớp:** nhị phân ra một xác suất duyệt/từ chối, đa lớp ra 3 xác suất có tổng bằng 1.

**Lưu ý:** demo tính f→1 rồi d→C như code công bố của tác giả. Eq. 10 trong báo cáo không nêu kích thước trung gian.

### Hiểu ví dụ trên slide 16–17

**Ba cột GK1–GK3** là 3 chiều của token (d = 3). Slide không định nghĩa chữ "GK"; nên đổi thành d₁, d₂, d₃. Ba số này do mô hình tự học, không có tên cụ thể. Mô hình thật dùng d = 256.

```
Thu nhập → [0,8 ; −0,5 ; 0,9]
```

**Khách A (f = 4, d = 3):**

```
① gộp 4 hàng, riêng từng cột. Cột d₁:
   0,9×0,8 + 0,2×0,2 + 0,8×0,9 + 0,02×(−0,3) + 0,1 = 1,57
   → h = [1,57 ; −0,32 ; 1,47]
② P-ReLU (a = 0,25): [1,57 ; −0,08 ; 1,47]
③ 1×1,57 + (−0,8)×(−0,08) + 0,7×1,47 + 0,05 = 2,72
④ sigmoid(2,72) = 94% → DUYỆT
```

Slide 16 ghi "Eq. (9) trong báo cáo của nhóm", báo cáo hiện tại là Eq. (10).

**Cột W_f là gì?** Trọng số (*weight*) của từng đặc trưng (*feature*): mỗi thông tin đóng góp bao nhiêu khi gộp lại. Mô hình tự học; số trên slide chỉ để minh hoạ. Khác với I ở SPA và Feat-Mix (tính trước từ dữ liệu bằng mutual information).

**Làm sao ra 1,57 ; −0,32 ; 1,47?** Nhân mỗi ô với W_f cùng hàng, cộng dọc cả 4 hàng, rồi cộng bias 0,1 một lần.

| | GK1 | GK2 | GK3 |
|---|---|---|---|
| Thu nhập (× 0,9) | 0,720 | −0,450 | 0,810 |
| Tuổi (× 0,2) | 0,040 | −0,060 | 0,080 |
| Trễ hạn (× 0,8) | 0,720 | 0,080 | 0,480 |
| Mã KH (× 0,02) | −0,006 | 0,014 | 0,002 |
| Bias | 0,100 | 0,100 | 0,100 |
| **Tổng** | **1,574** | **−0,316** | **1,472** |

Lỗi hay gặp: `0,8 × 0,9 + 0,1 = 0,82` mới chỉ tính hàng Thu nhập, còn thiếu 3 hàng.

**Số âm nhân a ở đâu trong công thức?** `a` nằm bên trong hàm P-ReLU, công thức trên slide chỉ ghi tên hàm:

```
P-ReLU(x) = x        nếu x ≥ 0
          = a · x    nếu x < 0
```

| h | Xét dấu | Kết quả (a = 0,25) |
|---|---|---|
| 1,57 | dương, giữ nguyên | 1,57 |
| −0,32 | âm, nhân a | −0,08 |
| 1,47 | dương, giữ nguyên | 1,47 |

`a` được mô hình tự học như trọng số; 0,25 là số minh hoạ. ReLU là trường hợp a = 0.

**Khi nào dùng sigmoid, khi nào dùng softmax?** Cả hai chỉ đổi **điểm số** thành **phần trăm**. Chỉ cần đếm số đáp án:

**2 đáp án → sigmoid** (có duyệt vay không?)

```
điểm 2,72  ──sigmoid──►  duyệt 94%   (từ chối tự động là 6%)
```

**Từ 3 đáp án → softmax** (học lực loại nào?)

```
Giỏi        điểm 2  ┐                 ┌  67%
Khá         điểm 1  ├──softmax──►     ├  24%
Trung bình  điểm 0  ┘                 └   9%    (tổng 100%)
```

**Đoán một con số** (hồi quy, ví dụ giá nhà): paper viết dùng sigmoid, còn code công bố lấy luôn điểm số làm kết quả.

### Script thuyết trình (slide 16–17, khoảng 1,5 phút)

**Slide 16: Prediction head**

> Sau các khối SPA và GLU, ta thu được ma trận z kích thước f nhân d, trong đó f là số đặc trưng và d là số chiều của mỗi token. **Prediction head** có nhiệm vụ đưa cả ma trận này về đầu ra dự đoán. Công thức gồm bốn bước, đọc từ trong ra ngoài.
>
> Thứ nhất, **Linear f gom thông tin của các đặc trưng lại**. Mỗi đặc trưng được nhân với một trọng số rồi cộng chung, đặc trưng nào quan trọng thì đóng góp nhiều. Sau bước này, f hàng được thu gọn lại, chỉ còn chiều d.
>
> Thứ hai, **P-ReLU tạo tính phi tuyến**. Số dương được giữ nguyên, số âm được nhân với hệ số a do mô hình tự học, tức là giảm bớt chứ không xóa hẳn. Nếu không có bước này, hai lớp tuyến tính trước và sau chỉ tương đương một lớp.
>
> Thứ ba, **Linear d gom d chiều còn lại thành điểm số**. Bài toán nhị phân và hồi quy ra một điểm, bài toán đa lớp ra mỗi lớp một điểm.
>
> Thứ tư, **hàm phi đổi điểm số thành dự đoán**. Với đa lớp, softmax cho xác suất của từng lớp, tổng bằng một. Các trường hợp còn lại dùng sigmoid, đưa điểm về khoảng từ 0 đến 1.
>
> Code công bố của tác giả có thêm LayerNorm, và trả về logit thô, nên hồi quy không qua sigmoid.
>
> Tóm lại: gom đặc trưng, tạo phi tuyến, chấm điểm rồi đổi ra dự đoán. Em xin sang ví dụ cụ thể ở slide tiếp theo.

**Slide 17: ví dụ khách A**

> Sau ba khối SPA và GLU, mô hình đã xử lý xong thông tin của khách hàng, nhưng kết quả vẫn là một bảng số. Prediction head có nhiệm vụ chuyển bảng số đó thành câu trả lời: duyệt hay không duyệt.
>
> Khách A có bốn thông tin: thu nhập, tuổi, trễ hạn và mã khách hàng. Mỗi thông tin là một token ba chiều, nên ta có mười hai con số.
>
> **Bước một, gộp các thông tin.** Mỗi thông tin có một mức quan trọng: thu nhập 0,9, trễ hạn 0,8, tuổi 0,2, còn mã khách hàng chỉ 0,02. Nhân từng cột với mức quan trọng, cộng lại rồi thêm bias, mười hai số còn ba số: 1,57, âm 0,32 và 1,47. Mã khách hàng gần như không ảnh hưởng, hợp lý vì nó chỉ là số định danh.
>
> **Bước hai, P-ReLU.** Số dương giữ nguyên, số âm được làm nhỏ lại với hệ số 0,25, nên âm 0,32 thành âm 0,08. Bước này giúp mô hình học được quan hệ phức tạp hơn phép cộng dồn.
>
> **Bước ba, chấm điểm.** Ba số tiếp tục được nhân trọng số rồi cộng lại, được điểm 2,72. Điểm dương nghiêng về duyệt, càng lớn càng chắc.
>
> **Bước bốn, đổi ra xác suất.** Sigmoid đưa điểm về khoảng từ 0 đến 1, được 0,94, tức duyệt với xác suất 94 phần trăm, đúng với thực tế của khách A.
>
> Tóm lại, prediction head tổng hợp thông tin, lọc tín hiệu, chấm điểm và đổi thành xác suất. Các số ở đây là ví dụ minh họa, không phải trọng số đã huấn luyện.

**Nếu thầy hỏi**

| Câu hỏi | Trả lời |
|---|---|
| Ba cột này nghĩa là gì? | Ba chiều của token, do mô hình học, không có tên cụ thể. Mô hình thật dùng d = 256. |
| Sao dùng P-ReLU mà không dùng ReLU? | ReLU xoá hết số âm; P-ReLU giữ lại một phần với hệ số học được. Đây là cách giải thích chung, paper không bàn riêng. |
| Code khác công thức ở đâu? | Code gộp f về 1, thêm LayerNorm và P-ReLU, rồi mới ánh xạ d sang C lớp. |

## 3. Hid-Mix

**Việc nó làm:** tạo mẫu huấn luyện mới bằng cách trộn **hai mẫu** sau lớp embedding.

- Hai ma trận 4×4: mẫu 1 (nhãn 1, màu xanh) và mẫu 2 (nhãn 0, màu cam).
- **S_H** là dải 0/1 chọn cột chiều nào lấy từ mẫu 1. Có ⌊λ·4⌋ số 1.
- **Mẫu trộn z_m** gồm vài cột của mẫu 1 và phần còn lại của mẫu 2.
- **Nhãn mới:** y_m = λ·1 + (1−λ)·0. Ví dụ λ = 0.5 cho nhãn 0.5.

**Trong HTML:**

- Kéo λ thì số cột lấy từ mẫu 1 đổi theo.
- Nút "Lấy λ ~ Beta" bốc λ ngẫu nhiên như lúc huấn luyện thật.
- Nút "Chọn lại chiều" đổi cột nào được lấy.

### Hiểu ví dụ trên slide 20–21

**Hid-Mix** trộn hai hồ sơ có thật thành một hồ sơ mới (vấn đề **P2**). Chỉ dùng khi huấn luyện. Xem riêng hàng Thu nhập:

| | GK1 | GK2 | GK3 | GK4 | GK5 | GK6 |
|---|---|---|---|---|---|---|
| A (duyệt) | 0,6 | 0,2 | 0,4 | −0,8 | 0,3 | 1,0 |
| B (từ chối) | −0,5 | −0,1 | 0,5 | 0,2 | −0,1 | −0,6 |
| Lấy của (bốc ngẫu nhiên) | A | A | **B** | **B** | A | A |
| Lai | 0,6 | 0,2 | **0,5** | **0,2** | 0,3 | 1,0 |

Ba hàng còn lại làm y hệt, cũng lấy B ở GK3 và GK4. **0,67 ở đâu ra:** đó là λ_H, bốc ngẫu nhiên trước tiên (giả sử ra 0,67). Từ nó mới tính số cột lấy của A: 0,67 × 6 = 4,02, làm tròn xuống 4. Nhãn lai dùng chính λ_H: 0,67 × 1 + 0,33 × 0 = 0,67.

**Bốc từ đâu?** Không từ bảng nào và không phải mô hình học ra: máy tính tự sinh một số ngẫu nhiên từ 0 đến 1 theo phân phối Beta(0,5 ; 0,5), mỗi lần trộn một số mới (`numpy.random.beta(0.5, 0.5)`). 0,67 là nhóm chọn để minh hoạ.

- Trên slide 21, 0,67 nằm ở **ô viền cam phía dưới**, không nằm trong 4 bảng. Số 0,6 trong bảng hồ sơ A là một giá trị khác, không liên quan.
- Câu nói: "0,67 là tỉ lệ trộn, được bốc ngẫu nhiên chứ không tính từ bảng. Ở đây em giả sử bốc được 0,67, nghĩa là lấy khoảng hai phần ba của hồ sơ A và một phần ba của hồ sơ B."

## 4. Feat-Mix

**Việc nó làm:** trộn hai mẫu **ở đầu vào**, theo cột (thu nhập, tuổi, trễ hạn, nợ), và chia nhãn theo độ quan trọng của cột.

| Cột | Thu nhập | Tuổi | Trễ hạn | Nợ |
|---|---|---|---|---|
| I (độ quan trọng) | 0.60 | 0.05 | 0.20 | 0.15 |

- Lấy 2 cột đầu (thu nhập, tuổi) từ mẫu 1: **Λ = 0.60 + 0.05 = 0.65**.
- CutMix chia theo số cột, cho 2/4 = 0.50.

**Trong HTML:**

- **Bấm tên cột:** đổi cột đó giữa mẫu 1 và mẫu 2. Λ và CutMix cập nhật ngay.
- **Thử bỏ cột "thu nhập":** Λ tụt mạnh dù vẫn lấy 3/4 cột. Nhãn mới phản ánh cột quan trọng nhất còn lại hay mất.
- **Bảng cuối (Table 4):** so Mixup, CutMix, Feat-Mix, Hid-Mix trong thí nghiệm của nhóm. Điểm lệch: Mixup trên FTT tốt hơn không dùng DA (2.91 so với 3.35), paper báo ngược lại (3.80 so với 3.28).

### Hiểu ví dụ trên slide 18–19

**Feat-Mix** tráo cột giữa hai hồ sơ (trước embedding), rồi chia nhãn theo độ quan trọng I của cột (đo bằng mutual information).

| | Thu nhập | Tuổi | Trễ hạn | Mã KH | Nhãn |
|---|---|---|---|---|---|
| I | 0,35 | 0,15 | 0,45 | 0,05 | |
| A | 25 tr | 35 | 0 | 1021 | 1 |
| B | 8 tr | 52 | 4 | 2047 | 0 |
| Lai | 8 tr (B) | 35 (A) | 4 (B) | 1021 (A) | 0,20 |

- **λ_F** (bốc ngẫu nhiên) quyết định lấy mấy cột: 0,5 × 4 = 2 cột.
- **Λ** (tính từ I) quyết định nhãn: (0,15 + 0,05) / 1,00 = 0,20.
- **CutMix** vốn dùng cho ảnh (cắt dán mảnh, nhãn theo diện tích). Với bảng là tráo cột, nhãn theo số cột: 0,50.

## Script Feat-Mix và Hid-Mix (slide 18–21, khoảng 2,5 phút)

**Slide 18: Feat-Mix**

> Tiếp theo là vấn đề P2: mạng học sâu cần nhiều dữ liệu. Tác giả tạo thêm dữ liệu bằng cách trộn hai mẫu có thật, với hai phương pháp là Feat-Mix và Hid-Mix.
>
> **Feat-Mix** tráo cột giữa hai mẫu, ngay trên bảng gốc, trước bước embedding. Mẫu mới lấy một số cột của mẫu thứ nhất, các cột còn lại của mẫu thứ hai.
>
> Nhãn không chia theo số cột, mà theo độ quan trọng của cột. Lambda lớn là phần độ quan trọng mà mẫu thứ nhất đóng góp.

**Slide 19: ví dụ Feat-Mix**

> Hồ sơ A được duyệt, nhãn 1. Hồ sơ B bị từ chối, nhãn 0. Hồ sơ lai lấy tuổi và mã khách hàng từ A, thu nhập và trễ hạn từ B.
>
> Hai cột lấy từ A ít quan trọng: tuổi 0,15 và mã khách hàng 0,05, nên Lambda lớn bằng 0,2. Nhãn của hồ sơ lai là 0,2, gần với từ chối. Điều này hợp lý, vì thu nhập thấp và trễ hạn bốn lần. Nếu chỉ đếm cột như CutMix thì nhãn là 0,5.

**Slide 20: Hid-Mix**

> Phương pháp thứ hai là **Hid-Mix**. Ý tưởng rất đơn giản: **ghép nửa này của hồ sơ A với nửa kia của hồ sơ B** để được một hồ sơ mới.
>
> Khác với Feat-Mix tráo cả cột dữ liệu, Hid-Mix làm sau bước embedding. Lúc này mỗi thông tin đã là một dãy số, và ta tráo **một số vị trí trong dãy** đó.
>
> **Công thức thứ nhất** tạo ra hồ sơ mới. S H là bảng gồm số 0 và 1: ô ghi 1 thì lấy của mẫu thứ nhất, ô ghi 0 thì lấy của mẫu thứ hai.
>
> **Công thức thứ hai** tạo ra nhãn mới. Lambda H là tỉ lệ lấy từ mẫu thứ nhất. Lấy bao nhiêu phần của mẫu nào thì nhãn nghiêng về mẫu đó bấy nhiêu.
>
> Em xin minh họa ở slide tiếp theo.

**Slide 21: ví dụ Hid-Mix**

> Hình này đọc từ trái sang phải: hồ sơ A, hồ sơ B, bảng chọn, và hồ sơ lai.
>
> Đầu tiên, ta bốc ngẫu nhiên tỉ lệ lambda H, giả sử được 0,67. Mỗi thông tin có sáu chiều, 0,67 nhân 6 làm tròn xuống là 4, nên ta lấy bốn chiều của A và hai chiều của B.
>
> Mời thầy và các bạn nhìn hàng đầu tiên, thu nhập. Bảng S H ghi 1, 1, 0, 0, 1, 1. Số 1 nghĩa là lấy của A, số 0 nghĩa là lấy của B. Vì vậy hai ô đầu lấy của A, hai ô giữa lấy của B là 0,5 và 0,2, hai ô cuối lại lấy của A.
>
> Các hàng còn lại làm y hệt, cùng lấy B ở hai cột giữa.
>
> Nhãn cũng dùng chính tỉ lệ đó: 0,67 nhân nhãn của A là 1, cộng 0,33 nhân nhãn của B là 0, được 0,67, nghiêng về được duyệt.
>
> Tóm lại, Feat-Mix tráo cột, Hid-Mix tráo chiều embedding. Cả hai chỉ dùng khi huấn luyện, và mỗi tập dữ liệu chọn một trong hai.

## Slides VitePress (slides/)

Bộ slide trong `slides/` có cùng nội dung theo thứ tự: GLU (4 slide), Head (2), Hid-Mix (1), Feat-Mix (1), bảng kết quả và tóm tắt. Các hình tương tác trên slide giống hệt trong HTML.

---

# Giải thích theo slide của nhóm (`pptx/ExcelFormer_BaoCao.pdf`, slide 14–21)

Đây là phần của Đặng Duy Đức: GLU, Prediction Head, Hid-Mix, Feat-Mix. Các phép tính ở slide 15, 17, 19, 21 đã được tính lại và khớp.

## Slide 14: GLU thay FFN

```
FFN:  z′ = Linear₁( ReLU( Linear₂(z) ) )
GLU:  z′ = tanh( Linear₁(z) ) ⊙ Linear₂(z)
```

- Nhánh tanh là **cổng** trong (−1, 1). Gần 0 thì chặn, gần ±1 thì cho qua.
- ⊙ là nhân từng phần tử. GLU vẫn có 2 lớp tuyến tính nên chi phí gần bằng FFN.
- **Vì sao cần:** FFN cho lời giải quá trơn (P3), khó bám ranh giới bất thường của dữ liệu bảng.
- **Code công bố (khối thay FFN):** dùng một Linear d→2d, tách thành (a, b), tính a ⊙ tanh(b). Đó là cùng một đơn vị, chỉ gộp hai lớp thành một.
- **Bên phải slide:** GLU còn dùng để tạo token từ giá trị cột: z_i = tanh(f_i·W₁+b₁) ⊙ (f_i·W₂+b₂). Mỗi cột có W, b riêng, xếp f token lại thành z⁽⁰⁾ ∈ ℝ^(f×d). Slide ghi "Eq. (5)", nhưng paper không đánh số công thức này.

## Slide 15: ví dụ duyệt vay theo tuổi

Khả năng được duyệt là một **hình bậc thang hai nấc**: dưới 22 thấp, 22–60 cao, trên 60 lại thấp.

```
kết quả = 0,25 + 0,3·tanh(1,3·(tuổi−22)) − 0,25·tanh(1,3·(tuổi−60))
```

| Tuổi | cổng₁ | cổng₂ | Kết quả |
|---|---|---|---|
| 15 | −1 | −1 | 0,25 − 0,3 + 0,25 = **0,20** |
| 40 | +1 | −1 | 0,25 + 0,3 + 0,25 = **0,80** |
| 70 | +1 | +1 | 0,25 + 0,3 − 0,25 = **0,30** |

- Mỗi cổng bật tại một ngưỡng (22 và 60), như một lần chia của cây quyết định.
- FFN chỉ có 2 đơn vị ReLU thì chỉ gấp được 2 chỗ, "đi lên rồi phẳng", nên sai ở tuổi cao.
- Tham số do nhóm chọn tay, không phải mô hình đã huấn luyện.

## Slide 16: Prediction head (công thức)

```
p = φ( Linear_d( P-ReLU( Linear_f( z⁽ᴸ⁾ ) ) ) )
```

Luồng: z⁽ᴸ⁾ (f×d) → gộp f đặc trưng → số âm × a → gộp d chiều → softmax hoặc sigmoid.

- **Linear_f:** trộn các đặc trưng (trục f).
- **P-ReLU:** số âm nhân với a, và a học được.
- **Linear_d:** gộp các chiều embedding (trục d).
- **φ:** softmax cho đa lớp, sigmoid cho còn lại.
- **Code công bố khác thứ tự:** Linear f→1 trước (mỗi đặc trưng một trọng số), rồi LayerNorm, P-ReLU, Linear d→C. Code trả logit thô và hồi quy không qua sigmoid.

## Slide 17: ví dụ khách A

z⁽ᴸ⁾ có 4 thông tin × 3 "góc nhìn" (GK1–GK3), và W_f = (0,9; 0,2; 0,8; 0,02). Mã KH có trọng số 0,02, tức mô hình coi nó gần như vô nghĩa.

| Bước | Phép tính | Kết quả |
|---|---|---|
| ① Linear_f | Σ W_f·z + 0,1, mỗi cột | h = [1,57; −0,32; 1,47] |
| ② P-ReLU (a=0,25) | số âm × 0,25 | [1,57; −0,08; 1,47] |
| ③ Linear_d | 1·1,57 − 0,8·(−0,08) + 0,7·1,47 + 0,05 | logit = 2,72 |
| ④ sigmoid | 1/(1+e^−2,72) | p = 94% (duyệt) |

Khách A thực tế được duyệt, nên dự đoán đúng. Bài toán đa lớp thì bước ④ dùng softmax.

## Slide 20: Hid-Mix (công thức)

```
z_m = S_H ⊙ z₁ + (1_H − S_H) ⊙ z₂      y_m = λ_H·y₁ + (1−λ_H)·y₂
```

1. Rút λ_H ~ Beta(α, α), với α = 0,5 trong paper.
2. Chọn ngẫu nhiên ⌊λ_H·d⌋ chiều lấy từ mẫu 1 (vector s_H), phần còn lại lấy từ mẫu 2.
3. Lặp s_H cho cả f hàng thành S_H, ghép z_m, nhãn trộn cùng tỉ lệ λ_H.

- **Ý nghĩa:** mỗi chiều embedding như một "góc nhìn", nên trộn giống bagging và giảm nhiễu.
- **Code:** chọn từng chiều độc lập (Bernoulli), nên số chiều chỉ xấp xỉ ⌊λ·d⌋.

## Slide 21: Hid-Mix với hai hồ sơ vay

- A: thu nhập 25 triệu, 35 tuổi, trễ hạn 0 lần, nhãn 1 (duyệt).
- B: 8 triệu, 52 tuổi, trễ hạn 4 lần, nhãn 0 (từ chối).
- λ_H = 0,67, d = 6 nên k = ⌊0,67×6⌋ = **4 cột** lấy từ A, còn 2 cột lấy từ B.
- y_m = 0,67·1 + 0,33·0 = **0,67**.
- Cách đọc: mỗi hàng là một thông tin của khách, mỗi cột GK là một góc nhìn.

## Slide 18: Feat-Mix (công thức)

```
x_m = s_F ⊙ x₁ + (1_F − s_F) ⊙ x₂      y_m = Λ·y₁ + (1−Λ)·y₂
Λ = Σ(cột lấy từ x₁) I(f_i) / Σ(mọi cột) I(f_i)
```

- Hoán đổi **cột** trên bảng gốc, trước embedding.
- Nhãn trộn theo **độ quan trọng** I (mutual information), không đếm số cột.
- Bỏ I thì Λ = λ_F, và nó thành kiểu CutMix.
- Ít tương tác đặc trưng hơn nên cùng tinh thần với IAI.
- **Lưu ý ở chân slide:** Hình 4(b) của paper chia cho 3, không khớp Eq. 8. Nhóm dùng Eq. 8.

## Slide 19: Feat-Mix với hai hồ sơ vay

| | Thu nhập | Tuổi | Trễ hạn | Mã KH | Nhãn |
|---|---|---|---|---|---|
| I | 0,35 | 0,15 | 0,45 | 0,05 | |
| A | 25 tr | 35 | 0 | 1021 | 1 |
| B | 8 tr | 52 | 4 | 2047 | 0 |
| Lai | 8 tr (B) | 35 (A) | 4 (B) | 1021 (A) | ? |

| Feat-Mix | Kiểu CutMix |
|---|---|
| Λ = (0,15 + 0,05)/1,00 = **0,20** | λ_F = 2/4 = **0,50** |
| y_m = 0,20 → gần "từ chối" | y_m = 0,50 (vô lý) |

Hồ sơ lai có thu nhập thấp và trễ hạn 4 lần, nên đúng ra nhãn phải nghiêng về "từ chối". Feat-Mix cho 0,20, hợp lý. CutMix cho 0,50, tức nửa duyệt nửa từ chối, không hợp lý.

## Khác biệt giữa deck của nhóm và bản HTML/slide VitePress

| Điểm | Deck nhóm | HTML và slide VitePress |
|---|---|---|
| Số thứ tự công thức | Head là Eq. 9, GLU là Eq. 4–5 | Eq. 10 và 5–6 (theo PDF báo cáo) |
| α của Hid-Mix | 0,5 (như paper) | 1 |
| Độ quan trọng Feat-Mix | 0,35 / 0,15 / 0,45 / 0,05 | 0,60 / 0,05 / 0,20 / 0,15 |
| Ví dụ GLU | 2 bậc thang theo tuổi | Cổng một biến, đường cong chung |
| Ví dụ Head | 3 góc nhìn, W_f ∈ ℝ^(f×C) | Ma trận 4×4, f→1 như code |
