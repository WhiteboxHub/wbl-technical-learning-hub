# Module 5 — CNNs & Computer Vision

Teach-skill content file. Stack: `lab` container + `web` playground (`:3000`).
Time: about 75–90 minutes.

## Objectives
By the end, candidates can explain why MLPs struggle on images, describe `Conv2d` (kernels, stride, padding) and `MaxPool2d`, trace feature-map shapes through `ShapeCNN`, and classify drawn shapes live.

## Stack requirements
`scripts/setup.sh` READY.

---

### Beat 5.1 — Why Convolutions Beat MLPs on Images
- **Visual:** NEW slide: "Flattening a 224×224 RGB image = 150,528 inputs; a 3×3 filter reuses 9 weights everywhere"
- **Say:**
  - Flattening destroys spatial neighborhood structure and explodes parameter counts.
  - A **convolution** slides a small shared kernel (e.g. `3×3`) across the image, detecting local edges/corners regardless of position (**translation equivariance**).
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  from dl_lab.models import ShapeCNN
  from dl_lab.diagnostics import count_parameters
  import torch.nn as nn
  cnn = ShapeCNN()
  mlp_equiv = nn.Linear(28*28, 128)
  print('ShapeCNN conv1 params:', count_parameters(cnn.features[0]))
  print('Flat Linear(784,128):', count_parameters(mlp_equiv))
  "
  ```
  **Point out:** `Conv2d(1, 16, 3)` uses only 160 parameters to scan the entire 28×28 image!
- **Ask:**
  - Q: Why does `Conv2d` need far fewer parameters than `Linear` on images? — A: Weight sharing: the same small kernel slides across every spatial location.
- **Done when:** candidates can explain weight sharing and spatial locality.

### Beat 5.2 — Tracing Tensor Shapes Through `ShapeCNN`
- **Visual:** NEW slide: "`(B, 1, 28, 28)` → `Conv(3, pad=1)` → `MaxPool(2)` → `(B, 32, 7, 7)` → `Flatten`"
- **Say:**
  - PyTorch image format is `(B, C, H, W)` (channels first).
  - `kernel_size=3, padding=1` preserves `H` and `W`; `MaxPool2d(2)` halves `H` and `W`.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  from dl_lab.models import ShapeCNN
  from dl_lab.diagnostics import trace_shapes
  for row in trace_shapes(ShapeCNN(), torch.randn(1, 1, 28, 28)):
      print(f\"{row['layer']:12s} {row['type']:10s} -> {row['output_shape']}\")
  "
  ```
  **Point out:** `features.0` keeps `(1, 16, 28, 28)`, `features.2` halves to `(1, 16, 14, 14)`, `features.5` halves to `(1, 32, 7, 7)`, and `Flatten` produces `(1, 1568)`.
- **Ask:**
  - Q: If input is `(1, 1, 28, 28)` and we forget `padding=1` on a `3×3` conv, what is the output H×W? — A: `26×26` (`28 - 3 + 1`).
- **Done when:** candidates can trace `(B, C, H, W)` through conv + pool layers.

### Beat 5.3 — Live Shape Classification in the Playground
- **Visual:** Browser at `http://localhost:3000` (Card 1: Shape Vision)
- **Say:**
  - Our `ShapeCNN` was trained on synthetic 28×28 circles, squares, and crosses. Let's draw our own and inspect the softmax probabilities.
- **Demo (run: instructor):**
  1. Open `http://localhost:3000`.
  2. Click **Circle**, **Square**, **Cross** presets and click **Classify Shape**, then draw a freehand shape on the canvas and classify it.
  **Point out:** Softmax outputs sum to `1.0`; messy hand-drawn shapes show lower confidence spread across classes.
- **Ask:**
  - Q: What happens if you draw a shape much smaller or in the corner? — A: Convolutions are translation-equivariant, so shifting works well, though extreme size changes depend on training augmentation.
- **Done when:** candidates have tested live CNN inference.

---

## Exercise (15 minutes)
1. Use `trace_shapes(ShapeCNN(), torch.randn(4, 1, 28, 28))` and verify every shape.
2. Create a `ShapeCNN` variant with a third `Conv2d(32, 64, 3, padding=1) + MaxPool2d(2)` block. Calculate the new `Flatten` size before running it, then verify with `trace_shapes`.

## Done-check
1. Explain `(B, C, H, W)` ordering.
2. Compute output dimensions after `Conv2d(padding=1)` and `MaxPool2d(2)`.
3. Explain why weight sharing scales to large images.

## Clean-up
None needed.

