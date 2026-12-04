# Deep Learning, Neural Networks & PyTorch — Course Repo

Running example: **ShopSense** (an e-commerce intelligence system: delivery-time prediction, customer churn classification, 28×28 product-shape vision, and review sentiment).

## Guides
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Instructor Guide](docs/instructor-guide.md) — setup, running a class with the agent, Module 1 plan, troubleshooting
- [Student Guide](docs/student-guide.md) — laptop setup, PyTorch & ShopSense reference, Module 1 cheat sheet and exercise
- [Course Table of Contents](docs/course-toc.md) — 8-module syllabus and lab map

## Start the stack
Requires Docker Desktop running.

```bash
scripts/setup.sh
```

Or directly with Docker Compose:

```bash
docker compose up --build -d
scripts/smoke.sh
```

- Inference & Lab API: http://localhost:8000/docs (Swagger UI)
- Interactive Playground UI: http://localhost:3000
- Health check: http://localhost:8000/health

Run the PyTorch & API test suite:

```bash
docker compose run --rm lab pytest -q
```

Reset checkpoints & fault state to a clean baseline:

```bash
scripts/setup.sh --reset
```

## Endpoints
| Method | Path | Notes |
|---|---|---|
| GET | `/health` | Liveness + loaded model status |
| GET | `/models` | List available trained checkpoints & metrics |
| POST | `/predict/delivery` | Tabular regression (Module 1–3): predict delivery hours |
| POST | `/predict/churn` | Tabular binary classification (Module 2–4): churn probability |
| POST | `/predict/shape` | Vision CNN (Module 5): classify 28×28 grayscale grid (circle / square / cross) |
| POST | `/predict/sentiment` | Sequence GRU (Module 6): classify short product review |
| POST | `/train/demo` | Run a short live training experiment and return loss/accuracy history |

## Layout
```
docker-compose.yml       lab (PyTorch + FastAPI on :8000) + web (:3000)
docker-compose.cpu.yml   override: single-thread CPU cap for performance/batching demos
lab/                     PyTorch package (dl_lab/: data_gen, models, train, diagnostics, server) + tests/
web/                     Interactive browser playground (draw shapes, test predictions, inspect logits)
scripts/                 setup.sh, smoke.sh, train_all.sh, inspect_tensor.py, break.sh, fix.sh
course/modules/          8 beat-by-beat modules (01-tensors-and-autograd.md .. 08-capstone-serving-and-debugging.md)
course/stack-backlog.md  component inventory & verification matrix
.claude/skills/          setup-dl-class, teach-dl-class (instructors); setup-candidate, practice-dl (candidates)
docs/                    quick start, TOC, instructor & student guides
```

