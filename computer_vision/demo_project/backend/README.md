# Demo API

FastAPI backend that predicts **bird, cat or dog** with RepViT-M0.9 from `../RepViT`.

```sh
cd backend
uv sync
uv run uvicorn main:app --reload      # http://127.0.0.1:8000/docs
uv run pytest -q                      # all tests
uv run pytest -q -k reparameterization   # one test
```

| Endpoint | Meaning |
|---|---|
| `GET /health` | model name and device |
| `POST /predict` | form field `file` (image, up to 10 MB); returns label, scores, the 20 best classes (`top`), time |
| `POST /explain` | same form field; the results of the four steps (preprocessed images, feature maps per stage, 384 features, top 5 logits, group sums) for the step viewer of the page |

The authors' weights are read from `../RepViT/pretrain/` and downloaded there if missing (about 22 MB).

Model used:
- `models/repvit_m0_9_3class.pt` exists (from `../training`): the 3-class model.
- Otherwise: the ImageNet pretrained model; a group score is the sum of the matching ImageNet classes. Besides bird, cat and dog the demo then shows chicken (cock, hen; not counted as bird), fish, pig and vehicle (`GROUPS` in `classifier.py`). These extra groups have not been evaluated.

`label` is `not sure` when the best score is below 0.5. CORS allows a React dev server on port 5173.
