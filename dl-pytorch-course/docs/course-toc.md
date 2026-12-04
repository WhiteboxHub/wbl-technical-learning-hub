# Deep Learning, Neural Networks & PyTorch — Table of Contents

8 modules, built around one running example: **ShopSense** (e-commerce intelligence: delivery-time regression, customer churn classification, 28×28 product-shape vision, and review sentiment). Environment: Docker Compose (`lab` PyTorch + FastAPI container + `web` playground).

| # | Module | Core PyTorch / DL Concepts | Running ShopSense Task | Est. Time |
|---|---|---|---|---|
| 1 | Tensors & Autograd | `torch.Tensor`, shapes, dtypes, broadcasting, `requires_grad`, `.backward()`, computation graph | Delivery-time formula & gradient of MSE loss | 75–90 min |
| 2 | Perceptrons & MLPs | `nn.Module`, `nn.Linear`, activations (ReLU, Sigmoid, GELU), forward pass, logits vs probabilities | Customer churn MLP (`ChurnMLP`) | 75–90 min |
| 3 | Training Loops & Optimization | Loss functions (MSE, BCEWithLogits, CrossEntropy), SGD, Momentum, Adam/AdamW, `zero_grad()`, `step()`, LR | Training delivery & churn models live | 75–90 min |
| 4 | Regularization & Generalization | Train/val/test split, overfitting vs underfitting, Dropout, BatchNorm/LayerNorm, weight decay, `Dataset` & `DataLoader`, early stopping | Preventing churn overfitting on noisy features | 75–90 min |
| 5 | CNNs & Computer Vision | Convolutions (`nn.Conv2d`), kernels, stride, padding, pooling, feature maps, flattening/GAP | 28×28 product-shape classifier (`ShapeCNN`: circle/square/cross) | 75–90 min |
| 6 | Sequences, RNNs & Attention | Tokenization, `nn.Embedding`, `nn.GRU`/`nn.LSTM`, sequence padding, self-attention intuition | Review sentiment classifier (`ReviewGRU`) | 75–90 min |
| 7 | Transfer Learning & Checkpointing | Pretrained weights, freezing layers (`requires_grad=False`), fine-tuning heads, `state_dict()`, `torch.save`/`load`, `model.eval()` | Adapting `ShapeCNN` backbone to new defect classes | 60–75 min |
| 8 | Capstone: Serving & Debugging | End-to-end inference trace, FastAPI serving (`torch.no_grad()`), 6 injected DL bugs (`break.sh`) | Diagnose & fix broken training/serving runs + mini-project | 90–120 min |

---

## Every module ships with
Teach script · 3–5 candidate questions with answers · hands-on exercise · done-check · clean-up.

