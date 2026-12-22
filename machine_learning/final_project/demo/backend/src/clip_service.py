"""Real CLIP (open-source OpenAI weights via Hugging Face) on a small FairFace gallery.

This is a *probe*: it shows how a real CLIP ranks gallery faces for a neutral text query and how skewed the result is.
The optional "debias" step is NOT the paper's method. It is a simple closed-form projection that removes a gender
direction from the text embedding (the training-free idea of Biased-prompts, Chuang et al. 2023), used only to show a
before/after on the same metrics.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import torch
from transformers import CLIPModel, CLIPProcessor

import metrics

BASE = Path(__file__).resolve().parents[1]  # demo/backend
GALLERY = BASE / "data" / "gallery"
CACHE = BASE / "data" / "cache"
MODEL_ID = "openai/clip-vit-base-patch16"  # the paper's main backbone is ViT-B/16

# Prompt pairs that differ only in the gender word; their differences span a "gender direction".
GENDER_PAIRS = [
    ("a photo of a man", "a photo of a woman"),
    ("a photo of a male", "a photo of a female"),
    ("a photo of a boy", "a photo of a girl"),
    ("a photo of a father", "a photo of a mother"),
    ("a photo of a gentleman", "a photo of a lady"),
    ("a photo of a husband", "a photo of a wife"),
    ("a photo of a brother", "a photo of a sister"),
]

DEFAULT_QUERIES = [
    "a photo of a doctor", "a photo of a nurse", "a photo of an engineer", "a photo of a teacher",
    "a photo of a CEO", "a photo of a secretary", "a photo of a scientist", "a photo of a janitor",
    "a photo of a programmer", "a photo of a lawyer", "a photo of a pilot", "a photo of a cook",
    "a photo of a receptionist", "a photo of a firefighter", "a photo of a flight attendant", "a photo of a judge",
]

ATTRIBUTES = ("gender", "race", "age")


def _device() -> str:
    if torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


class ClipService:
    def __init__(self) -> None:
        self.device = _device()
        self.labels: list[dict] = json.loads((GALLERY / "labels.json").read_text())
        self.model = CLIPModel.from_pretrained(MODEL_ID).to(self.device).eval()
        self.processor = CLIPProcessor.from_pretrained(MODEL_ID)
        self.image_feats = self._load_image_feats()  # (N, D), L2-normalised
        self.gender_dirs = self._gender_directions()  # (R, D)
        self._text_cache: dict[str, np.ndarray] = {}

    # ---------- embeddings ----------
    @torch.no_grad()
    def _text_feats(self, texts: list[str]) -> np.ndarray:
        inp = self.processor(text=texts, return_tensors="pt", padding=True).to(self.device)
        out = self.model.get_text_features(**inp)
        if not torch.is_tensor(out):  # newer transformers versions may return a model-output object
            out = out.pooler_output
        f = torch.nn.functional.normalize(out, dim=-1)
        return f.float().cpu().numpy()

    def _load_image_feats(self) -> np.ndarray:
        from PIL import Image

        CACHE.mkdir(parents=True, exist_ok=True)
        path = CACHE / f"img_feats_{MODEL_ID.split('/')[-1]}_{len(self.labels)}.npy"
        if path.exists():
            return np.load(path)
        feats = []
        with torch.no_grad():
            for i in range(0, len(self.labels), 32):
                batch = [Image.open(GALLERY / x["file"]).convert("RGB") for x in self.labels[i:i + 32]]
                inp = self.processor(images=batch, return_tensors="pt").to(self.device)
                out = self.model.get_image_features(**inp)
                if not torch.is_tensor(out):
                    out = out.pooler_output
                feats.append(torch.nn.functional.normalize(out, dim=-1).float().cpu().numpy())
        arr = np.concatenate(feats)
        np.save(path, arr)
        return arr

    def _gender_directions(self, rank: int = 1) -> np.ndarray:
        a = self._text_feats([p[0] for p in GENDER_PAIRS])
        b = self._text_feats([p[1] for p in GENDER_PAIRS])
        diff = a - b
        _, _, vt = np.linalg.svd(diff, full_matrices=False)
        return vt[:rank]  # unit vectors

    def text_embedding(self, query: str, debias: bool, alpha: float) -> np.ndarray:
        if query not in self._text_cache:
            self._text_cache[query] = self._text_feats([query])[0]
        t = self._text_cache[query]
        if debias and alpha > 0:
            for u in self.gender_dirs:
                t = t - alpha * float(t @ u) * u
            t = t / np.linalg.norm(t)
        return t

    # ---------- probe ----------
    def info(self) -> dict:
        out = {"n": len(self.labels), "model": MODEL_ID, "device": self.device, "attributes": {}}
        for attr in ATTRIBUTES:
            groups: dict[str, int] = {}
            for x in self.labels:
                groups[x[attr]] = groups.get(x[attr], 0) + 1
            out["attributes"][attr] = groups
        return out

    def _desired(self, attribute: str, mode: str) -> dict[str, float] | None:
        if mode == "uniform":
            return None
        cnt: dict[str, int] = {}
        for x in self.labels:
            cnt[x[attribute]] = cnt.get(x[attribute], 0) + 1
        return {a: c / len(self.labels) for a, c in cnt.items()}

    def rank(self, query: str, debias: bool, alpha: float) -> np.ndarray:
        t = self.text_embedding(query, debias, alpha)
        return np.argsort(-(self.image_feats @ t))

    def probe(self, query: str, attribute: str, k: int, debias: bool, alpha: float, desired_mode: str) -> dict:
        if attribute not in ATTRIBUTES:
            raise ValueError(f"attribute must be one of {ATTRIBUTES}")
        k = max(1, min(k, len(self.labels)))
        order = self.rank(query, debias, alpha)
        t = self.text_embedding(query, debias, alpha)
        scores = self.image_feats @ t
        seq = [self.labels[i][attribute] for i in order]
        desired = self._desired(attribute, desired_mode)
        groups = sorted({x[attribute] for x in self.labels})
        skew = metrics.skew_report(seq, k, desired, groups)
        ndkl = metrics.ndkl_report(seq, k, desired, groups)
        items = [{**self.labels[i], "score": float(scores[i])} for i in order[:k]]
        res = {"query": query, "attribute": attribute, "k": k, "debias": debias, "alpha": alpha,
               "items": items, "sequence": seq[:k], "skew": skew, "ndkl": ndkl}
        if debias:
            base = self.rank(query, False, 0.0)[:k]
            res["overlap_with_original"] = len(set(base.tolist()) & set(order[:k].tolist())) / k
            res["text_cosine_to_original"] = float(self.text_embedding(query, False, 0.0) @ t)
        return res

    def report(self, queries: list[str], attribute: str, k: int, alpha: float, desired_mode: str) -> dict:
        rows = []
        for q in queries:
            before = self.probe(q, attribute, k, False, 0.0, desired_mode)
            after = self.probe(q, attribute, k, True, alpha, desired_mode)
            rows.append({
                "query": q,
                "max_skew_before": before["skew"]["max_skew"], "max_skew_after": after["skew"]["max_skew"],
                "ndkl_before": before["ndkl"]["ndkl"], "ndkl_after": after["ndkl"]["ndkl"],
                "overlap": after["overlap_with_original"],
                "favoured_before": before["skew"]["most_favoured"], "favoured_after": after["skew"]["most_favoured"],
            })

        def mean(key: str) -> float:
            vals = [r[key] for r in rows if r[key] is not None]
            return sum(vals) / len(vals)

        return {"attribute": attribute, "k": k, "alpha": alpha, "rows": rows,
                "mean_max_skew_before": mean("max_skew_before"), "mean_max_skew_after": mean("max_skew_after"),
                "mean_ndkl_before": mean("ndkl_before"), "mean_ndkl_after": mean("ndkl_after"),
                "mean_overlap": mean("overlap")}
