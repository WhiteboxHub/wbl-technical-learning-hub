# Stack backlog

**Status: every component is built and verified.** Modules 1–8 demos all run on the current stack.

| ID | Component | Needed by | What is built |
|---|---|---|---|
| **DATA** | Deterministic ShopSense datasets | M1–M7 | `lab/dl_lab/data_gen.py`: synthetic delivery-time regression, customer churn classification, 28×28 product shapes (circle/square/cross), and tokenized review sentiment. Zero internet dependency. |
| **MODELS** | PyTorch architectures | M1–M7 | `lab/dl_lab/models.py`: `LinearRegressionNet`, `ChurnMLP`, `ShapeCNN`, `ReviewGRU`, `TransferShapeHead`. |
| **TRAIN** | Training & checkpoint runner | M3–M7 | `lab/dl_lab/train.py`: clean PyTorch training loops, history tracking, `state_dict` saving/loading to `/app/artifacts`. |
| **DIAG** | Diagnostics toolkit | M4, M8 | `lab/dl_lab/diagnostics.py`: gradient norm inspector, dead-ReLU detector, shape tracer, loss-curve health check. |
| **API** | FastAPI inference & lab server | M1–M8 | `lab/dl_lab/server.py`: `/health`, `/models`, `/predict/delivery`, `/predict/churn`, `/predict/shape`, `/predict/sentiment`, `/train/demo`. |
| **WEB** | Interactive Playground UI | M2, M5, M6, M8 | `web/index.html`: draw/pick 28×28 shapes, test churn & sentiment inputs, view softmax probabilities & latency. |
| **TESTS** | pytest suite | M3, M8 | `lab/tests/`: unit & integration tests for tensors/autograd, models/training, and FastAPI endpoints. |
| **FAULTS** | Capstone fault injector | M8 | `scripts/break.sh <fault>` & `scripts/fix.sh`: `lr-explosion`, `vanishing-grad`, `data-leakage`, `missing-eval`, `shape-mismatch`, `stale-checkpoint`. |

