"""Convert the demo's RepViT-M0.9 (ImageNet-1K, reparameterized) to TensorFlow Lite for the app.

    cd demo_project/app
    sh scripts/export_model.sh

Writes assets/model/repvit_m0_9.tflite (the model) and assets/model/classes.json (class names,
groups and thresholds, taken from ../backend/classifier.py so the app and the web demo agree).

The model takes one image as float32 [1, 224, 224, 3] with values 0 to 1 and returns 1000
probabilities: the normalization and the softmax are inside it. It ends with a check against
PyTorch on a few random inputs and, if present, a few ImageNet validation images.
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch
import litert_torch
from PIL import Image
from torchvision import transforms

APP = Path(__file__).resolve().parents[1]
BACKEND = APP.parent / "backend"
sys.path.insert(0, str(BACKEND))
import classifier  # noqa: E402  (the web demo's code)

OUT = APP / "assets" / "model"
IMAGES = APP.parent / "training" / "data" / "imagenet_hf" / "data" / "images"


class AppModel(torch.nn.Module):
    def __init__(self, model):
        super().__init__()
        self.model = model
        self.register_buffer("mean", torch.tensor((0.485, 0.456, 0.406)).view(1, 3, 1, 1))
        self.register_buffer("std", torch.tensor((0.229, 0.224, 0.225)).view(1, 3, 1, 1))

    def forward(self, image):
        x = (image.permute(0, 3, 1, 2) - self.mean) / self.std
        return self.model(x).softmax(dim=1)


def samples():
    torch.manual_seed(0)
    for i in range(3):
        yield f"random {i}", torch.rand(1, 224, 224, 3)
    resize = transforms.Compose([transforms.Resize(256, interpolation=transforms.InterpolationMode.BICUBIC),
                                 transforms.CenterCrop(224), transforms.ToTensor()])
    for label in (207, 283, 22, 1, 817):
        files = sorted((IMAGES / f"{label:04d}").glob("*"))
        if files:
            tensor = resize(Image.open(files[0]).convert("RGB"))
            yield f"class {label} image", tensor.permute(1, 2, 0).unsqueeze(0)


def main():
    torch.set_num_threads(4)  # leave the machine usable for other jobs
    model = AppModel(classifier.load_model(trained=False, fuse=True)).eval()
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / "repvit_m0_9.tflite"
    edge = litert_torch.convert(model, (torch.zeros(1, 224, 224, 3),))
    edge.export(str(path))

    (OUT / "classes.json").write_text(json.dumps({
        "model": "RepViT-M0.9 (ImageNet-1K pretrained, distilled, 300 epochs)",
        "threshold": classifier.THRESHOLD,
        "top": classifier.TOP,
        "groups": classifier.GROUPS,
        "names": classifier.IMAGENET_NAMES,
    }, ensure_ascii=False))

    from ai_edge_litert.interpreter import Interpreter
    interpreter = Interpreter(model_path=str(path))
    interpreter.allocate_tensors()
    inputs, outputs = interpreter.get_input_details(), interpreter.get_output_details()
    print("input", inputs[0]["shape"], inputs[0]["dtype"].__name__,
          "| output", outputs[0]["shape"], outputs[0]["dtype"].__name__)
    worst = 0.0
    for name, x in samples():
        with torch.inference_mode():
            expected = model(x)[0].numpy()
        interpreter.set_tensor(inputs[0]["index"], x.numpy().astype(np.float32))
        interpreter.invoke()
        got = interpreter.get_tensor(outputs[0]["index"])[0]
        difference = float(np.abs(got - expected).max())
        worst = max(worst, difference)
        print(f"{name}: top1 pytorch {expected.argmax()} tflite {got.argmax()}  "
              f"p={got.max():.4f}  max difference {difference:.2e}")
        if expected.argmax() != got.argmax():
            raise SystemExit("the converted model disagrees with PyTorch")
    if worst > 1e-3:
        raise SystemExit(f"the probabilities differ by up to {worst:.2e}")
    print(f"ok: {path.name} {path.stat().st_size / 1e6:.1f} MB, largest difference {worst:.2e}")


if __name__ == "__main__":
    main()
