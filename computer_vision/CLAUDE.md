# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Course materials for **CS2203 – Image Processing and Computer Vision** (Xử lý ảnh và Thị giác máy tính), UIT, VNU-HCM. The folder holds lecture slides in `docs/`, notes in `.claude/memory/`, the final project (demo and training code) in `demo_project/` and paper PDFs in `paper/`. It is not a git repository (`demo_project/RepViT/` has its own `.git`), and no linter is set up.

Slides are mostly in Vietnamese, with some in English or mixed.

## Demo project

The user wants `demo_project/` to contain `backend/`, `frontend/`, `app/`, `RepViT/` and `training/`.

- `app/`: Expo SDK 57 / React Native phone version of the frontend; RepViT-M0.9 runs on the device as TensorFlow Lite (`react-native-fast-tflite`), no backend. `sh scripts/export_model.sh` rebuilds `assets/model/` from `backend/classifier.py` (run it after changing groups); `npm run typecheck`. Needs a native build (`expo run:ios` / `run:android`, not Expo Go): done for the iOS 27.2 simulator and the user's iPhone (needs `ios.enableSceneSupport`), not yet on Android. Details in its README.

- `RepViT/`: full clone of https://github.com/THU-MIG/RepViT. Never edit original files; the only additions are `pyproject.toml`, `pkg_repvit/`, `PACKAGING.md` and the git-ignored `pretrain/` (all released weights, `download.sh`). The package maps `model/repvit.py` and `utils.py` into `repvit` and is not editable: after changes run `uv sync --reinstall-package repvit` in `demo_project/backend` and `demo_project/training`. `detection/`, `segmentation/`, `sam/`, `main.py` are not packaged and have not been run.
- `backend/`: FastAPI, `uv`, Python 3.12. `classifier.py` uses `models/repvit_m0_9_3class.pt` (a copy of `../training/runs/repvit_m0_9/best.pt`) if present, else the ImageNet checkpoint in `RepViT/pretrain/` and sums ImageNet classes into bird/cat/dog.
- `frontend/`: React + TypeScript (Vite). Must run on port 5173 (backend CORS). `src/types.ts` mirrors the API responses of `backend/main.py`.
- `training/`: separate `uv` project. `train.py` fine-tunes RepViT-M0.9 or MobileNetV3-L on CIFAR-10 bird/cat/dog on MPS or CUDA; remote server steps are in its README.

```sh
cd demo_project/backend
uv run uvicorn main:app --reload
uv run pytest -q                          # all tests
uv run pytest -q -k reparameterization    # one test

cd demo_project/frontend
npm install
npm run dev                               # http://localhost:5173
npm run build                             # type check and build

cd demo_project/training
uv run python train.py --model repvit_m0_9 --fast    # smoke test, writes runs_fast/
uv run python train.py --model repvit_m0_9           # full run, writes runs/
uv run python train.py --model mobilenet_v3_large
uv run python train_imagenette.py --model repvit_m0_9    # from scratch; continue_imagenette.sh runs rounds
uv run --with pyarrow python eval_imagenet.py --parquet data/imagenet_hf/data   # authors' model on val
caffeinate -i sh run_imagenet1k.sh                       # download, wait, train on ImageNet-1K
caffeinate -i python3 -u monitor.py                      # watch both herdr jobs, restart crashes
```

Long jobs run in herdr tabs. Do not edit the `.sh` files while they are running, and keep the memory limit in mind (18 GB Mac).

`.venv/` folders do not survive moving; delete and run `uv sync`.

## Memory

Everything remembered about this folder stays inside this folder. Do not write to the global memory directory under `~/.claude/` (auto memory is turned off in `.claude/settings.json`).

- **Long-term:** `.claude/memory/long-term/*.md`, indexed by `.claude/memory/MEMORY.md`. Stable facts: slide knowledge, decisions, user preferences. Read the matching note before answering a topic question; open the PDF when the note lacks the detail or exact wording matters.
- **Short-term:** `.claude/memory/short-term.md`. Current focus, open items, the last 5 sessions.

After meaningful work, or when asked to remember something, update `short-term.md`. Move facts that stay true into a long-term note (add new notes to the index) and delete finished or outdated entries. Check `.claude/memory/long-term/slide-errors.md` before relying on a slide formula or number.

@.claude/memory/MEMORY.md
@.claude/memory/short-term.md

## Reading the slides

Poppler is installed. The Python package `pypdf` is not.

```sh
pdfinfo docs/2026.Anhso.pdf                              # page count
pdftotext -f 1 -l 10 -layout docs/2026.Anhso.pdf -       # text of a page range
pdftoppm -f 5 -l 5 -r 100 -png <pdf> <out-prefix>        # render a page as an image
pdftotext <pdf> - | grep -in 'sobel'                     # search one deck
for f in docs/*.pdf; do pdftotext "$f" - | grep -qi 'sobel' && echo "$f"; done   # search all decks
```

- Text extraction garbles formulas and drops figures. Render the page (or use the Read tool with `pages`, max 20 per request) before quoting any math or describing a diagram.
- Quote paths or use globs: filenames contain spaces, parentheses and Vietnamese diacritics (e.g. `docs/*Bai01*`).

## Topic map

Filenames are inconsistent (`BaiNN` numbering is partial and repeats) and do not always match the content.

| Topic | File in `docs/` | Covers |
|---|---|---|
| Course intro | `2026_Aug.Bai01_*` | Assessment and project requirements |
| CV overview | `Bai06_CV_Gioithieu` | Applications, research topics, conferences |
| Digital images | `2026.Anhso` | Sampling and quantization, formats, color spaces, comparing images with distance measures |
| Point operations | `2026.Bai02_Xulyanh_01` | Thresholding, brightness, contrast, inversion |
| Noise | `2026.Bai02_Xulyanh_02` | Noise types, nonlinear (median) filtering, evaluating results |
| Edges | `2026.Bai02_Xulyanh_03` | Roberts, Prewitt, Sobel, second-order methods, Canny |
| Augmentation and geometry | `Bai04_Cac phep bien doi hinh hoc` | Data augmentation, interpolation, scale, flip, shear, rotation, affine |
| Classification | `Bai06_CV_Classification` | Problem statement, evaluation metrics (scikit-learn) |
| KNN and linear classifiers | `Classification_KNN_ Linear Classifier` | Histogram features, KNN, linear classifier |
| CNN | `Classification - CNN` | Layers, parameter counting, training, transfer learning |
| Segmentation | `2025.Phandoananh` | Thresholding, k-means, qualitative and quantitative evaluation |
| Localization | `2026.Object Localization_P1` | Bounding boxes, metrics, sliding window + classifier |
| Detection | `2026.Object Detection` | Traditional and deep learning methods |
| Detection metrics | `2025.ObjectDetection_EvalMetrics (2)` | IoU, AP, mAP, COCO metrics, NMS and Soft-NMS |
| Image retrieval | `Bai10_ImageRetrieval` | Search methods, retrieval metrics |
| Self-supervised learning | `2026.SelfSupervisedLearning` | Contrastive learning, SimCLR, MoCo, BYOL, DINO, MAE, CLIP |

## Assessment

15 sessions, 4 credits. Final theory exam 50%, final project 50%. Project groups have 1–3 students; a student who does not present in class receives no score.

The project submission is a detailed report, source code and presentation slides. The report and presentation must cover:

1. Group members and each member's level of completion
2. Motivation and importance of the problem
3. Problem statement: input, output, illustrative example
4. Method
5. Experiments: dataset, evaluation metrics, environment, results table, result visualizations
6. Analysis of strengths and limitations
7. References

Recommended references: Szeliski, *Computer Vision: Algorithms and Applications* (https://szeliski.org/Book/), MIT 6.869, Cornell CS5670, and CVF Open Access.
