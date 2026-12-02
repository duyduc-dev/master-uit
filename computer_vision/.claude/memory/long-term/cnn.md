# Convolutional neural networks

Source: `Classification - CNN`.

## Layers

- Convolution: filters (learned from data) slide over the input and make feature maps. Slide example first outputs: 51, 66.
- Stride: step size. Padding: valid (none), same (output ⌈I/S⌉), full (up to F−1 per side).
- Output side: `O = (I − F + Pstart + Pend)/S + 1`.
- A filter on I×I×C has size F×F×C; channel results are summed plus bias. K filters give O×O×K.
- Activation (ReLU, Sigmoid, Tanh) adds non-linearity.
- Pooling (max, average): downsampling, spatial invariance.
- Flatten → fully connected → softmax `pi = e^xi / Σj e^xj` (logits −0.1, 3.8, 1.1, −0.3 → 3.8 gets 0.91).

## Parameter count

| Layer | Output | Parameters |
|---|---|---|
| CONV | O×O×K | (F·F·C + 1)·K |
| POOL | O×O×C | 0 |
| FC | Nout | (Nin + 1)·Nout |

## LeNet-5 on MNIST (Keras)

Conv2D(6,5×5,relu,same,input 28×28×1) → MaxPool 2 → Conv2D(16,5×5,relu) → MaxPool 2 → Flatten → Dense 120 → Dense 84 → Dense 10 softmax. Second conv: (5·5·6+1)·16 = 2416.

- Data: 10% of train for validation (54,000 train), reshape, divide by 255, `to_categorical`.
- Compile: Adam (or SGD), categorical cross-entropy, accuracy. Train: 10 epochs, batch 64 (≈844 steps).
- Evaluate: loss/accuracy curves, `model.evaluate`, `classification_report`; slide result ≈0.99.

## Transfer learning

Reuse an architecture or its pretrained weights. VGG16: 13 conv + 3 FC.
`VGG16(weights='imagenet', include_top=False)` → freeze layers → Flatten → Dense 1024 → Dense 256 → Dense num_classes softmax; Adam, 20 epochs, batch 32.
