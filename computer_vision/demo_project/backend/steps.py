"""Intermediate results of one prediction, step by step, for the demo page.

The model is run again layer by layer (same forward as RepViT.forward), so the time shown by
/predict is not affected.
"""
import base64
from io import BytesIO

import torch
from PIL import Image
from torchvision import transforms

from classifier import BICUBIC, CLASSES, GROUPS, IMAGENET_NAMES, THRESHOLD, Classifier

MEAN = (0.485, 0.456, 0.406)
STD = (0.229, 0.224, 0.225)
CHANNELS = 8  # feature maps shown per stage
# colours of low to high values (the "viridis" scale)
SCALE = torch.tensor([[68, 1, 84], [59, 82, 139], [33, 145, 140], [94, 201, 98], [253, 231, 37]]) / 255


def data_url(image: Image.Image) -> str:
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


def heatmap(values: torch.Tensor, size: int = 112) -> str:
    """One channel (H x W) as a coloured picture, scaled to its own lowest and highest value."""
    x = (values - values.min()) / (values.max() - values.min()).clamp_min(1e-6) * (len(SCALE) - 1)
    low = x.floor().long().clamp(max=len(SCALE) - 2)
    colours = torch.lerp(SCALE[low], SCALE[low + 1], (x - low).unsqueeze(-1))
    image = Image.fromarray((colours * 255).round().byte().numpy(), "RGB")
    return data_url(image.resize((size, size), Image.NEAREST))


def stage_summary(name: str, output: torch.Tensor, blocks: int) -> dict:
    maps = output[0]
    chosen = range(CHANNELS)  # simply the first ones, not picked by looking at them (as on the slides)
    return {"name": name, "blocks": blocks, "shape": list(maps.shape),
            "maps": [{"channel": c, "image": heatmap(maps[c])} for c in chosen]}


def preprocessing(classifier: Classifier, image: Image.Image, tensor: torch.Tensor) -> dict:
    if classifier.trained:
        first = transforms.CenterCrop(32)(transforms.Resize(32)(image))
        cropped = first.resize((224, 224), Image.BILINEAR)
        first_title, cropped_title = "Thu nhỏ về 32×32", "Phóng lên 224×224"
    else:
        first = transforms.Resize(256, interpolation=BICUBIC)(image)
        cropped = transforms.CenterCrop(224)(first)
        first_title, cropped_title = "Cạnh ngắn về 256", "Cắt giữa 224×224"
    preview = image.copy()
    preview.thumbnail((448, 448))
    pixel = cropped.getpixel((112, 112))
    return {
        "images": [
            {"title": "Ảnh gốc", "size": list(image.size), "image": data_url(preview)},
            {"title": first_title, "size": list(first.size), "image": data_url(first)},
            {"title": cropped_title, "size": list(cropped.size), "image": data_url(cropped)},
        ],
        "channels": [{"name": n, "image": heatmap(tensor[0, i], 168)} for i, n in enumerate("RGB")],
        # the arithmetic of one pixel (the centre), one entry per colour
        "pixel": [{"name": n, "value": pixel[i], "mean": MEAN[i], "std": STD[i],
                   "result": float(tensor[0, i, 112, 112])} for i, n in enumerate("RGB")],
        "shape": list(tensor.shape[1:]),
    }


@torch.inference_mode()
def explain(classifier: Classifier, image: Image.Image) -> dict:
    image = image.convert("RGB")
    tensor = classifier.preprocess(image).unsqueeze(0)
    model = classifier.model
    with classifier.lock:
        x = model.features[0](tensor.to(classifier.device))
        stem = x.cpu()
        # a stage is a run of blocks with the same map size: remember the last output of each size
        stages: dict[int, list] = {}
        for block in list(model.features)[1:]:
            x = block(x)
            entry = stages.setdefault(x.shape[-1], [None, 0])
            entry[0], entry[1] = x, entry[1] + 1
        stages = {size: (output.cpu(), count) for size, (output, count) in stages.items()}
        pooled = torch.nn.functional.adaptive_avg_pool2d(x, 1).flatten(1)
        logits = model.classifier(pooled)[0].cpu()
        pooled = pooled[0].cpu()
    probabilities = logits.softmax(dim=0)

    features = [stage_summary("Stem", stem, 0)]
    features += [stage_summary(f"Stage {number}", output, count)
                 for number, (output, count) in enumerate(stages.values(), start=1)]

    names = CLASSES if classifier.trained else IMAGENET_NAMES
    top = [{"index": i, "name": names[i], "logit": float(logits[i]), "score": float(probabilities[i])}
           for i in probabilities.topk(min(5, len(names))).indices.tolist()]

    scores = classifier.group_scores(probabilities)
    members = {name: [i] for i, name in enumerate(CLASSES)} if classifier.trained else GROUPS
    groups = []
    for name, ids in members.items():
        best = sorted(ids, key=lambda i: float(probabilities[i]), reverse=True)[:3]
        groups.append({"name": name, "classes": len(ids), "score": scores[name],
                       "parts": [{"index": i, "name": names[i], "score": float(probabilities[i])} for i in best]})
    groups.sort(key=lambda g: g["score"], reverse=True)

    return {
        "preprocessing": preprocessing(classifier, image, tensor),
        "features": features,
        "classification": {"pooled": [round(v, 4) for v in pooled.tolist()], "classes": len(names), "top": top},
        "decision": {"groups": groups, "other": scores["other"], "threshold": THRESHOLD,
                     "label": classifier.decide(scores)},
    }
