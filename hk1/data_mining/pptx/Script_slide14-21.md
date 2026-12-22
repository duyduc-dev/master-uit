# Script thuyết trình, slide 14–21

## GLU (slide 14–15)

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

## Prediction head (slide 16–17)

**Slide 16: Prediction head**

> Sau các khối SPA và GLU, ta thu được ma trận z kích thước f nhân d, trong đó f là số đặc trưng và d là số chiều của mỗi token. **Prediction head** có nhiệm vụ đưa cả ma trận này về đầu ra dự đoán. Công thức gồm bốn bước, đọc từ trong ra ngoài.
>
> Thứ nhất, **Linear f gom thông tin của các đặc trưng lại**. Mỗi đặc trưng được nhân với một trọng số rồi cộng chung, đặc trưng nào quan trọng thì đóng góp nhiều. Sau bước này, f hàng được thu gọn còn C hàng, với C là số đầu ra cần dự đoán.
>
> Thứ hai, **P-ReLU tạo tính phi tuyến**. Số dương được giữ nguyên, số âm được nhân với hệ số a do mô hình tự học, tức là giảm bớt chứ không xóa hẳn. Nếu không có bước này, hai lớp tuyến tính trước và sau chỉ tương đương một lớp.
>
> Thứ ba, **Linear d gom d chiều còn lại thành điểm số**. Bài toán nhị phân và hồi quy ra một điểm, bài toán đa lớp ra mỗi lớp một điểm.
>
> Thứ tư, **hàm phi đổi điểm số thành dự đoán**. Với đa lớp, softmax cho xác suất của từng lớp, tổng bằng một. Các trường hợp còn lại dùng sigmoid, đưa điểm về khoảng từ 0 đến 1.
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

## Feat-Mix và Hid-Mix (slide 18–21)

**Slide 18: Feat-Mix**

> Tiếp theo là vấn đề P2: mạng học sâu cần nhiều dữ liệu. Tác giả tạo thêm dữ liệu bằng cách trộn hai mẫu có thật, với hai phương pháp là Feat-Mix và Hid-Mix.
>
> Cách trộn phổ biến là Mixup, tức lấy trung bình hai mẫu. Nhưng dữ liệu bảng có quy luật không đều: người 70 tuổi và trẻ 10 tuổi đều không phù hợp điều trị, còn người 40 tuổi ở giữa lại phù hợp. Vì vậy tác giả đề xuất cách trộn khác.
>
> **Feat-Mix** tráo cột giữa hai mẫu, ngay trên bảng gốc, trước bước embedding. Mẫu mới lấy một số cột của mẫu thứ nhất, các cột còn lại của mẫu thứ hai.
>
> Nhãn không chia theo số cột, mà theo độ quan trọng của cột. Lambda lớn là phần độ quan trọng mà mẫu thứ nhất đóng góp.
>
> Nếu bỏ độ quan trọng thì nó trở thành kiểu CutMix. Ngoài ra, do các cột đến từ hai mẫu khác nhau, Feat-Mix khuyến khích mô hình ít dựa vào tương tác giữa các cột, cùng tinh thần với IAI.

**Slide 19: ví dụ Feat-Mix**

> Hồ sơ A được duyệt, nhãn 1. Hồ sơ B bị từ chối, nhãn 0. Hồ sơ lai lấy tuổi và mã khách hàng từ A, thu nhập và trễ hạn từ B.
>
> Hai cột lấy từ A ít quan trọng: tuổi 0,15 và mã khách hàng 0,05, nên Lambda lớn bằng 0,2. Nhãn của hồ sơ lai là 0,2, gần với từ chối. Điều này hợp lý, vì thu nhập thấp và trễ hạn bốn lần. Nếu chỉ đếm cột như CutMix thì nhãn là 0,5.

**Slide 20: Hid-Mix**

> Phương pháp thứ hai là **Hid-Mix**. Ý tưởng là **ghép một phần của hồ sơ A với phần còn lại của hồ sơ B** để được một hồ sơ mới.
>
> Khác với Feat-Mix tráo cả cột dữ liệu, Hid-Mix làm sau bước embedding. Lúc này mỗi thông tin đã là một dãy số, và ta tráo **một số vị trí trong dãy** đó.
>
> **Công thức thứ nhất** tạo ra hồ sơ mới. S H là bảng gồm số 0 và 1: ô ghi 1 thì lấy của mẫu thứ nhất, ô ghi 0 thì lấy của mẫu thứ hai.
>
> **Công thức thứ hai** tạo ra nhãn mới. Lambda H là tỉ lệ lấy từ mẫu thứ nhất. Lấy bao nhiêu phần của mẫu nào thì nhãn nghiêng về mẫu đó bấy nhiêu.
>
> Paper xem mỗi chiều embedding như một góc nhìn về dữ liệu, nên cách trộn này giúp mô hình hoạt động giống bagging và giảm nhiễu.
>
> Em xin minh họa ở slide tiếp theo.

**Slide 21: ví dụ Hid-Mix**

> Hình này đọc từ trái sang phải: hồ sơ A, hồ sơ B, bảng S H, và hồ sơ lai.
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

---

# Câu hỏi thầy có thể hỏi

Mỗi câu có phần **trả lời** (nói với thầy) và phần **để hiểu** (không cần đọc). Số trong ví dụ là số minh hoạ.

## GLU (slide 14–15)

### 1. FFN không làm được bậc thang sao?

**Trả lời:** Làm được nếu đủ đơn vị và trọng số lớn. GLU chỉ làm việc đó dễ hơn.

**Để hiểu:** một bậc cần 2 đơn vị ReLU, một cái bắt đầu đi lên, một cái chặn lại.

`y = ReLU(10·(tuổi−22)) − ReLU(10·(tuổi−22) − 1)`

| Tuổi | 21 | 22 | 22,1 | 30 |
|---|---|---|---|---|
| ReLU thứ nhất | 0 | 0 | 1 | 80 |
| ReLU thứ hai | 0 | 0 | 0 | 79 |
| Hiệu | 0 | 0 | 1 | 1 |

Hai đơn vị phải khớp nhau chính xác, còn cổng tanh tự phẳng sẵn.

### 2. Linear, ReLU, tanh là gì?

**Trả lời:** Linear là cộng có trọng số rồi thêm bias. ReLU đổi số âm thành 0. tanh ép mọi số về khoảng −1 đến 1.

**Để hiểu:** tuổi 30, thu nhập 10 triệu: điểm = 0,1×30 + 0,5×10 − 6 = 2.

| x | −3 | −1 | 0 | 1 | 3 |
|---|---|---|---|---|---|
| ReLU(x) | 0 | 0 | 0 | 1 | 3 |
| tanh(x) | −0,995 | −0,76 | 0 | 0,76 | 0,995 |

### 3. Sao dùng tanh mà không dùng sigmoid?

**Trả lời:** Paper nói tanh có tính chất tối ưu tốt hơn, dẫn LeCun et al.

**Để hiểu:** GLU gốc dùng sigmoid, tác giả đổi sang tanh. Paper không có thí nghiệm so hai hàm.

| | sigmoid | tanh |
|---|---|---|
| Khoảng giá trị | 0 đến 1 | −1 đến 1 |
| Đầu vào bằng 0 | cho qua 0,5 | cho qua 0 |
| Đảo dấu giá trị được không | không | được |
| Độ dốc lớn nhất | 0,25 | 1 |

### 4. Sao nhóm không thấy GLU có lợi?

**Trả lời:** Nhóm chưa xác định được nguyên nhân. Quy mô nhỏ hơn paper nên chỉ xem là xu hướng, chưa đủ để kết luận GLU không có tác dụng.

**Để hiểu:** hạng trung bình, thấp hơn là tốt hơn.

| | Không GLU | Có GLU |
|---|---|---|
| Paper | 4,31 | 3,71 |
| Nhóm, 48 bộ nhỏ | 3,55 | 4,06 |
| Nhóm, 5 bộ lớn | 4,20 | 5,80 |

Giả thuyết chưa kiểm: ít bộ dữ liệu và ít lần chạy hơn; dao động lớn trên bộ nhỏ (3,55 ± 1,76 so với 4,06 ± 1,93); cách khởi tạo trọng số GLU có thể khác code tác giả (hỏi Hồ Sĩ Đức). Đừng chỉ nói "do ít dữ liệu", vì trên bộ lớn +GLU đứng cuối khá ổn định (5,80 ± 0,45).

## Prediction head (slide 16–17)

### 5. Ba cột GK1–GK3 nghĩa là gì?

**Trả lời:** Ba chiều của token, do mô hình học, không có tên cụ thể. Mô hình thật dùng d = 256.

### 6. W_f là gì, làm sao ra 1,57 ; −0,32 ; 1,47?

**Trả lời:** W_f là trọng số của từng đặc trưng, mô hình tự học. Nhân mỗi cột với W_f, cộng lại rồi thêm bias.

**Để hiểu:** cộng dọc cả 4 hàng, bias 0,1 chỉ cộng một lần.

| | GK1 | GK2 | GK3 |
|---|---|---|---|
| Thu nhập (× 0,9) | 0,720 | −0,450 | 0,810 |
| Tuổi (× 0,2) | 0,040 | −0,060 | 0,080 |
| Trễ hạn (× 0,8) | 0,720 | 0,080 | 0,480 |
| Mã KH (× 0,02) | −0,006 | 0,014 | 0,002 |
| Bias | 0,100 | 0,100 | 0,100 |
| **Tổng** | **1,574** | **−0,316** | **1,472** |

### 7. P-ReLU là gì, a ở đâu, sao không dùng ReLU?

**Trả lời:** ReLU xoá hết số âm; P-ReLU giữ lại một phần với hệ số a học được. Đây là cách giải thích chung, paper không bàn riêng.

**Để hiểu:** a nằm bên trong hàm, nên công thức chỉ ghi tên hàm. P-ReLU(x) = x nếu x ≥ 0, bằng a·x nếu x < 0. Với a = 0,25 thì −0,32 thành −0,08.

### 8. Khi nào dùng sigmoid, khi nào dùng softmax?

**Trả lời:** Hai đáp án dùng sigmoid, từ ba đáp án dùng softmax. Theo paper, hồi quy cũng dùng sigmoid.

**Để hiểu:**

- Duyệt hay không: điểm 2,72 qua sigmoid thành 94%.
- Giỏi, khá, trung bình: điểm [2 ; 1 ; 0] qua softmax thành [67% ; 24% ; 9%], tổng 100%.

### 9. Code khác công thức ở đâu?

**Trả lời:** Code gộp f về 1, thêm LayerNorm và P-ReLU, rồi mới ánh xạ d sang C lớp. Với hồi quy, code không dùng sigmoid.

## Feat-Mix và Hid-Mix (slide 18–21)

### 10. λ_F và Λ khác nhau thế nào?

**Trả lời:** λ_F được bốc ngẫu nhiên, quyết định lấy mấy cột. Λ tính từ độ quan trọng, quyết định nhãn.

**Để hiểu:** λ_F = 0,5 thì lấy 0,5 × 4 = 2 cột. Hai cột đó là Tuổi và Mã KH nên Λ = (0,15 + 0,05) / 1,00 = 0,20.

### 11. CutMix là gì, khác Feat-Mix chỗ nào?

**Trả lời:** CutMix chia nhãn theo số cột, Feat-Mix chia theo độ quan trọng của cột.

**Để hiểu:** CutMix vốn dùng cho ảnh (cắt dán một mảnh, nhãn theo diện tích). Ở ví dụ vay vốn, CutMix cho 2/4 = 0,50, Feat-Mix cho 0,20.

### 12. 0,67 ở đâu ra?

**Trả lời:** Đó là tỉ lệ trộn, được bốc ngẫu nhiên chứ không tính từ bảng. Ở đây em giả sử bốc được 0,67.

**Để hiểu:** trên slide 21, số này nằm ở ô viền cam phía dưới. Máy tính sinh một số từ 0 đến 1 theo phân phối Beta(0,5 ; 0,5), mỗi lần trộn một số mới. Từ đó mới tính số chiều lấy của A: 0,67 × 6 = 4,02, làm tròn xuống 4. Nhãn lai: 0,67 × 1 + 0,33 × 0 = 0,67.
