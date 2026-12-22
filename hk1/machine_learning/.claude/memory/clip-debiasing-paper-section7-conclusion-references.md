---
name: clip-debiasing-paper-section7-conclusion-references
description: Ghi chú chi tiết Mục 7 (Conclusion) và danh mục tài liệu tham khảo paper 2411.12785, kèm bản đồ tài liệu chính và những gì không có trong 10 trang
metadata:
  type: project
---

Nguồn: `final_project/2411.12785v1.pdf`, Mục 7 ở cuối trang 8, tài liệu tham khảo ở trang 9-10 (bản tiếng Anh). Xem thêm [[clip-debiasing-paper-section6-results]] và [[clip-debiasing-paper-abstract]].

## Mục 7. Kết luận (Conclusion)
Paper trình bày một nghiên cứu toàn diện về loại bỏ thiên kiến xã hội trong CLIP, tóm tắt theo thứ tự:
1. Xem xét lại các phương pháp hiện có và chỉ ra vấn đề **over-debiasing** của chúng.
2. Dùng **các bài kiểm tra thăm dò (probing)** để làm sáng tỏ nguyên nhân gốc (Mục 3).
3. Đề xuất phương pháp **căn chỉnh thiên kiến trong embedding**, kèm **khử thiên kiến phản thực tế** được thiết kế cẩn thận (Mục 4).
4. Đề xuất **hai giao thức đánh giá**: một metric toàn diện mới (ABLE) và một phép kiểm tra tổng quát hóa (out-of-domain).
5. Thực nghiệm cho thấy phương pháp đạt **sự cân bằng tốt hơn** giữa khử thiên kiến CLIP và căn chỉnh V-L.

### Nhận xét
- Kết luận **không có** đoạn về hạn chế (limitations), công việc tương lai hay tác động xã hội. Trong 10 trang chính, các giới hạn chỉ xuất hiện rải rác: ảnh phản thực tế bị bỏ vì chi phí tính toán và độ không trung thực (chú thích 3 ở Mục 4.2).
- Những giới hạn có thể nêu thêm khi viết báo cáo (suy ra từ nội dung, paper không tự nêu): cần ảnh có nhãn thuộc tính (FairFace, UTKFace); chỉ ba loại thiên kiến (giới tính, tuổi, chủng tộc); khử thiên kiến tuổi yếu; phương pháp phổ quát yếu hơn mô hình chuyên biệt; thiếu phương sai thống kê (xem file Mục 6).
- Lời hứa ở abstract: "Our code can be found at link" (có đường dẫn, nhưng PDF chỉ hiển thị chữ "link"; cần mở PDF để lấy URL). Phụ lục (supplementary) không có trong file.

## Tài liệu tham khảo (58 mục, trang 9-10)
Danh sách đánh số [1]-[58], xếp theo thứ tự chữ cái tên tác giả. Bản dịch tiếng Việt giữ nguyên danh sách và số thứ tự.

**Bản đồ các tài liệu chính (số [n] trùng với trích dẫn trong paper):**

| [n] | Tài liệu | Vai trò trong paper |
|---|---|---|
| [40] | Radford et al., CLIP, ICML 2021 | Mô hình nền |
| [27] | Li et al., BLIP, ICML 2022 | Ví dụ mô hình V-L |
| [47] | Wang, Liu, Wang, "Are gender-neutral queries really gender-neutral?...", EMNLP 2021 | **CLIP-clip** (baseline, đối thủ chính) |
| [8] | Chuang et al., "Debiasing vision-language models via biased prompts", ICLR 2023 | **Biased-prompts** (baseline); nguồn của phân rã Eq. (2) |
| [43] | Seth et al., DEAR, CVPR 2023 | Phân rã Eq. (2); nguồn metric công bằng |
| [3] | Berg et al., "A prompt array keeps the bias away...", ACL 2022 | Fair module dạng adversarial; nguồn metric công bằng |
| [10] | Dehdashtian et al., FairerCLIP, ICLR 2024 | Chiếu closed-form (không được so sánh) |
| [16] | Gerych et al., BendVLM, NeurIPS 2024 | Chiếu closed-form (không được so sánh) |
| [21] | Hirota et al., SANER, 2024 | Fair module (không được so sánh) |
| [24] | Kong et al., NeurIPS 2024 | Bias-neutralising (không được so sánh) |
| [49] | Wang, Zhang, Sang, FairCLIP, 2022 | Bias-neutralising (không được so sánh) |
| [25] | Kärkkäinen, Joo, FairFace, WACV 2021 | Tập huấn luyện/đánh giá |
| [56] | Zhang, Song, Qi, CVPR 2017 | Tập UTKFace |
| [18] | Gustafson et al., FACET, ICCV 2023 | Tập out-of-domain; nguồn cặp ảnh ở Mục 3.1 |
| [11] | Deng et al., ImageNet, CVPR 2009 | Đánh giá phân loại |
| [38] | Plummer et al., Flickr30k Entities, ICCV 2015 | Đánh giá truy xuất |
| [31] | May et al., SEAT, NAACL 2019 | Kiểm tra liên kết văn bản (Mục 3.2) |
| [45] | Steed, Caliskan, IEAT, FAccT 2021 | Kiểm tra liên kết ảnh (Mục 3.2) |
| [6] | Caliskan et al., WEAT, Science 2017 | Effect size |
| [26] | Li et al., ALBEF, NeurIPS 2021 | Cảm hứng hàng đợi |
| [20] | He et al., MoCo, CVPR 2020 | Cảm hứng hàng đợi |
| [5] | Bolukbasi et al., 2016 | Hard-Debiasing |
| [29], [41] | Liang et al. ACL 2020 (SentenceDebias); Ravfogel et al. ACL 2020 (Iterative Nullspace Projection) | Khử thiên kiến ngôn ngữ bằng phép chiếu |
| [34], [36] | StereoSet; CrowS-Pairs | Đo thiên kiến mức câu |
| [14], [19] | Feldman et al. KDD 2015; Hardt et al. NIPS 2016 | Demographic Parity, Equalized Odds |
| [17] | Geyik et al., KDD 2019 | Công bằng trong xếp hạng truy xuất |
| [9] | Dehdashtian et al., CVPR 2024 | Đánh đổi tiện ích-công bằng của CLIP |
| [4], [15] | Birhane et al. 2021; Garcia et al. 2023 | Thiên kiến trong dữ liệu ảnh-văn bản trên web |
| [1], [52] | Agarwal et al. 2021; Wolfe et al. FAccT 2022 | CLIP nhạy cảm với giới tính, tuổi |
| [48] | Wang, Liu, Wang, ACL 2022 | Thiên kiến ngôn ngữ trong biểu diễn đa phương thức |

Các ghi chú về tài liệu:
- Có nhiều mục tham khảo từ 2024 (NeurIPS 2024, ICLR 2024, CVPR 2024), khớp với ngày bản arXiv v1 (19/11/2024).
- Các phương pháp gần nhất về ý tưởng nhưng **không được dùng làm baseline** gồm DEAR [43], FairerCLIP [10], SANER [21], BendVLM [16].

## Những gì không có trong file 10 trang
- Phụ lục (supplementary): danh sách prompt thiên vị, cặp khái niệm chi tiết của các bài kiểm tra SEAT/IEAT, kết quả bổ sung (gồm race), chi tiết huấn luyện.
- Giá trị α, M, N, τ, kiến trúc BA, giá trị k của MaxSkew@k/NDKL@k.
- URL mã nguồn (chỉ có chữ "link" trong PDF).

**Why:** Người dùng đang làm final project về CLIP debiasing và yêu cầu đọc kỹ, lưu chi tiết từng phần paper.

**How to apply:** Dùng khi viết phần tài liệu tham khảo, phần hạn chế của báo cáo, hoặc khi cần tra tài liệu của một baseline. Khi cần các chi tiết thiếu, kiểm tra mã nguồn hoặc phụ lục của paper trên arXiv. Người dùng viết tiếng Việt, nên trả lời bằng tiếng Việt.
