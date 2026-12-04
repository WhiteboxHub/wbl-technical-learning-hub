# Student Guide

Deep Learning, Neural Networks & PyTorch. You will learn by writing and running real PyTorch tensors, models, and training loops on your own laptop using the **ShopSense** lab system.

## 1. What you will learn
| # | Module | You will be able to… |
|---|---|---|
| 1 | Tensors & Autograd | create/reshape tensors, use broadcasting, compute gradients with `.backward()` |
| 2 | Perceptrons & MLPs | build `nn.Module` networks with `nn.Linear` and activations |
| 3 | Training Loops & Optimization | write the 5-step PyTorch training loop with losses and Adam/SGD |
| 4 | Regularization & Generalization | split data, diagnose overfitting, use Dropout, BatchNorm, and `DataLoader` |
| 5 | CNNs & Computer Vision | build `Conv2d` + pooling networks and trace feature map shapes |
| 6 | Sequences, RNNs & Attention | use `nn.Embedding`, `nn.GRU`, and understand self-attention |
| 7 | Transfer Learning & Checkpointing | freeze/fine-tune layers, save/load `state_dict()`, use `eval()` and `no_grad()` |
| 8 | Capstone: Serving & Debugging | serve a model via FastAPI and diagnose 6 classic deep learning bugs |

## 2. Get your laptop ready (before class)
You need:
- **Docker Desktop** (installed and running): https://www.docker.com/products/docker-desktop/
- **Claude Code** (desktop app or CLI), to run the setup and practice helpers
- A terminal with `curl` (macOS/Linux have it; on Windows use WSL2 or Git Bash)
- A modern browser (Chrome, Edge, or Firefox)

Then:
1. Open the `dl-pytorch-course` folder in Claude Code and start a **new session**.
2. Say **"set up my environment"**. The helper checks Docker, builds the PyTorch lab container, trains baseline models, and runs a smoke test. When it prints **READY**, you are set.
3. Run your first PyTorch command & prediction:
   ```bash
   docker compose exec -T lab python -c "import torch; x = torch.tensor([2.0, 3.0]); print(x * 2)"
   curl -s -X POST http://localhost:8000/predict/delivery -H 'Content-Type: application/json' -d '{"distance_km": 12.0, "items": 3, "is_express": 1}'
   ```
4. Open http://localhost:3000 in your browser for the **ShopSense Playground**, and http://localhost:8000/docs for Swagger UI.

## 3. During class
- Follow along by running `docker compose exec -T lab python -c "..."` or `curl` commands on your machine.
- To reset checkpoints and fault state: `scripts/setup.sh --reset`. To stop everything: `scripts/setup.sh --stop`.

## 4. Module 1 cheat sheet

**Creating tensors**
```python
import torch
a = torch.tensor([[1.0, 2.0], [3.0, 4.0]])  # shape (2, 2), dtype float32
z = torch.zeros(3, 4)                        # shape (3, 4)
r = torch.randn(3, 4)                        # standard normal random
```

**Shape operations**
```python
x = torch.arange(12.0)      # (12,)
x.reshape(3, 4)             # (3, 4)
x.unsqueeze(0)              # (1, 12) — add batch dim
x.unsqueeze(0).squeeze(0)   # (12,)   — remove size-1 dim
```

**Autograd (automatic differentiation)**
```python
w = torch.tensor(2.0, requires_grad=True)
x = torch.tensor(3.0)
y_hat = w * x
loss = (y_hat - 10.0) ** 2   # (6 - 10)^2 = 16
loss.backward()              # d(loss)/dw = 2*(6-10)*3 = -24
print(w.grad)                # tensor(-24.)
```

**The 5-step training loop preview (Module 3)**
```python
optimizer.zero_grad()        # 1. clear old gradients
pred = model(x)              # 2. forward pass
loss = loss_fn(pred, y)      # 3. compute loss
loss.backward()              # 4. backward pass (autograd)
optimizer.step()             # 5. update weights
```

## 5. Exercise: Module 1 (about 15 minutes)
Run inside `docker compose exec -T lab python -c "..."` (or a small script):
1. Create a tensor `x` of shape `(4, 3)` filled with `1.0` and a bias vector `b` of shape `(3,)` equal to `[10.0, 20.0, 30.0]`. Add them using broadcasting and print the shape and values.
2. Given `w = torch.tensor(3.0, requires_grad=True)` and `x = torch.tensor(4.0)`, compute `loss = (w * x - 20.0) ** 2`, call `loss.backward()`, and print `w.grad`.
3. Verify the gradient by hand: what is `d(loss)/dw`?
4. Do one manual gradient-descent step (`lr = 0.01`) inside `with torch.no_grad():` and check if the new loss is smaller.

*Check yourself:* can you (1) read a tensor's `.shape` and `.dtype`, (2) explain broadcasting, (3) trace `.backward()`, (4) explain why `torch.no_grad()` is used during parameter updates?

## 6. Practice after class
In Claude Code, inside `dl-pytorch-course`, say:
- **"quiz me"**: one question at a time, with feedback
- **"help with the exercise"**: hints first, answers last; it checks your code in the `lab` container
- **"check my progress on module 1"**: walks the self-check

