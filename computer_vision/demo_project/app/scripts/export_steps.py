"""A second model for the app's step view: the same RepViT-M0.9, returning what happens inside.

    cd demo_project/app
    sh scripts/export_model.sh export_steps.py

Input as in export_model.py: float32 [1, 224, 224, 3] with values 0 to 1. One output [1, N], the
parts put after each other: the first 8 channels of the stem and of stages 1 to 4 (channel, row,
column), the 384 pooled features and the 1000 logits. Same layers as backend/steps.py.
"""
import numpy as np
import torch
import litert_torch

from export_model import OUT, classifier, samples

CHANNELS = 8


class StepsModel(torch.nn.Module):
    def __init__(self, model):
        super().__init__()
        self.model = model
        self.register_buffer("mean", torch.tensor((0.485, 0.456, 0.406)).view(1, 3, 1, 1))
        self.register_buffer("std", torch.tensor((0.229, 0.224, 0.225)).view(1, 3, 1, 1))
        # the last block of each stage: the one before the map size changes
        with torch.inference_mode():
            x, sizes = model.features[0](torch.zeros(1, 3, 224, 224)), []
            for block in list(model.features)[1:]:
                x = block(x)
                sizes.append(x.shape[-1])
        self.last = [i + 1 for i, size in enumerate(sizes) if i + 1 == len(sizes) or sizes[i + 1] != size]

    def forward(self, image):
        x = (image.permute(0, 3, 1, 2) - self.mean) / self.std
        parts = []
        for i, block in enumerate(self.model.features):
            x = block(x)
            if i == 0 or i in self.last:
                parts.append(x[:, :CHANNELS].flatten(1))
        pooled = torch.nn.functional.adaptive_avg_pool2d(x, 1).flatten(1)
        return torch.cat([*parts, pooled, self.model.classifier(pooled)], dim=1)


def main():
    torch.set_num_threads(4)
    model = StepsModel(classifier.load_model(trained=False, fuse=True)).eval()
    print("stages end after blocks", model.last)
    path = OUT / "repvit_m0_9_steps.tflite"
    litert_torch.convert(model, (torch.zeros(1, 224, 224, 3),)).export(str(path))

    from ai_edge_litert.interpreter import Interpreter
    interpreter = Interpreter(model_path=str(path))
    interpreter.allocate_tensors()
    inputs, outputs = interpreter.get_input_details(), interpreter.get_output_details()
    print("output", outputs[0]["shape"])
    worst = 0.0
    for name, x in samples():
        with torch.inference_mode():
            expected = model(x)[0].numpy()
        interpreter.set_tensor(inputs[0]["index"], x.numpy().astype(np.float32))
        interpreter.invoke()
        got = interpreter.get_tensor(outputs[0]["index"])[0]
        difference = float(np.abs(got - expected).max())
        worst = max(worst, difference)
        print(f"{name}: top1 {expected[-1000:].argmax()} / {got[-1000:].argmax()}  max difference {difference:.2e}")
        if expected[-1000:].argmax() != got[-1000:].argmax():
            raise SystemExit("the converted model disagrees with PyTorch")
    if worst > 1e-2:
        raise SystemExit(f"the values differ by up to {worst:.2e}")
    print(f"ok: {path.name} {path.stat().st_size / 1e6:.1f} MB, largest difference {worst:.2e}")


if __name__ == "__main__":
    main()
