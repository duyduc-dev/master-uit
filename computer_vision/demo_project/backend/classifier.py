"""Dog / cat / bird prediction with the authors' RepViT-M0.9.

If models/repvit_m0_9_3class.pt (made by ../training/train.py) exists, that 3-class model is
used. Otherwise the authors' ImageNet-1K (1000 class) checkpoint is used, and the score of
each group (bird, cat, dog and the extra demo groups) is the sum of the probabilities of the
matching ImageNet classes. The extra groups have not been evaluated.
"""
import threading
import time
from pathlib import Path
from urllib.request import urlretrieve

import torch
from PIL import Image
from torchvision import transforms
from torchvision.models import ResNet50_Weights

from repvit import repvit_m0_9, replace_batchnorm

WEIGHTS_URL = ("https://github.com/THU-MIG/RepViT/releases/download/v1.0/"
               "repvit_m0_9_distill_300e.pth")
BACKEND = Path(__file__).resolve().parent
# the authors' weights, in the folder their README uses
PRETRAINED = BACKEND.parent / "RepViT" / "pretrain" / "repvit_m0_9_distill_300e.pth"
TRAINED = BACKEND / "models" / "repvit_m0_9_3class.pt"  # your own model, optional

CLASSES = ["bird", "cat", "dog"]  # outputs of the trained 3-class model
# ImageNet-1K class indices; no index may be in two groups
GROUPS = {
    "bird": [*range(9, 25), *range(80, 101), *range(127, 147)],  # without cock and hen
    "cat": list(range(281, 286)),   # domestic cats
    "dog": list(range(151, 269)),   # dog breeds
    "chicken": [7, 8],              # cock, hen
    "fish": [*range(0, 7), *range(389, 398)],
    "pig": [341, 342, 343],         # hog, wild boar, warthog
    "vehicle": [404, 407, 408, 436, 444, 466, 468, 472, 510, 511, 547, 554, 555, 565, 569, 573,
                575, 576, 586, 603, 609, 612, 625, 627, 628, 654, 656, 661, 665, 670, 671, 675,
                705, 717, 734, 751, 757, 779, 780, 803, 814, 817, 820, 829, 847, 864, 866, 867,
                870, 871, 874, 880, 895, 914],
}
THRESHOLD = 0.5  # below this score the answer is "not sure"
TOP = 20  # how many of the best classes are listed
# names of the 1000 ImageNet-1K classes, in the order of the model outputs (nothing is downloaded)
IMAGENET_NAMES = ResNet50_Weights.IMAGENET1K_V1.meta["categories"]

NORMALIZE = [transforms.ToTensor(),
             transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))]
BICUBIC = transforms.InterpolationMode.BICUBIC
# Same evaluation preprocessing as the authors' data/datasets.py
IMAGENET_PREPROCESS = transforms.Compose(
    [transforms.Resize(256, interpolation=BICUBIC), transforms.CenterCrop(224), *NORMALIZE])
# The 3-class model learned from 32x32 CIFAR-10 images, so give it the same kind of input
TRAINED_PREPROCESS = transforms.Compose(
    [transforms.Resize(32), transforms.CenterCrop(32), transforms.Resize((224, 224)), *NORMALIZE])


def download_weights() -> Path:
    if not PRETRAINED.exists():
        PRETRAINED.parent.mkdir(exist_ok=True)
        partial = PRETRAINED.with_suffix(".part")
        print(f"Downloading {WEIGHTS_URL}")
        urlretrieve(WEIGHTS_URL, partial)
        partial.rename(PRETRAINED)
    return PRETRAINED


def pick_device() -> torch.device:
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def load_model(fuse: bool = True, trained: bool = False) -> torch.nn.Module:
    if trained:
        model = repvit_m0_9(num_classes=len(CLASSES), distillation=False)
        path = TRAINED
    else:
        model = repvit_m0_9(num_classes=1000, distillation=True)
        path = download_weights()
    # weights_only=True: do not run arbitrary code stored in a checkpoint file
    checkpoint = torch.load(path, map_location="cpu", weights_only=True)
    model.load_state_dict(checkpoint["model"])
    model.eval()
    if fuse:  # merge branches and batch norm layers for faster inference
        replace_batchnorm(model)
        model.eval()
    return model


class Classifier:
    def __init__(self):
        self.trained = TRAINED.exists()
        self.name = ("RepViT-M0.9 (trained on CIFAR-10 bird, cat, dog)" if self.trained
                     else "RepViT-M0.9 (ImageNet-1K pretrained, distilled, 300 epochs)")
        self.preprocess = TRAINED_PREPROCESS if self.trained else IMAGENET_PREPROCESS
        self.device = pick_device()
        self.model = load_model(trained=self.trained).to(self.device)
        self.lock = threading.Lock()
        self.predict(Image.new("RGB", (224, 224)))  # warm up, so the first timing is fair

    def group_scores(self, probabilities: torch.Tensor) -> dict:
        if self.trained:  # the model only knows the 3 classes
            return {**dict(zip(CLASSES, probabilities.tolist())), "other": 0.0}
        scores = {name: float(probabilities[ids].sum()) for name, ids in GROUPS.items()}
        scores["other"] = max(0.0, 1.0 - sum(scores.values()))
        return scores

    @staticmethod
    def decide(scores: dict) -> str:
        best = max((name for name in scores if name != "other"), key=scores.get)
        return best if scores[best] >= THRESHOLD else "not sure"

    @torch.inference_mode()
    def predict(self, image: Image.Image) -> dict:
        batch = self.preprocess(image.convert("RGB")).unsqueeze(0)
        with self.lock:
            start = time.perf_counter()
            probabilities = self.model(batch.to(self.device)).softmax(dim=1)[0].cpu()
            milliseconds = (time.perf_counter() - start) * 1000
        scores = self.group_scores(probabilities)
        names = CLASSES if self.trained else IMAGENET_NAMES
        values, indices = probabilities.topk(min(TOP, len(names)))
        top = [{"index": i, "name": names[i], "score": v} for v, i in zip(values.tolist(), indices.tolist())]
        return {
            "label": self.decide(scores),
            "scores": scores,
            "top": top,
            "milliseconds": round(milliseconds, 2),
            "device": self.device.type,
            "model": self.name,
        }
