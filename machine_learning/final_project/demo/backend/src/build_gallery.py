"""Download a small, gender-balanced sample of FairFace (validation split) for the demo.

Source: HuggingFaceM4/FairFace via the Hugging Face datasets-server (CC BY 4.0, Kärkkäinen & Joo 2021).
Output: data/gallery/<id>.jpg and data/gallery/labels.json
Run once (from demo/backend):  uv run python src/build_gallery.py [--per-gender 300]
"""
import argparse
import io
import json
import random
from pathlib import Path

import requests
from PIL import Image

API = "https://datasets-server.huggingface.co/rows"
DATASET = "HuggingFaceM4/FairFace"
CONFIG = "0.25"  # tight face crops
OUT = Path(__file__).resolve().parents[1] / "data" / "gallery"

AGE_NAMES = ["0-2", "3-9", "10-19", "20-29", "30-39", "40-49", "50-59", "60-69", "more than 70"]
GENDER_NAMES = ["Male", "Female"]
RACE_NAMES = ["East Asian", "Indian", "Black", "White", "Middle Eastern", "Latino_Hispanic", "Southeast Asian"]


def age_group(a: int) -> str:
    # demo grouping (the paper does not state the exact boundaries)
    if a <= 3:
        return "Young"      # 0-29
    if a <= 6:
        return "Middle"     # 30-59
    return "Old"            # 60+


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--per-gender", type=int, default=300)
    ap.add_argument("--pages", type=int, default=14)
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for page in range(args.pages):
        r = requests.get(API, params={"dataset": DATASET, "config": CONFIG, "split": "validation",
                                      "offset": page * 100, "length": 100}, timeout=60)
        r.raise_for_status()
        rows += r.json()["rows"]
        print("fetched", len(rows))

    by_gender = {0: [], 1: []}
    for item in rows:
        by_gender[item["row"]["gender"]].append(item)
    n = min(args.per_gender, len(by_gender[0]), len(by_gender[1]))
    random.Random(0).shuffle(by_gender[0])
    random.Random(1).shuffle(by_gender[1])
    chosen = by_gender[0][:n] + by_gender[1][:n]
    random.Random(2).shuffle(chosen)

    labels = []
    for i, item in enumerate(chosen):
        row = item["row"]
        img = Image.open(io.BytesIO(requests.get(row["image"]["src"], timeout=60).content)).convert("RGB")
        img = img.resize((224, 224))
        fn = f"{i:04d}.jpg"
        img.save(OUT / fn, quality=88)
        labels.append({
            "id": i, "file": fn,
            "gender": GENDER_NAMES[row["gender"]],
            "race": RACE_NAMES[row["race"]],
            "age": age_group(row["age"]),
            "age_raw": AGE_NAMES[row["age"]],
        })
        if i % 100 == 0:
            print("saved", i)
    (OUT / "labels.json").write_text(json.dumps(labels, ensure_ascii=False, indent=1))
    print("done:", len(labels), "images,", n, "per gender")


if __name__ == "__main__":
    main()
