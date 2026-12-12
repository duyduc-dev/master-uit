---
name: clip-debiasing-slide-deck-ppt
description: Deck 23 slide ở ppt/CLIP_Debiasing_Presentation.pptx và bản v2 có thêm 2 slide minh họa L_cd; sở thích của người dùng về cách giải thích phương pháp
metadata:
  node_type: memory
  type: project
  originSessionId: f65ff2e2-e842-429f-997f-0e04af5cc913
  modified: 2026-12-06T06:57:57.147Z
---

Deck hiện tại của người dùng: `ppt/CLIP_Debiasing_Presentation.pptx` (23 slide, slide 16 và 18 bị ẩn, có bình luận PowerPoint). Slide 8-10 là L_ba (công thức, rồi hai slide hình vector "Ý TƯỞNG TỔNG QUAN"), slide 11 là công thức L_cd, slide 12 là toàn cảnh Hình 4, slide 13 là loss tổng. Bản cũ 10 phút và kịch bản nằm ở `final_project/powerpoint/` (đã cũ, đừng dùng làm nguồn).

2026-12-05: tạo `ppt/CLIP_Debiasing_Presentation_v2.pptx` = bản gốc + 2 slide minh họa L_cd chèn ngay sau slide 11 (trước/sau khi học, vector 2 chiều và 3 biểu đồ cột, số 70/20/10, 60/30/10, 51/44/5 khớp ví dụ ở slide L_cd). Hình và script vẽ: `ppt/lcd_figures/`. Cảnh báo kiểm tra có sẵn trong file gốc: `modernComment_109_0.xml` trùng authorid (không do ta gây ra).

2026-12-05 (sau đó): người dùng tự chỉnh v2 (slide 14 thành "Bước 4: Huấn luyện kết hợp hai loss, suy luận chỉ cần phép trừ", φ̄ gọi là "phần không thiên kiến"). Tạo `ppt/CLIP_Debiasing_Presentation_v3.pptx` = v2 của người dùng + 2 slide hình Bước 4 (slide 15 huấn luyện: L = 0,3×0,8286 + 0,7×0,0401 ≈ 0,277, α=0,3 theo code; slide 16 sử dụng: ví dụ vector 2 chiều, phép trừ). Script vẽ thêm vào `ppt/lcd_figures/`. Bản mới nhất là v3; v2 là bản người dùng đã sửa, không ghi đè.

Sau đó người dùng muốn "công thức ghi ra rõ ràng": tạo `ppt/CLIP_Debiasing_Presentation_v4.pptx` (mới nhất) = v3 + khung công thức native lớn, chú thích ký hiệu và ví dụ số ở cột phải của slide 15-16 (v3 đang mở trong PowerPoint nên không ghi đè). Chưa hỏi được có muốn làm tương tự cho slide 12-13 (L_cd) không.

Sau đó người dùng chèn ảnh vector vào slide 7 và muốn nền trong suốt + gọi φ̄ là "phần không thiên kiến" thay "phần trung lập": tạo `ppt/CLIP_Debiasing_Presentation_v5.pptx` (mới nhất) = v4 của người dùng + ảnh slide 7 vẽ lại nền trong suốt + thay chữ ở slide 4 và ghi chú slide 7, 17. Còn sót "trung lập" trong chữ NHÚNG TRONG ẢNH ở slide 9, 10, 17 (không sửa được bằng thay văn bản, cần vẽ lại) và ở slide 3 ghi chú, slide 10 ("điểm nurse trung lập", nghĩa khác). Kịch bản cũ ở `final_project/powerpoint/v12/` vẫn dùng "phần trung lập".

Sau đó người dùng bảo thay hết "trung lập" ở slide 5-17: `ppt/CLIP_Debiasing_Presentation_v6.pptx` (mới nhất) = v5 + sửa chữ NHÚNG trong ảnh slide 9, 10, 17 (xóa chữ cũ, vẽ chữ mới bằng PIL, giữ nguyên nét vẽ) + slide 10 chữ và ghi chú. Chỉ còn "khái niệm trung lập" trong ghi chú slide 3 (ngoài phạm vi, nghĩa khác). Muốn đổi chữ trong ảnh: dùng `ppt/lcd_figures/replace_text_in_images.py`.

Lỗi ô vuông ở slide 14 ("α ▯ [0, 1]"): font Cambria đậm không có ký tự ∈ trong PowerPoint trên máy người dùng (LibreOffice không tái hiện được vì tự thay font). `ppt/CLIP_Debiasing_Presentation_v7.pptx` (mới nhất) đổi riêng các ký tự ∈ ∉ ⟨ ⟩ ‖ 𝒬 𝒱 𝒯 sang font "Cambria Math" ở slide 8, 14, 15. Khi thêm ký hiệu toán vào slide, đặt font Cambria Math cho riêng ký tự đó.

2026-12-06: bản nộp nằm ở `submission/MACHINE_LEARNING/` (kiểm tra 2026-12-13: có hai pptx `CLIP_Debiasing_Presentation.pptx` và `_v2.pptx`, thư mục cũ tên `submitation/` không còn). Đã tạo bản `_renumbered.pptx` (không còn trong `submission/`): thêm số trang cho slide 7, 22, 24; đánh số TĨNH liên tục cho các slide hiển thị (26 trang, không nhảy qua slide ẩn). Số tĩnh không tự cập nhật khi chèn/đổi thứ tự slide, phải chạy lại. Tham chiếu cũ "slide 12" (slide 5) và "slide 12–14" (ghi chú slide 2) vẫn trỏ sai.

2026-12-13: kiểm tra bản nộp `_v2`: slide 25 ghi "10/16 cấu hình có ABLE cao nhất" không khớp: số bài báo là 8 thắng + 1 hòa, số chạy lại trên slide 21-22 là 6/16. Xem [[clip-debiasing-reproduction-results]].

**Why:** người dùng thấy L_ba có hình minh họa còn L_cd thì không, và nói nhiều lần là chưa hiểu bước này.

**How to apply:** người dùng hiểu phương pháp tốt nhất qua sơ đồ/hình có ví dụ số cụ thể, giải thích bằng từ thông dụng tiếng Việt. Không ghi đè file của người dùng, tạo bản mới. Người dùng hay mở file trong PowerPoint, nên kiểm tra khóa file trước khi ghi.
