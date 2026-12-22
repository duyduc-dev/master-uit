# Mã nguồn tài liệu ôn thi

- `md/L01.md` … `md/L17.md`: phần giải thích của từng bài (sửa ở đây).
- `img/`: ảnh các slide.
- `build.py`: dựng PDF vào thư mục `on_thi/`, sau đó gộp thành `00_On_thi_tong_hop.pdf`.

## Cách chạy (macOS, cần Google Chrome và Node)

```bash
python3 -m venv venv && venv/bin/pip install -r requirements.txt
npm ci
venv/bin/python build.py L13   # một bài (file gộp cũng được dựng lại)
venv/bin/python build.py       # tất cả
```

Trong md, `@@ 5 Tiêu đề` mở đầu phần giải thích slide 5; công thức viết bằng `$...$` hoặc `$$...$$`.
