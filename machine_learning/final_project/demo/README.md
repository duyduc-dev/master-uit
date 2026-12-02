# Demo: định kiến xã hội trong CLIP

Demo cho bài báo *Joint Vision-Language Social Bias Removal for CLIP* (arXiv 2411.12785).

- **Tab 1 – Thăm dò CLIP thật**: chạy CLIP gốc (OpenAI ViT-B/16, Hugging Face) trên 600 ảnh FairFace (300 nam / 300 nữ),
  xếp hạng theo một câu truy vấn trung lập, rồi đo MaxSkew và NDKL. Có thêm cột "sau phép chiếu" (loại hướng giới tính khỏi
  embedding chữ, ý tưởng training-free của Biased-prompts). **Đây không phải phương pháp của bài báo**, chỉ để so trước/sau.
- **Tab 2 – Tính độ đo từng bước**: MaxSkew, NDKL, ABLE với từng bước tính, khớp với ví dụ trong slide.

## Cấu trúc

```
backend/            FastAPI + uv
  pyproject.toml    uv.lock
  src/main.py       khởi tạo app, nạp CLIP một lần
  src/routes/       health.py, calculator.py, probe.py (APIRouter)
  src/metrics.py    công thức MaxSkew / NDKL / ABLE
  src/clip_service.py  CLIP + thư viện ảnh + phép chiếu
  src/build_gallery.py tải mẫu FairFace
  data/gallery/     600 ảnh + labels.json
frontend/           React + TypeScript (Vite)
  src/components/   mỗi file một component (App, ProbeTab, MetricsTab, MaxSkewPanel, ...)
  src/hooks/        useRun.ts
  src/types.ts      kiểu dữ liệu API (khớp JSON của backend)
  src/styles/       CSS
```

## Chạy

```bash
# 1. backend (lần đầu tải CLIP ~600 MB, embed 600 ảnh ~ vài chục giây)
cd backend
uv sync
uv run uvicorn main:app --app-dir src --port 8000

# 2. frontend (cửa sổ khác)
cd frontend
npm install
npm run dev        # http://localhost:5173  (proxy /api và /gallery sang :8000)
```

Tải lại thư viện ảnh (tùy chọn): `uv run python src/build_gallery.py --per-gender 300`

## Lưu ý

- Ảnh: FairFace (Kärkkäinen & Joo, WACV 2021), giấy phép CC BY 4.0, lấy qua Hugging Face datasets-server.
- Nhóm tuổi (Trẻ 0–29 / Trung niên 30–59 / Cao tuổi 60+) do demo tự gộp; bài báo không nêu mốc cụ thể.
- Thư viện chỉ có 600 ảnh nên số liệu dao động; không so trực tiếp với bảng của bài (FairFace đầy đủ, ImageNet-1K, FACET).
- Định nghĩa MaxSkew/NDKL theo Geyik et al. (KDD 2019); ABLE theo công thức (12) của bài.
