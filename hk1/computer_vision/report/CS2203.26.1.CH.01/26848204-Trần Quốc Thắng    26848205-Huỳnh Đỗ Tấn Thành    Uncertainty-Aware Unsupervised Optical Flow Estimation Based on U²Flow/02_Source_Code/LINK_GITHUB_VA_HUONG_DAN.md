# Hạng mục 2: Mã nguồn (Source Code) — RigidFill (`where-photometry-is-blind`)

## 1. Đường dẫn trực tuyến công khai (Public — Truy cập tự do)

- **GitHub Repository (Public, MIT License):**
  https://github.com/HuynhDoTanThanh/where-photometry-is-blind
- **Project Page (GitHub Pages):**
  https://huynhdotanthanh.github.io/where-photometry-is-blind/
- **Kết quả đánh giá chính thức trên máy chủ KITTI 2015:**
  https://www.cvlibs.net/datasets/kitti/eval_scene_flow_detail.php?benchmark=flow&result=c8580c1241ee5c75e140111492d4440c7050d449

> **Lưu ý:** Toàn bộ mã nguồn công khai từ kho GitHub trên (phiên bản `v1.1.0`, commit `a519215`) cũng đã được sao chép đầy đủ, sạch sẽ vào thư mục con `where-photometry-is-blind/` ngay trong thư mục này để Giảng viên có thể kiểm tra và chạy trực tiếp mà không phụ thuộc kết nối mạng.

---

## 2. Cấu trúc mã nguồn (`where-photometry-is-blind/`)

```text
where-photometry-is-blind/
├── LICENSE                       # Giấy phép mã nguồn mở MIT
├── README.md                     # Tài liệu kỹ thuật chi tiết (tiếng Anh)
├── pyproject.toml                # Cấu hình đóng gói pip (rigidfill v1.1.0)
├── requirements.txt              # Phụ thuộc tối giản: numpy, opencv-python
├── rigidfill/                    # Gói thư viện chính (chỉ dùng NumPy và OpenCV)
│   ├── __init__.py               # API công khai của gói rigidfill
│   ├── pipeline.py               # Hàm đầu-cuối correct_flow() (hỗ trợ đa luồng CPU)
│   ├── geometry.py               # Ước lượng chuyển động camera (5-point RANSAC), tam giác hóa tuyến tính, tỉ lệ λ, chiếu lại flow cứng T
│   ├── gate.py                   # Cổng độ bất định uncertainty_gate, bộ tham số chuẩn PRESETS (u2flow, arflow, sunraft)
│   ├── resize.py                 # Nội suy bilinear theo quy ước của U²Flow bằng NumPy
│   ├── consistency.py            # Kiểm tra nhất quán tiến–lùi fb_consistency và điểm fb_score cho mạng không có nhánh uncertainty
│   ├── io.py                     # Đọc/ghi định dạng KITTI flow PNG (16-bit) và tệp hiệu chuẩn camera calib
│   ├── metrics.py                # Tính độ đo Fl (quy tắc KITTI-15) và EPE
│   ├── viz.py                    # Mã hóa màu trường optical flow và vẽ ảnh trực quan
│   └── synthetic.py              # Bộ sinh cảnh lái xe tổng hợp có ground truth cho demo và kiểm thử
├── examples/
│   ├── synthetic_demo.py         # Demo tự chạy hoàn toàn trên CPU (không cần tải dữ liệu)
│   └── run_u2flow.py             # Chạy U²Flow + RigidFill đầu-cuối trên bộ 3 ảnh KITTI
├── tests/                        # 40 kiểm thử đơn vị pytest (chạy trên CPU)
│   ├── test_synthetic.py         # Kiểm chứng khôi phục chuyển động, tỉ lệ λ và giảm sai số out-of-frame
│   ├── test_gate.py              # Kiểm chứng logic cổng chọn và các preset
│   ├── test_failures.py          # Kiểm chứng cơ chế fallback an toàn khi camera đứng yên hoặc thiếu điểm tựa
│   ├── test_threads.py           # Kiểm chứng đầu ra song song đa luồng giống từng bit (byte-identical) với đơn luồng
│   ├── test_resize.py            # Kiểm chứng phép đổi kích thước khớp với U²Flow
│   └── test_io.py                # Kiểm chứng đọc/ghi tệp KITTI flow và ma trận nội tại K
├── data/
│   └── kitti15_split.json        # Danh sách chia 100 ảnh phát triển (dev) / 100 ảnh kiểm tra giữ kín (held-out) của KITTI-15 (chỉ chứa ID ảnh, không chứa ground truth)
└── docs/                         # Mã nguồn trang web giới thiệu dự án (GitHub Pages)
```

---

## 3. Hướng dẫn cài đặt và chạy thử nhanh (CPU, không cần GPU)

Yêu cầu môi trường: **Python ≥ 3.9**, chỉ cần `numpy` và `opencv-python`.

```bash
cd where-photometry-is-blind

# 1. Cài đặt gói rigidfill
pip install -e .

# 2. Chạy demo cảnh lái xe tổng hợp (không cần tải KITTI hay checkpoint)
python examples/synthetic_demo.py

# 3. Chạy toàn bộ bộ kiểm thử đơn vị (40 test cases)
pip install -e ".[test]"
pytest -q
```

### Kết quả kiểm chứng thực tế trước khi nộp

- **`pytest -q`**: `40 passed` (tất cả 40 kiểm thử về hình học, cổng chọn, ngoại lệ fallback, định dạng KITTI và tương đương từng bit giữa đa luồng/đơn luồng đều đạt).
- **`python examples/synthetic_demo.py`**: trên cảnh lái xe tổng hợp có mạng mô phỏng ước lượng thiếu ở vùng rời khung, RigidFill khôi phục tỉ lệ dịch chuyển $|t| = 1{,}117$ (giá trị thật $1{,}111$), giảm EPE vùng rời khung từ `28.722 px` xuống `1.459 px` và EPE toàn ảnh từ `5.745 px` xuống `0.411 px`.

---

## 4. Chạy kết hợp với mô hình nền U²Flow (Sun et al., CVPR 2026)

Mã nguồn gốc của **U²Flow** (`https://github.com/sunzunyi/U2FLOW`) và các trọng số phát hành (`kitti.pth`, `sintel.pth`) **không được đính kèm trực tiếp** trong thư mục này vì kho mã nguồn gốc của tác giả Sun et al. không kèm giấy phép phân phối lại (no LICENSE). Để chạy kịch bản `examples/run_u2flow.py` trên dữ liệu KITTI thật:

1. Tải mã nguồn U²Flow và checkpoint `kitti.pth` trực tiếp từ kho chính thức: `https://github.com/sunzunyi/U2FLOW`.
2. Tải dữ liệu KITTI Optical Flow từ trang chính thức của KITTI (`https://www.cvlibs.net/datasets/kitti/`).
3. Chạy lệnh:

```bash
python examples/run_u2flow.py \
  --u2flow /duong/dan/toi/U2FLOW \
  --ckpt /duong/dan/toi/U2FLOW/checkpoints/kitti.pth \
  --frames training/image_2/000163_09.png training/image_2/000163_10.png training/image_2/000163_11.png \
  --calib training/calib/000163.txt \
  --gt training/flow_occ/000163_10.png \
  --out outputs/u2flow
```

---

## 5. Minh bạch về bản quyền và sử dụng công cụ AI

- **Bản quyền mã nguồn RigidFill:** Giấy phép MIT (thuộc nhóm tác giả Huỳnh Đỗ Tấn Thành và Trần Quốc Thắng).
- **Công cụ hỗ trợ:** Trong quá trình phát triển mã nguồn, kiểm thử và biên soạn tài liệu, nhóm có sử dụng các trợ lý lập trình dựa trên mô hình ngôn ngữ lớn (Claude Code và OpenAI Codex); toàn bộ kết quả thực nghiệm, mã nguồn và phân tích đều do hai thành viên kiểm duyệt và chịu trách nhiệm.
