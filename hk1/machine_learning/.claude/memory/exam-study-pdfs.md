---
name: exam-study-pdfs
description: tài liệu ôn thi môn Máy học trong on_thi/ và cách người dùng muốn giải thích
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0ebf23b9-8907-4c85-98f2-87e7a4616e5d
  modified: 2026-12-12T20:38:22.552Z
---

Tài liệu ôn thi nằm ở `on_thi/`: mỗi bài trong `docs/` một PDF (01–17), file gộp `00_On_thi_tong_hop.pdf` (dựng 2026-12-13). Ba file `BT*_giai_thich.pdf` ở đó không do phiên dựng 17 bài tạo ra.

Người dùng yêu cầu khi làm tài liệu học: không chỉ dịch lại slide mà giải thích nó là gì, tại sao, để người mới đọc hiểu được; biểu thức phải hiển thị dạng LaTeX.

Ngày 2026-12-13, khi làm 3 file `BT*_giai_thich.pdf` (giải thích BT1–BT3), người dùng yêu cầu thêm hai điều:
- Mỗi hình hoặc chart phải có mục "Cách đọc": trục là gì, màu và ký hiệu là gì, so sánh cái gì với cái gì, rút ra kết luận gì.
- Mọi công thức đều phải là LaTeX, kể cả ký hiệu nhỏ ($n$, $D_1$, $E_{in}$), số khoa học ($8.13 \times 10^{-4}$, không viết `8.13e-4`), tọa độ và nhãn trong hình tự vẽ.

**Why:** dùng để ôn thi, đọc một mình.
**How to apply:** viết tiếng Việt, giữ thuật ngữ tiếng Anh, thêm ví dụ số; đánh dấu phần bổ sung ngoài slide.

2026-12-13 (sau đó): người dùng hỏi mỗi slide của `docs/` đã có mục giải thích riêng chưa; trước đó nhiều bài gộp nhiều slide vào một mục (`@@ 11-22`). Đã tách hết: mỗi trong 692 slide của 17 bài có đúng một khối `@@ n` trong `on_thi/source/md/Lxx.md` (L01, L02, L14, L17 vốn đã đủ), file gộp còn 397 trang. Slide chia phần chỉ ghi "chưa có nội dung"; khung hoạt hình mô tả phần mới của từng khung. Build: `venv/bin/python build.py` trong `on_thi/source` (venv Python 3.9 phải cài markdown/pypdf không ghim phiên bản vì requirements.txt ghim bản mới hơn). Cảnh báo KaTeX "No character metrics" ở L04, L11, L12, L13, L15, L17 là do chữ Việt trong `\text{}` có sẵn từ trước, vẫn hiển thị được.

2026-12-13 (sau nữa): người dùng muốn sau mỗi cụm slide có phần tổng hợp "các slide đó làm gì", càng chi tiết càng tốt. Đã thêm 109 khối tổng hợp trong `on_thi/source/md/Lxx.md` bằng cú pháp `@@ S a-b Tiêu đề` (build.py vẽ khung xanh, không kèm ảnh): mỗi cụm slide một khối (làm gì, mạch nối, công thức, ví dụ số, dễ nhầm, dùng ở đâu) và một khối "Cả bài trong một trang" ở cuối mỗi bài. Khối cụm chèn sau slide cuối của cụm; khối cả bài nối cuối file (sau mục "Cần nhớ"). File gộp 456 trang. Khi tách khối `@@` bằng script, nhớ giữ lại phần `## Cần nhớ` nằm trong khối slide cuối (từng làm mất của bài 15, đã khôi phục). Một số ví dụ số trong khối tổng hợp do ta tự thêm (không có trên slide).

2026-12-13 (câu hỏi ôn thi): người dùng thi môn này gồm trắc nghiệm và tự luận, và muốn mọi giải thích dễ hiểu như dành cho người mới. Đã soạn ngân hàng câu hỏi trong `on_thi/source/qa/Qxx.md` (Q01-Q17 theo bài, QB1-QB3 theo bài tập, QD1-QD2 đề thi thử) bằng cú pháp `@@ MC <slide>` / `@@ TL <slide> <điểm>` + `---` lời giải; build bằng `venv/bin/python build_qa.py` ra `on_thi/cau_hoi/` (kèm `00_Ngan_hang_cau_hoi_tong_hop.pdf`); đáp án trắc nghiệm tự xáo ngẫu nhiên (seed cố định). Hai đề thi thử theo bố cục đề thi UIT (lấy từ `computer_vision/dethi/Dethi_CS2203...pdf`: tiêu đề trường, khung thí sinh, câu có điểm và dòng chấm, câu bảng điền A/B/C/D, đếm tham số, confusion matrix) nằm ở `on_thi/source/de/DE1.md`, `DE2.md`, build bằng `build_de.py` ra `De_thi_thu_UIT_*_DeBai.pdf` và `_LoiGiai.pdf`. Chưa biết đề thật môn Máy học có cùng bố cục đề CV hay không. Giải thích trắc nghiệm của Q01-Q12 ngắn hơn Q13-Q17 (đã thêm mục "Đọc trước cho người mới" ở đầu mỗi bài).

2026-12-13 (bổ sung độ phủ): đã thêm mục "Bổ sung theo từng slide" cuối mỗi `qa/Qxx.md` để mỗi slide nội dung có ít nhất một câu trắc nghiệm gắn đúng số slide: 631/692 slide có thẻ riêng, thêm khoảng 28 slide hoạt hình (bài 5, bài 15) được phủ bằng câu theo cụm; còn lại là slide bìa và slide chia phần (không có nội dung để hỏi). Nhiều câu bổ sung là câu ngắn kiểm tra nhớ ý của đúng một slide, không phải câu tính tay.

2026-12-13 (làm cả 3): đã thêm câu tính tay (mục "Bổ sung: bài tính tay" cuối mỗi `qa/Qxx.md`, lời giải từng bước), câu mô tả từng khung hoạt hình (bài 5, bài 15, dạng TL gắn dải slide) và câu cho slide bìa/chia phần (gắn dải 3-4, 8-9...); viết lại toàn bộ giải thích trắc nghiệm của các câu gốc bài 1-12 theo kiểu người mới (ví dụ, vì sao đáp án khác sai) bằng script `apply()` thay dòng `= X | ...` theo thứ tự câu MC trong file. Ngân hàng: 781 trắc nghiệm, 156 tự luận. Các câu "bổ sung theo từng slide" (cuối mỗi file) vẫn giải thích một dòng.

2026-12-13 (gộp một file): người dùng muốn gộp tất cả vào 1 PDF, chữ nhỏ hơn. `on_thi/source/build_all.py` (chạy `venv/bin/python build_all.py`) dựng `on_thi/ON_THI_TONG_HOP_1_FILE.pdf` (387 trang, 58 MB): bìa + mục lục, từng bài (giải thích từng slide rồi câu hỏi), BT1-3 (file giải thích cũ `BT*_giai_thich.pdf` đưa vào nguyên cỡ chữ vì không có nguồn md, kèm câu hỏi), hai đề thi thử và lời giải; bookmark lồng nhau. Cỡ chữ 8.4pt (gốc 10.5), ảnh slide còn 33% bề ngang, lề 8-9 mm. Số trang đánh lại theo từng phần.

