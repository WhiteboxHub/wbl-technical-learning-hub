# Module 3 — Training Loops & Optimization

Teach-skill content file. Stack: `lab` container (`scripts/setup.sh` READY).
Time: about 75–90 minutes.

## Objectives
By the end, candidates can choose the right loss function (MSE, BCEWithLogits, CrossEntropy), compare SGD vs Adam, and write the 5-step PyTorch training loop from scratch.

## Stack requirements
`scripts/setup.sh` READY. (Optional for Beat 3.5: `docker compose -f docker-compose.yml -f docker-compose.cpu.yml up -d` to show CPU throttling.)

---

### Beat 3.1 — Loss Functions: Measuring How Wrong We Are
- **Visual:** NEW slide: "Task → Output → Loss Function cheat sheet"
- **Say:**
  - **Regression** (delivery hours): `nn.MSELoss()` or `nn.L1Loss()`.
  - **Binary classification** (churn): `nn.BCEWithLogitsLoss()` (takes raw logit + float target `0.0`/`1.0`).
  - **Multi-class** (3 shapes): `nn.CrossEntropyLoss()` (takes raw logits `(B, C)` + integer class index `long` `(B,)`).
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch, torch.nn as nn
  logits = torch.tensor([[2.0, 0.5, -1.0]])
  target = torch.tensor([0])
  print('CrossEntropyLoss:', round(nn.CrossEntropyLoss()(logits, target).item(), 4))
  "
  ```
  **Point out:** `target` is class index `0`, not a one-hot vector.
- **Ask:**
  - Q: Which loss do you use for 3-class classification when the model outputs raw logits? — A: `nn.CrossEntropyLoss()`.
  - Q: What dtype must targets have for `CrossEntropyLoss`? — A: `torch.long` (int64) class indices.
- **Done when:** candidates can match regression, binary, and multi-class tasks to their PyTorch loss.

### Beat 3.2 — The 5-Step PyTorch Training Loop
- **Visual:** NEW slide: "The 5 sacred lines: zero_grad → forward → loss → backward → step"
- **Say:**
  - Every PyTorch training loop, from a 10-parameter regressor to an LLM, follows the same 5 steps per batch.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  from dl_lab.train import train_delivery
  res = train_delivery(epochs=30, lr=0.05, save=False)
  print('start loss:', res['losses'][0], 'end loss:', res['losses'][-1], 'MAE:', res['mae'])
  "
  ```
  **Point out:** Loss drops steadily as weights align with the true delivery-time formula.
- **Ask:**
  - Q: Put these in order: `step()`, `loss.backward()`, `zero_grad()`, `model(x)`. — A: `zero_grad()` → `model(x)` → `loss` → `loss.backward()` → `step()`.
- **Done when:** candidates can recite the 5 steps in order.

### Beat 3.3 — Learning Rate: Too Small, Just Right, Too Large
- **Visual:** Playground UI (`http://localhost:3000`, Card 4: Live Training Demo)
- **Say:**
  - Learning rate ($\eta$) scales the step size. Too small = crawls; too large = overshoots and explodes to `NaN`.
- **Demo (run: agent):**
  ```bash
  curl -s -X POST http://localhost:8000/train/demo -H 'Content-Type: application/json' -d '{"task":"delivery","epochs":15,"lr":0.0005}' | python3 -m json.tool | head -12
  curl -s -X POST http://localhost:8000/train/demo -H 'Content-Type: application/json' -d '{"task":"delivery","epochs":15,"lr":5.0}' | python3 -m json.tool | head -12
  ```
  **Point out:** With `lr=0.0005` it barely moves; with `lr=5.0` the loss explodes.
- **Ask:**
  - Q: Your training loss jumps from `12.0` to `4500.0` to `NaN` in 3 epochs. What is your first suspect? — A: Learning rate is too high (or exploding gradients).
- **Done when:** candidates recognize LR symptoms from a loss curve.

### Beat 3.4 — SGD vs Momentum vs Adam / AdamW
- **Visual:** NEW slide: "SGD (raw slope) vs Momentum (rolling ball) vs Adam (adaptive per-weight step)"
- **Say:**
  - Plain SGD uses one global learning rate.
  - **Adam / AdamW** tracks both momentum (1st moment) and adaptive scaling per parameter (2nd moment), making it the default starting optimizer for most tasks.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch, torch.nn as nn
  from dl_lab.data_gen import make_churn_dataset
  from dl_lab.models import ChurnMLP
  X, y = make_churn_dataset(300)
  for name, opt_cls, lr in [('SGD', torch.optim.SGD, 0.05), ('AdamW', torch.optim.AdamW, 0.02)]:
      torch.manual_seed(42)
      m = ChurnMLP(use_batchnorm=False)
      opt = opt_cls(m.parameters(), lr=lr)
      for _ in range(25):
          opt.zero_grad(); loss = nn.BCEWithLogitsLoss()(m(X), y); loss.backward(); opt.step()
      print(name, 'final loss:', round(loss.item(), 4))
  "
  ```
  **Point out:** AdamW converges much faster in 25 steps without manual LR tuning.
- **Ask:**
  - Q: Why is AdamW preferred over plain Adam when using weight decay? — A: AdamW decouples weight decay from the adaptive gradient scaling, regularizing more cleanly.
- **Done when:** candidates know when to pick AdamW vs SGD.

---

## Exercise (15 minutes)
1. Write a standalone 20-line PyTorch training script for `LinearRegressionNet` on `make_delivery_dataset()` using `nn.L1Loss()` and `torch.optim.Adam(lr=0.05)` for 50 epochs.
2. Print the loss every 10 epochs and verify it decreases.
3. Deliberately set `lr=10.0` and observe what happens to the loss.

## Done-check
1. Write the 5-step training loop without notes.
2. Choose the right loss for regression, binary, and multi-class tasks.
3. Diagnose a too-high vs too-low learning rate.

## Clean-up
If you used `docker-compose.cpu.yml`, run `scripts/fix.sh`.

