# Module 2 — Perceptrons & MLPs (`nn.Module`)

Teach-skill content file. Stack: `lab` container + `web` playground (`:3000`).
Time: about 75–90 minutes.

## Objectives
By the end, candidates can explain perceptrons, activation functions (ReLU, Sigmoid, GELU), build a multi-layer perceptron with `nn.Module`, and distinguish logits from probabilities.

## Stack requirements
`scripts/setup.sh` READY.

---

### Beat 2.1 — From Single Neuron to `nn.Linear`
- **Visual:** NEW slide: "Linear neuron $y = Wx + b$ and `nn.Linear(in_features, out_features)`"
- **Say:**
  - A single neuron computes a weighted sum plus bias: $z = w \cdot x + b$.
  - `nn.Linear(3, 1)` holds a weight matrix of shape `(1, 3)` and bias `(1,)` with `requires_grad=True` automatically.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  from dl_lab.models import LinearRegressionNet
  m = LinearRegressionNet(in_features=3)
  x = torch.tensor([[12.0, 3.0, 1.0]])
  print('weights:', m.linear.weight.shape, 'bias:', m.linear.bias.shape)
  print('output:', m(x))
  "
  ```
  **Point out:** Calling `m(x)` runs `m.forward(x)` plus PyTorch hooks.
- **Ask:**
  - Q: Why do we call `model(x)` instead of `model.forward(x)`? — A: `model(x)` invokes `__call__`, which runs registered forward/backward hooks properly.
  - Q: How many parameters does `nn.Linear(4, 16)` have? — A: $4 \times 16 + 16 = 80$ (weights + biases).
- **Done when:** candidates can compute parameter counts for `nn.Linear`.

### Beat 2.2 — Why Activation Functions? (Linearity Collapse)
- **Visual:** NEW slide: "Without non-linearity, 100 linear layers collapse into 1 linear layer"
- **Say:**
  - Stacking `Linear -> Linear` is still just a single linear transformation ($W_2(W_1 x) = (W_2 W_1) x$).
  - Non-linearities like **ReLU** ($\max(0, x)$), **Sigmoid** (0..1), and **GELU** let networks bend decision boundaries.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch, torch.nn as nn
  x = torch.tensor([-2.0, -0.5, 0.0, 1.5])
  print('ReLU   :', nn.ReLU()(x).tolist())
  print('Sigmoid:', [round(v, 3) for v in nn.Sigmoid()(x).tolist()])
  print('GELU   :', [round(v, 3) for v in nn.GELU()(x).tolist()])
  "
  ```
  **Point out:** ReLU zeroes negatives and keeps positives linear; Sigmoid squashes any real number into `(0, 1)`.
- **Ask:**
  - Q: What happens if you build a 5-layer MLP with no activation functions? — A: It has no more expressive power than a single `nn.Linear` layer.
  - Q: Why is ReLU popular in hidden layers over Sigmoid? — A: ReLU doesn't saturate for positive inputs, avoiding vanishing gradients.
- **Done when:** candidates can explain why non-linearity is essential.

### Beat 2.3 — Building `ChurnMLP` with `nn.Module`
- **Visual:** NEW slide: "Anatomy of `nn.Module`: `__init__` defines layers, `forward` connects them"
- **Say:**
  - Every PyTorch model subclasses `nn.Module`.
  - `nn.Sequential` chains layers cleanly when data flows straight through.
- **Demo (run: agent):**
  ```bash
  docker compose exec -T lab python -c "
  import torch
  from dl_lab.models import ChurnMLP
  from dl_lab.diagnostics import count_parameters
  model = ChurnMLP(in_features=4, hidden=16)
  print(model)
  print('Total params:', count_parameters(model))
  "
  ```
  **Point out:** Each layer's output features must match the next layer's input features (`4 -> 16 -> 16 -> 1`).
- **Ask:**
  - Q: What happens if the second `Linear` layer expects 32 inputs instead of 16? — A: RuntimeError: `mat1 and mat2 shapes cannot be multiplied`.
- **Done when:** candidates can read an `nn.Module` printout and trace dimensions.

### Beat 2.4 — Logits vs Probabilities (Interactive Playground)
- **Visual:** Browser at `http://localhost:3000` (Card 2: Customer Churn)
- **Say:**
  - Our `ChurnMLP` outputs a raw **logit** (unbounded real number, e.g. `-1.8` or `+2.4`), not a probability.
  - We apply `torch.sigmoid(logit)` for binary probability, or `torch.softmax(logits, dim=-1)` for multi-class.
- **Demo (run: instructor):**
  1. Open `http://localhost:3000`.
  2. In **2. Customer Churn**, test `days=75, tickets=4, spend=30, sessions=1`, then `days=5, tickets=0, spend=200, sessions=12`.
  **Point out:** Both `logit` and `churn_probability` are returned; logit `0.0` corresponds to probability `0.5`.
- **Ask:**
  - Q: Why do PyTorch models usually return raw logits instead of probabilities? — A: Loss functions like `BCEWithLogitsLoss` and `CrossEntropyLoss` combine sigmoid/softmax + log in one numerically stable step.
- **Done when:** candidates can convert a logit to probability conceptually.

---

## Exercise (15 minutes)
1. Write a custom `nn.Module` with 2 hidden layers (`4 -> 32 -> 16 -> 1`) using `nn.GELU()` activations, and pass a random batch of shape `(8, 4)` through it.
2. Print the total number of parameters and verify the output shape is `(8, 1)`.
3. Apply `torch.sigmoid` to convert the output logits into probabilities.

## Done-check
1. Explain why linear layers alone cannot learn XOR or curved boundaries.
2. Write `__init__` and `forward` for a small `nn.Module`.
3. Explain the difference between logits and probabilities.

## Clean-up
None needed.

