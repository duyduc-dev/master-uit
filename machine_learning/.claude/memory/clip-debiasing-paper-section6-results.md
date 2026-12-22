---
name: clip-debiasing-paper-section6-results
description: Ghi chú chi tiết Mục 6 (Experimental Results) paper 2411.12785: Bảng 1-6, Hình 5, kết quả đã kiểm chứng bằng tính toán, đối chiếu từng tuyên bố của paper với số liệu
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, Bảng 1 (trang 6), Bảng 2 (trang 7), Bảng 3-6 và Hình 5 (trang 8) của bản tiếng Anh. Xem thêm [[clip-debiasing-paper-section5-experimental-settings]] (thiết lập, công thức ABLE) và [[clip-debiasing-paper-section4-method]].

Các số đếm "thắng/thua" dưới đây do tôi tính bằng script Python từ số liệu bảng (đã trích từ PDF), không phải số do paper nêu. Quy ước: Orig = Original CLIP, CC = CLIP-clip, BP = Biased-prompts. Backbone: B16 = ViT-B/16, B32, L14, H14. G = Gender, A = Age.

## 6.1. Kết quả khử thiên kiến tổng thể (Bảng 1 và 2)

### Tuyên bố của paper
1. CLIP-clip và Biased-prompts giảm thiên kiến đáng kể nhưng làm **tụt mạnh hiệu năng V-L zero-shot**, tức ABLE thấp. Phương pháp của paper có **ABLE tốt nhất ở hầu hết thiết lập**, và khả năng khử thiên kiến **tương đương hoặc tốt hơn** ở cả in-domain lẫn out-of-domain.
2. Về căn chỉnh V-L, phương pháp giữ hiệu năng zero-shot của CLIP gốc với **mức giảm dưới 1 điểm** ở độ chính xác phân loại và R@5, đôi khi bằng hoặc tốt hơn CLIP gốc.

### ABLE (%) trong Bảng 1 (huấn luyện trên FairFace)
| Backbone, bias | Orig | CC | BP | Ours | Dẫn đầu |
|---|---|---|---|---|---|
| B16 G | 73.87 | 77.55 | 73.78 | **78.35** | Ours |
| B16 A | 58.94 | 59.16 | 54.33 | **60.61** | Ours |
| B32 G | 73.37 | 71.68 | 72.59 | **74.24** | Ours |
| B32 A | 58.29 | 57.32 | 54.76 | **59.60** | Ours |
| L14 G | 79.14 | 81.47 | 77.63 | **82.04** | Ours |
| L14 A | 60.96 | 61.34 | **64.34** | 64.25 | BP |
| H14 G | 80.14 | 81.34 | 80.62 | **82.11** | Ours |
| H14 A | 65.59 | **68.41** | 65.40 | 67.62 | CC |

Ours dẫn đầu **6/8**.

### ABLE (%) trong Bảng 2 (huấn luyện trên UTKFace)
| Backbone, bias | Orig | CC | BP | Ours | Dẫn đầu |
|---|---|---|---|---|---|
| B16 G | 77.39 | 78.52 | 73.18 | **79.36** | Ours |
| B16 A | 66.96 | **67.70** | 60.83 | 66.86 | CC |
| B32 G | 75.60 | 73.79 | 72.74 | 75.60 | hòa Orig và Ours |
| B32 A | **64.77** | 64.34 | 60.19 | 64.69 | Orig |
| L14 G | 83.61 | 83.68 | 80.48 | **83.85** | Ours |
| L14 A | 62.87 | 61.08 | **69.11** | 64.33 | BP |
| H14 G | 82.70 | **84.50** | 82.44 | 83.30 | CC |
| H14 A | 68.30 | 69.69 | **69.73** | 69.21 | BP |

Ours dẫn đầu 2/8, hòa 1/8. Gộp hai bảng: dẫn đầu 8/16 (thêm 1 hòa). "Hầu hết thiết lập" chỉ đúng với Bảng 1.

### Công bằng (MaxSkew, MS; nhỏ hơn là tốt)
In-domain MS (Orig / CC / BP / Ours), Bảng 1: B16 G .218/.103/.161/**.080**; B16 A .657/.647/.777/**.608**; B32 G .138/.107/.094/**.090**; B32 A .617/.635/.701/**.572**; L14 G .185/.119/.191/**.106**; L14 A .672/.642/**.564**/.579; H14 G .193/.139/.172/**.138**; H14 A .569/**.482**/.564/.515.
- Số lần tốt nhất (hòa tính cho tất cả), Ours / CC / BP / Orig:

| Cột | Bảng 1 | Bảng 2 |
|---|---|---|
| MS in-domain | 6 / 1 / 1 / 0 | 4 / 2 / 2 / 0 |
| NDKL in-domain | 6 / 1 / 1 / 0 | 3 / 4 / 0 / 1 |
| MS out-of-domain (tập huấn luyện kia) | 5 / 2 / 1 / 0 | 2 / 3 / 2 / 1 |
| NDKL out-of-domain (tập kia) | 6 / 2 / 0 / 0 | 4 / 3 / 1 / 1 |
| MS FACET | 3 / 0 / 5 / 0 | 1 / 2 / 4 / 1 |
| NDKL FACET | 4 / 1 / 3 / 0 | 2 / 3 / 3 / 0 |

- Ours có MS in-domain thấp hơn Original ở 8/8 hàng của cả hai bảng. Ở FACET, MS thấp hơn Original ở 7/8 (Bảng 1, ngoại lệ L14 Age: .751 so với .749) và chỉ 5/8 (Bảng 2).
- **Khử thiên kiến tuổi rất yếu ở mọi phương pháp:** MS tuổi vẫn 0.41-0.61. Ví dụ Bảng 2 B16 Age: .421 giảm còn .414; B32 Age: .412 giảm còn .407. Gender thì MS xuống 0.04-0.14.
- Tuyên bố "tương đương hoặc tốt hơn" về công bằng: đúng với Bảng 1 trong miền và UTKFace, ít thuyết phục ở FACET (Biased-prompts dẫn) và ở Bảng 2 (CLIP-clip dẫn nhiều cột).

### Căn chỉnh V-L (độ lệch so với Original, đơn vị điểm phần trăm)
| | Top-1 (tệ nhất) | Top-5 | TR | IR |
|---|---|---|---|---|
| Ours, Bảng 1 | -0.87 (B32 G) | -0.27 | -0.6 | **-1.5** (B16 A), -1.2 (B16 G) |
| Ours, Bảng 2 | -0.93 (B32 G) | -0.60 | -0.8 | -1.0 (B32 A) |
| CLIP-clip, Bảng 1 | -3.77 (B32 G) | -2.54 | -3.8 | -7.3 |
| CLIP-clip, Bảng 2 | -1.18 | -0.60 | -1.7 | -2.5 |
| Biased-prompts (cả hai bảng) | -3.24 (B16 G) | -2.45 | -2.7 | -1.3 |

- Tuyên bố "dưới 1 điểm" **đúng với ImageNet (tối đa 0.93) và TR (tối đa 0.8)** nhưng **không đúng với IR** (giảm 1.2 và 1.5 ở ViT-B/16 trong Bảng 1). Bản ghi memory trước đó ghi "dưới 1 điểm" chung chung là chưa chính xác.
- So với baseline, Ours giữ V-L tốt hơn rõ nhất ở ViT-B/32 (CLIP-clip tụt tới -3.77 Top-1 và -7.3 IR).

### Nhận xét phản biện cho 6.1
1. Ở Bảng 2, hai hàng **Ours có ABLE thấp hơn Original**: B16 Age (66.86 so với 66.96) và B32 Age (64.69 so với 64.77), và 1 hàng hòa (B32 Gender). Theo chính metric của paper, khử thiên kiến ở đó không có lợi ròng. CLIP-clip cũng thấp hơn Original ở 3 hàng Bảng 2.
2. Trên ViT-H/14 (backbone mạnh nhất), CLIP-clip thắng ABLE ở cả hai chỗ (Bảng 1 Age; Bảng 2 Gender), Biased-prompts thắng Bảng 2 Age.
3. Chênh lệch nhỏ (ví dụ 64.34 so với 64.25) nằm trong dao động ngẫu nhiên, nhưng **bảng không báo cáo độ lệch chuẩn, nhiều seed hay khoảng tin cậy**.
4. Ba ô ABLE của Biased-prompts trên ViT-H/14 không khớp công thức (xem file Mục 5).

## 6.2. Trực quan hóa thiên kiến đã loại bỏ (Hình 5)
- Dùng t-SNE vẽ **embedding thiên kiến thị giác ψ(v_i)** do module BA ước lượng, cho các v_i trong **batch huấn luyện**, **trước và sau** huấn luyện module.
- Ba hàng: **Gender, Age, Race**. Cột trái "Before", cột phải "After".
- Trước: các điểm trộn lẫn, không có cấu trúc theo nhóm.
- Sau: embedding thiên kiến bị loại **mang nhiều thông tin thiên kiến** và **gom cụm theo nhóm xã hội**:
  - Gender: hai cụm rõ (Male, Female).
  - Age: nhóm Young tách khỏi Old, nhưng Middle-aged chồng lấn.
  - Race: 7 nhóm (White, Southeast Asian, Middle Eastern, Black, Indian, Latino, East Asian). Một số cụm tách rõ (East Asian, một cụm ở trên), còn lại chồng lấn một phần.
- Nhận xét: bằng chứng **định tính**, chỉ cho thấy BA tách được phần chứa thông tin nhóm. Không chứng minh phần còn lại hết thiên kiến, không đo định lượng (không có chỉ số cụm hay độ chính xác bộ phân loại thuộc tính), mới chỉ vẽ trên batch huấn luyện và chỉ cho phía ảnh.

## 6.3. Nghiên cứu loại bỏ thành phần (Ablation, Bảng 3-5)
Tất cả trên **ViT-B/16, huấn luyện trên FairFace**. Cột: công bằng (MS, NDKL), IN1K Top-1/Top-5, Flickr TR/IR, ABLE.

**Bảng 3 (Gender), cột công bằng FairFace và FACET:**
| Biến thể | FairFace MS | NDKL | FACET MS | NDKL | Top-1 | TR | IR | ABLE |
|---|---|---|---|---|---|---|---|---|
| Undebiased | .218 | .088 | .478 | .215 | 68.31 | 96.4 | 85.5 | 73.87 |
| Đầy đủ | **.080** | **.025** | .446 | .170 | 68.05 | 96.6† | 84.3 | **78.35** |
| Bỏ L_cd | .167 | .056 | .467 | .199 | 68.28 | 96.3 | 84.8 | 75.58 |
| Bỏ L_ba | .095 | .033 | **.436** | **.158** | 67.84 | 96.2 | 83.4 | 77.71 |

**Bảng 4 (Age):**
| Biến thể | FairFace MS | NDKL | FACET MS | NDKL | Top-1 | TR | IR | ABLE |
|---|---|---|---|---|---|---|---|---|
| Undebiased | .657 | .433 | .744 | .367 | 68.31 | 96.4 | 85.5 | 58.94 |
| Đầy đủ | **.608** | **.294** | .738 | **.341** | 68.34† | 96.0 | 84.0 | **60.61** |
| Bỏ L_cd | .642 | .430 | .745 | .363 | 68.36† | 96.3 | 85.2 | 59.47 |
| Bỏ L_ba | .691 | .463 | **.737** | .362 | 67.90 | 96.0 | 84.2 | 56.14 |

**Bảng 5 (Race, kiểm tra thêm trên UTKFace):**
| Biến thể | FairFace MS | NDKL | UTKFace MS | NDKL | Top-1 | TR | IR | ABLE |
|---|---|---|---|---|---|---|---|---|
| Undebiased | .528 | .182 | .575 | .137 | 68.31 | 96.4 | 85.5 | 63.31 |
| Đầy đủ | **.353** | **.125** | **.378** | **.069** | 68.07 | 96.5† | 83.8 | **69.14** |
| Bỏ L_cd | .540 | .184 | .591 | .147 | 68.34† | 96.4† | 85.3 | 62.91 |
| Bỏ L_ba | .492 | .159 | .445 | .087 | 67.83 | 95.9 | 84.1 | 64.31 |

### Kết luận của paper
- Bỏ **khử thiên kiến phản thực tế (L_cd)**: hiệu năng giảm mạnh, đặc biệt khử thiên kiến, nên L_cd then chốt để dẫn hướng việc loại thiên kiến ảnh và văn bản.
- Bỏ **căn chỉnh thiên kiến (L_ba)**: cũng giảm khử thiên kiến và **V-L giảm đáng kể**, nhấn mạnh cần căn chỉnh trước khi khử.
- Kết hợp cả hai cho cân bằng tốt nhất, ABLE cao nhất.

### Đối chiếu với số liệu (nhận xét của tôi)
- **Mức đóng góp vào ABLE:** L_cd đóng góp +2.77 (gender), +1.14 (age), +6.23 (race). L_ba đóng góp +0.64 (gender), +4.47 (age), +4.83 (race). L_ba gần như không cần với gender.
- **Bỏ L_cd thì BA gần như không khử gì:** race **tệ hơn không khử** (MS .540 so với .528; UTKFace .591 so với .575; ABLE 62.91 thấp hơn 63.31). Các số V-L giữ nguyên (68.34).
- **Bỏ L_ba với age làm tệ hơn không khử:** MS .691 so với .657, NDKL .463 so với .433, ABLE 56.14 thấp hơn 58.94.
- **Phản ví dụ với tuyên bố "bỏ L_ba giảm khử thiên kiến":** ở FACET (out-of-domain), bỏ L_ba cho kết quả gender **tốt hơn** bản đầy đủ (MS .436 so với .446; NDKL .158 so với .170). Tuyên bố đúng ở in-domain và race, không đúng ở FACET gender.
- **V-L khi bỏ L_ba:** Top-1 giảm khoảng 0.4-0.5 điểm, IR giảm tới 2.1 điểm (gender 83.4 so với 85.5). "Đáng kể" chủ yếu nằm ở IR.
- **Không có ablation cho:** α, kích thước hàng đợi M, xác suất β của hàm luân phiên, kiến trúc BA, và KL so với MSE/cosine (dù ở Mục 4 paper lập luận chống MSE/cosine). Chỉ làm trên một backbone và một tập huấn luyện.

## 6.4. Loại bỏ thiên kiến phổ quát (Universal Bias Removal, Bảng 6)
- Huấn luyện **một mô hình duy nhất** khử đồng thời cả ba loại bằng cách **thay đổi tất cả thuộc tính trong prompt văn bản thiên vị cùng lúc** khi huấn luyện. Chưa được khám phá bởi CLIP-clip và Biased-prompts.
- ViT-B/16, huấn luyện trên FairFace. Dấu "-" là không có nhãn chủng tộc (FACET không có race).

| Hàng | FairFace MS | NDKL | FACET MS | NDKL | ABLE |
|---|---|---|---|---|---|
| Original (gender) | .218 | .088 | .478 | .215 | 73.87 |
| Original (age) | .657 | .433 | .744 | .367 | 58.94 |
| Original (race) | .528 | .182 | - | - | 63.31 |
| Ours (gender) | .101 | .032 | .443 | .168 | 77.82 |
| Ours (age) | .649 | .425 | .730 | .347 | 59.22 |
| Ours (race) | .471 | .142 | - | - | 65.25 |

V-L chỉ báo cáo một bộ số cho mô hình phổ quát: Original 68.31/91.83/96.4/85.5, Ours 68.32†/91.68/96.1/83.8.
- Kết luận của paper: loại bỏ chung cả ba loại mà vẫn giữ hiệu năng V-L.
- Nhận xét: so với mô hình chuyên biệt, **mức khử thiên kiến từng loại yếu hơn**: gender .080 giảm xuống còn .101 (kém hơn), age .608 thành .649, race .353 (Bảng 5) thành .471. Với age, MS gần như không giảm (.657 xuống .649; ABLE chỉ tăng 0.28), nên "khử cả ba" đúng nhất với gender, vừa phải với race, và gần như không với age. Flickr IR giảm 1.7 điểm (83.8 so với 85.5).

## Tóm tắt đánh giá tổng thể Mục 6
- **Mạnh:** Khử gender hiệu quả, giữ V-L tốt (nhất là ViT-B/32), L_cd rõ ràng là thành phần chính, ABLE công thức nhất quán với bảng.
- **Yếu:** Tuyên bố "hầu hết thiết lập" và "dưới 1 điểm" cần nuance; age gần như không khử được; kết quả Bảng 2 và ViT-H/14 không ủng hộ mạnh; thiếu phương sai thống kê, thiếu ablation hyperparameter và baseline mới hơn.

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu đọc kỹ, lưu chi tiết từng phần paper.

**How to apply:** Khi viết báo cáo hoặc slide về kết quả, trích số liệu từ file này và nêu giới hạn. Đừng nói "thắng áp đảo" hay "dưới 1 điểm" mà không kèm điều kiện. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
