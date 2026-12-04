# Module 4 — Regularization & Generalization

Teach-skill content file. Stack: `lab` container (`scripts/setup.sh` READY).
Time: about 75–90 minutes.

## Objectives
By the end, candidates can split data properly, diagnose underfitting vs overfitting, use `Dataset`/`DataLoader`, and apply Dropout, BatchNorm, and weight decay.

## Stack requirements
`scripts/setup.sh` READY.

---

### Beat 4.1 — Train / Validation / Test Splits & Overfitting
- **Visual:** NEW slide: "Training loss drops, validation loss rises = memorizing noise"
- **Say:**
  - Training accuracy tells you how well the model memorized; **validation** accuracy tells you how well it generalizes to unseen data.
  - **Underfitting**: high train loss, high val loss. **Overfitting**: low train loss, high val loss.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch, torch.nn as nn
  torch.manual_seed(0)
  X_tr, y_tr = torch.randn(20, 10), torch.randint(0, 2, (20, 1)).float()
  X_va, y_va = torch.randn(100, 10), torch.randint(0, 2, (100, 1)).float()
  m = nn.Sequential(nn.Linear(10, 64), nn.ReLU(), nn.Linear(64, 1))
  opt = torch.optim.Adam(m.parameters(), lr=0.05)
  for _ in range(80):
      opt.zero_grad(); loss = nn.BCEWithLogitsLoss()(m(X_tr), y_tr); loss.backward(); opt.step()
  with torch.no_grad():
      tr_acc = ((m(X_tr) > 0) == y_tr).float().mean().item()
      va_acc = ((m(X_va) > 0) == y_va).float().mean().item()
  print(f'train acc: {tr_acc:.2f} | val acc: {va_acc:.2f}')
  "
  ```
  **Point out:** 100% training accuracy on random labels, ~50% validation accuracy — pure memorization!
- **Ask:**
  - Q: Why do we keep a separate test set untouched until the very end? — A: Tuning hyperparameters against validation repeatedly leaks information into validation; the test set gives an unbiased final score.
- **Done when:** candidates can distinguish underfitting from overfitting.

### Beat 4.2 — `Dataset` and `DataLoader` (Mini-Batching)
- **Visual:** NEW slide: "`TensorDataset` + `DataLoader(shuffle=True, batch_size=32)`"
- **Say:**
  - Full-batch gradient descent doesn't fit in memory for real datasets. Mini-batches give noisy-but-fast updates.
  - Always `shuffle=True` on the training loader (so batch order doesn't bias updates) and `shuffle=False` on validation/test.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  from torch.utils.data import DataLoader, TensorDataset
  from dl_lab.data_gen import make_churn_dataset
  X, y = make_churn_dataset(100)
  loader = DataLoader(TensorDataset(X, y), batch_size=32, shuffle=True)
  for i, (bx, by) in enumerate(loader):
      print(f'batch {i}: bx={tuple(bx.shape)}, by={tuple(by.shape)}')
  "
  ```
  **Point out:** 100 samples with `batch_size=32` yields 4 batches: 32, 32, 32, and a final batch of 4.
- **Ask:**
  - Q: Why should you shuffle the training `DataLoader` every epoch? — A: Prevents the model from seeing batches in the same fixed sequence and memorizing class/order patterns.
- **Done when:** candidates can configure `DataLoader` for train vs val.

### Beat 4.3 — Dropout, Weight Decay & BatchNorm (`train()` vs `eval()`)
- **Visual:** NEW slide: "Dropout & BatchNorm behave differently in `model.train()` vs `model.eval()`"
- **Say:**
  - **Dropout** randomly zeroes activations during training (`p=0.1..0.5`) so neurons don't co-adapt; disabled in `eval()`.
  - **BatchNorm** normalizes layer activations using batch mean/std during training, and running mean/std during `eval()`.
  - **Weight decay** (L2 penalty) discourages huge weights.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  from dl_lab.models import ChurnMLP
  m = ChurnMLP(dropout=0.5, use_batchnorm=True)
  x = torch.randn(4, 4)
  m.train(); print('train mode 2 calls:', m(x)[0].item(), m(x)[0].item())
  m.eval();  print('eval  mode 2 calls:', m(x)[0].item(), m(x)[0].item())
  "
  ```
  **Point out:** In `train()` mode, Dropout gives different outputs on identical inputs; in `eval()` mode, outputs are deterministic.
- **Ask:**
  - Q: What happens if you call `BatchNorm1d` in `train()` mode with a single sample `(1, 4)`? — A: PyTorch raises a `ValueError` because variance of 1 sample is undefined! That's why `model.eval()` is mandatory for inference.
- **Done when:** candidates remember to toggle `model.train()` and `model.eval()`.

---

## Exercise (15 minutes)
1. Train `ChurnMLP` using `train_churn(dropout=0.3, weight_decay=1e-2)` vs `train_churn(dropout=0.0, weight_decay=0.0)` and compare `val_acc`.
2. Verify that calling `ChurnMLP().eval()` on a single sample `(1, 4)` succeeds, while `ChurnMLP().train()` on `(1, 4)` raises `ValueError`.

## Done-check
1. Diagnose overfitting from train vs val curves.
2. Explain `shuffle=True` in `DataLoader`.
3. Explain why `model.eval()` is critical for Dropout and BatchNorm.

## Clean-up
None needed.

