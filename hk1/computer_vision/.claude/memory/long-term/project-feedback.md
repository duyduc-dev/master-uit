# Feedback on the final project (noted 2026-11-28 ~15:40)

The user sent this list under "đóng góp" and asked to note it first. Who gave it is not stated.
**Status: applied 2026-12-12 in `12_dec_2026/` (`BaoCao_RepViT_v10.pptx`, 26 slides, and script v10), made from `others/v9`. MobileNetV3-L kept as the comparison; Imagenette only in the script's Q&A. Slide numbers below are v9's.**

## Verbatim

- Đầu ra output bài toán sẽ là nhắn và phần trăm, còn xác suất con nào cao nhất chỉ áp dụng cho phần mềm
- Tìm hiểu kỹ xử lý cắt ảnh như nào
- Về Network architecture, hàm softmax ở đây là softmax gì và gộp trung bình nghĩa là sao
- Bộ dữ liệu chỉ cần train 1 bộ là được
- cập nhập đúng data
- chỉ cần train 1 mô hình là được (added by the user later on 11-28)

## What each means for the deck (slide numbers of `others/v9`)

1. Output = label and percentage. "Choose the highest" belongs to the software only: slides 4, 6 (step 4), 7.
2. Cropping, in detail (slide 8, maybe a new slide). Demo (`backend/classifier.py`): short side to 256 (bicubic), centre crop 224. Slide 8 photo 600x397 -> 386x256 -> columns 81-305, rows 16-240 (checked against the slide picture: close, mean difference 6.8 of 255). CIFAR-10 training (`train.py` `prepare`): no centre crop; random flip and shift up to 4 px (training only), bilinear 32->224, ImageNet normalization.
3. Softmax: the ordinary multi-class softmax, p_i = exp(z_i) / sum_j exp(z_j) (3 classes in the project, 1000 in the demo). Average pooling: global, each 7x7 channel -> mean of 49 values, so 384x7x7 -> 384; then BatchNorm + Linear (`BN_Linear`).
4. One dataset is enough: keep CIFAR-10; Imagenette and ImageNet-1K training leave slides 14, 23, 24 and the script (pretrained weights still come from ImageNet-1K, say so).
5. "Correct data" (interpretation, not confirmed): CIFAR-10 bird/cat/dog, verified by loading: train 13,500 (4,500 each), validation 1,500 (500 each, split from the official training set, seed 42), test 3,000 (1,000 each), 32x32 RGB.
6. One trained model is enough (RepViT-M0.9 on CIFAR-10). Not yet decided whether the MobileNetV3-L comparison (slides 16, 18, 23) stays. Recommended to keep it: it is already done and rubric item 4.3 asks for the results of the methods (plural).

## Slide preferences the user gave on 11-28 (recorded 12-12 from the session)

- Keep the deck simple, like `others/Moving Human Detection.pptx` (borrow structure only); about 25 slides.
- Slide titles follow the paper's wording; explain the steps in more detail.
- Show formulas (asked why they were missing).
- Put screenshots of the demo in the slides.
- No `TheoSlide_*` folders.
- The user's own edits removed: the Imagenette result slide, the thanks slide, the numeric-example slide, several footnotes. Do not bring them back unasked.
