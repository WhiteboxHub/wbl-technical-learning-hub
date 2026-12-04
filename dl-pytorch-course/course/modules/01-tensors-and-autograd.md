# Module 1 — Tensors & Autograd

Teach-skill content file. Format is described in `.claude/skills/teach-dl-class/SKILL.md`.
Stack: `lab` container (`scripts/setup.sh` must be READY).
Time: about 75–90 minutes with demos and questions.

## Objectives
By the end, candidates can create and reshape PyTorch tensors, use broadcasting, explain `requires_grad`, and compute gradients with `.backward()`.

## Stack requirements
`scripts/setup.sh` READY (`lab` container running).

---

### Beat 1.1 — What is a Tensor? (Scalars, Vectors, Matrices, Batches)
- **Visual:** NEW slide: "From numbers to N-D tensors (0D scalar → 4D image batch)"
- **Say:**
  - A tensor is a multi-dimensional array with a **shape**, **dtype**, and **device** (`cpu` or `cuda`).
  - 0D = scalar (loss), 1D = vector (one feature row), 2D = matrix (batch of tabular rows `(B, F)`), 4D = image batch `(B, C, H, W)`.
  - PyTorch defaults to `float32` for neural networks (unlike Python/NumPy `float64`).
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  s = torch.tensor(3.14)
  v = torch.tensor([12.0, 3.0, 1.0])
  m = torch.randn(4, 3)
  print('scalar:', s.shape, s.dtype)
  print('vector:', v.shape, v.dtype)
  print('matrix:', m.shape, m.dtype)
  "
  ```
  **Point out:** `.shape` tells you the dimensions; `.dtype` is `torch.float32`.
- **Ask:**
  - Q: What shape would a batch of 32 grayscale 28×28 images have in PyTorch? — A: `(32, 1, 28, 28)` — `(Batch, Channels, Height, Width)`.
  - Q: Why does deep learning prefer `float32` over `float64`? — A: Half the memory and much faster matrix math on GPUs/CPUs, with plenty of precision for gradients.
- **Done when:** candidates can state the shape of a tabular batch vs an image batch.

### Beat 1.2 — Reshaping & Broadcasting
- **Visual:** NEW slide: "reshape / view / unsqueeze + broadcasting rules"
- **Say:**
  - Models are strict about shapes: a single sample `(3,)` often needs `.unsqueeze(0)` to become a batch of 1 `(1, 3)`.
  - Broadcasting lets PyTorch add a bias vector `(3,)` to a batch `(4, 3)` without copying memory: dimensions align from the right, and size-1 (or missing) dims stretch.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  x = torch.ones(4, 3)
  b = torch.tensor([10.0, 20.0, 30.0])
  print('x + b shape:', (x + b).shape)
  print('row 0:', (x + b)[0])
  single = torch.tensor([12.0, 3.0, 1.0])
  print('single:', single.shape, '-> unsqueeze(0):', single.unsqueeze(0).shape)
  "
  ```
  **Point out:** `(4, 3) + (3,)` works seamlessly; `unsqueeze(0)` turns one ShopSense order into a batch of size 1.
- **Ask:**
  - Q: Can you add shape `(4, 3)` and shape `(4,)` directly? — A: No! Aligning from the right compares `3` vs `4`, which don't match. You need `(4, 1)`.
  - Q: What does `squeeze(0)` do? — A: Removes dimension 0 if its size is 1.
- **Done when:** candidates can predict whether two shapes broadcast.

### Beat 1.3 — Autograd: Automatic Differentiation
- **Visual:** NEW slide: "Computation graph: forward pass builds it, `.backward()` walks it in reverse"
- **Say:**
  - Setting `requires_grad=True` tells PyTorch to record operations in a dynamic computation graph.
  - Calling `loss.backward()` computes $\frac{\partial \text{loss}}{\partial w}$ via the chain rule and stores it in `w.grad`.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  w = torch.tensor(2.0, requires_grad=True)
  x = torch.tensor(3.0)
  y_hat = w * x
  loss = (y_hat - 10.0) ** 2
  loss.backward()
  print('loss:', loss.item(), 'w.grad:', w.grad.item())
  "
  ```
  **Point out:** `y_hat = 6`, `loss = (6 - 10)^2 = 16`. The derivative `2*(6-10)*3 = -24`, which matches `w.grad`!
- **Ask:**
  - Q: What does the negative sign in `w.grad = -24` tell us? — A: Increasing `w` decreases `loss`, so gradient descent (`w - lr * grad`) will increase `w`.
  - Q: Where is the gradient stored after `loss.backward()`? — A: In `w.grad`.
- **Done when:** candidates can trace a 2-step scalar computation graph.

### Beat 1.4 — Gradient Accumulation & `torch.no_grad()`
- **Visual:** NEW slide: "Why we zero gradients and wrap updates in `torch.no_grad()`"
- **Say:**
  - PyTorch **accumulates** (adds) `.grad` on every `.backward()` call — useful for large-batch accumulation, but a classic bug if you forget to zero it.
  - Weight updates and inference should run inside `with torch.no_grad():` so PyTorch doesn't build a graph or waste memory.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  w = torch.tensor(2.0, requires_grad=True)
  for step in range(3):
      loss = (w * 3.0 - 10.0) ** 2
      loss.backward()
      print(f'step {step}: grad={w.grad.item():.2f}')
      with torch.no_grad():
          w -= 0.02 * w.grad
      w.grad.zero_()
  print('updated w:', round(w.item(), 4))
  "
  ```
  **Point out:** `w` moves toward `10/3 = 3.333`, and `w.grad.zero_()` prevents old gradients from piling up.
- **Ask:**
  - Q: What happens if you forget `w.grad.zero_()`? — A: Gradients from previous steps add onto the new gradient, causing unstable updates.
  - Q: Why wrap `w -= lr * w.grad` in `torch.no_grad()`? — A: Updating weights is not part of the model's forward computation graph.
- **Done when:** candidates can explain `zero_()` and `no_grad()`.

---

## Exercise (15 minutes)
Inside the `lab` container (`docker compose exec -T lab python -c "..."`):
1. Create tensor `x` of shape `(4, 3)` filled with `1.0` and `b = torch.tensor([10.0, 20.0, 30.0])`. Add them and print shape + values.
2. Set `w = torch.tensor(3.0, requires_grad=True)` and `x = torch.tensor(4.0)`. Compute `loss = (w * x - 20.0) ** 2`, call `loss.backward()`, and print `w.grad`.
3. Verify `d(loss)/dw` by hand.
4. Perform one manual gradient-descent step (`lr = 0.01`) inside `torch.no_grad()` and verify the new loss decreased.

## Done-check
1. Read a tensor's `.shape` and `.dtype`.
2. Predict broadcasting compatibility.
3. Explain what `.backward()` and `.grad` do.
4. Explain why `zero_()` and `torch.no_grad()` are required.

## Clean-up
None needed (`scripts/setup.sh --reset` if desired).

