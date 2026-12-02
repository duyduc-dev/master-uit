---
name: related-work-notes
description: Vietnamese notes on the paper's Section 2 (Related Work), with a worked example for each augmentation method
metadata:
  type: project
---

Saved at the user's request on 2026-11-30. Example numbers are made up for illustration.

## 2.1 Dự đoán dữ liệu bảng

| Hướng | Còn thiếu |
|---|---|
| GBDT (XGBoost) | Vẫn được ưa dùng, nhất là bảng nhỏ |
| Khối mạng mới cho tương tác đặc trưng | Chưa vượt GBDT |
| Mô phỏng cây (TabNet, NODE) | Chưa vượt GBDT |
| Phương pháp truyền thống, chính quy hóa (Wide & Deep, DeepFM, TANGOS) | Chưa vượt GBDT |
| Biểu diễn đặc trưng (embedding, rời rạc hóa) | Chưa vượt GBDT |
| Tự giám sát, huấn luyện trước (XTab) | Khó chuyển giữa lĩnh vực; XTab cải thiện ít |
| TabPFN | Tốt khi phân loại bảng nhỏ; kém hiệu quả với bảng lớn và hồi quy |

Kết luận: DNN vẫn kém GBDT, nhất là trên bảng nhỏ.

## 2.2 Tăng cường dữ liệu

Đây không phải độ đo hay tiền xử lý: chúng tạo mẫu mới, chỉ khi huấn luyện, nhằm giải quyết P2.

Ví dụ của bài: trộn người 70 tuổi và 10 tuổi (đều không phù hợp) ra người 40 tuổi, nhãn "không", trong khi người đó có thể phù hợp.

Hai mẫu, trộn 50/50:

| Mẫu | Toán | Văn | SBD | Chỗ ngồi | Đậu |
|---|---|---|---|---|---|
| A | 4 | 8 | 100 | 2 | 0 |
| B | 8 | 6 | 200 | 6 | 1 |

| Phương pháp | Trộn ở đâu | Cách trộn | Mẫu mới | Nhãn |
|---|---|---|---|---|
| Mixup | Đầu vào | Trung bình | (6, 7, 150, 4) | 0,5 |
| ManifoldMix | Tầng ẩn | Trung bình | [0,2; 0,8] và [0,6; 0,4] ra [0,4; 0,6] | 0,5 |
| CutMix (SAINT dùng) | Đầu vào | Tráo cột; lấy Toán, SBD từ A | (4, 6, 100, 6) | 0,5 |
| Feat-Mix (đề xuất) | Đầu vào | Tráo cột; độ quan trọng 0,6; 0,3; 0,05; 0,05 | (4, 6, 100, 6) | 0,35 |
| Hid-Mix (đề xuất) | Embedding | Tráo chiều: [0,2; 0,8; 0,5; 0,1] và [0,9; 0,3; 0,7; 0,6] ra [0,2; 0,3; 0,5; 0,6] | như bên trái | 0,5 |

Biến thể cho ảnh, không áp dụng trực tiếp cho bảng: AttentiveMix, SaliencyMix, ResizeMix, PuzzleMix (bài chỉ nhắc gộp; cách làm cụ thể là kiến thức chung).

Kadra và cộng sự: thử nhiều kỹ thuật tăng cường cho MLP; chỉ hiệu quả trên ít tập, tốn công thử.

## Một câu để nói

> "Đã có nhiều hướng cải tiến DNN cho dữ liệu bảng nhưng vẫn khó vượt mô hình cây, nhất là khi ít dữ liệu; còn các cách trộn dữ liệu từ thị giác máy tính lại không hợp với bảng."

Related: [[introduction-notes]], [[p1-p2-p3-notes]].
