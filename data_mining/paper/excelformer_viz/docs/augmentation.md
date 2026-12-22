# Data Augmentation – tạo thêm mẫu (giải quyết P2)

::: tip Ví dụ xuyên suốt: ngân hàng duyệt vay
- **Vấn đề (P2):** ngân hàng chỉ có vài trăm hồ sơ, mô hình thiếu dữ liệu.
- **Cách giải:** **ghép hai hồ sơ thành một hồ sơ mới** kèm nhãn mới, rồi huấn luyện thêm.
- Hai hồ sơ dùng bên dưới: **A** (thu nhập 25 triệu, 35 tuổi, trễ hạn 0 lần, được duyệt) và **B** (8 triệu, 52 tuổi, trễ hạn 4 lần, bị từ chối).
:::

## Vì sao không dùng Mixup thường?

Mixup lấy **trung bình** hai hồ sơ. Quan hệ tuổi → duyệt vay không đều (xem trang GLU), nên trung bình hai khách ở hai đầu có thể ra một người **thuộc nhóm khác hẳn**, và nhãn trung bình bị sai (Fig. 3 của paper). Kéo thanh λ để thấy.

<MixupConflict />

## Hid-Mix: ghép các chiều embedding (Eq. 6)

Bấm **Tiếp →**. Trộn xảy ra **sau lớp embedding**, trên ma trận 4 hàng (thông tin) × 6 cột ("giám khảo"). Hình dung "giám khảo" chỉ là phép so sánh cho dễ hiểu.

<HidMixSteps />

$$
z^{(0)}_m = S_H\odot z^{(0)}_1 + (\mathbb{1}_H - S_H)\odot z^{(0)}_2,\qquad
y_m = \lambda_H\,y_1 + (1-\lambda_H)\,y_2
$$

| Ký hiệu | Trong ví dụ |
|---|---|
| $S_H$ | bước 3: ma trận 0/1, cùng một vector $s_h$ lặp cho mọi hàng |
| $\lambda_H\sim\mathrm{Beta}(0.5,0.5)$ | bước 1: hệ số giữ từ A |
| $\lfloor\lambda_H d\rfloor$ | bước 2: số chiều lấy từ A |

## Feat-Mix: ghép các cột đầu vào, nhãn theo độ quan trọng (Eq. 7–8)

Trộn xảy ra **ngay trên bảng gốc** (thu nhập, tuổi, …), trước embedding. Điểm khác chính: nhãn trộn bằng **Λ** (theo độ quan trọng), không đếm số cột.

<FeatMixSteps />

$$
x_m = s_F\odot x_1 + (\mathbb{1}_F - s_F)\odot x_2,\qquad y_m = \Lambda\,y_1 + (1-\Lambda)\,y_2
$$

$$
\Lambda=\frac{\sum_{i:\,s_F^{(i)}=1} I(\mathbf{f}_i)}{\sum_{i=1}^{f} I(\mathbf{f}_i)}
$$

$I(\mathbf f_i)$ là độ quan trọng của cột $i$ (mutual information với nhãn). Nếu bỏ $I$ thì $\Lambda=\lambda_F$ và Feat-Mix thành kiểu CutMix.

## Dùng khi huấn luyện

- Có thể nối tiếp Feat-Mix rồi Hid-Mix, nhưng paper khuyên **chọn một trong hai cho mỗi tập dữ liệu**.
- Loss: cross-entropy (phân loại) hoặc MSE (hồi quy), tính theo nhãn đã trộn.

::: warning Khác biệt giữa paper và code
1. Code không chọn đúng $\lfloor\lambda d\rfloor$ chiều: nó lấy một tỉ lệ từ Beta rồi chọn từng chiều/cột độc lập.
2. Mutual information tính **một lần** trên tập huấn luyện, chuẩn hoá để tổng bằng 1.
3. Mẫu thứ hai là hoán vị ngẫu nhiên trong mini-batch.
4. Fig. 4(b) của paper chia cho 3, Eq. (8) chia cho tổng độ quan trọng — hai cách không khớp; ta dùng Eq. (8).
:::

::: info Kết quả
Hạng trung bình (paper, backbone ExcelFormer): Không DA 3,68 · Mixup 3,46 · CutMix 2,88 · **Feat-Mix 2,38 · Hid-Mix 2,36**. Nhóm chạy lại: Feat-Mix và Hid-Mix tốt nhất trên tập nhỏ; Hid-Mix tốt nhất trên tập lớn.
:::
