# Instructor Guide

Deep Learning, Neural Networks & PyTorch, taught with an AI co-pilot (Claude Code) and a shared **ShopSense** PyTorch lab stack.

**In a hurry? See the [Class-day quick start](class-day-quickstart.md).**

**Status:** All 8 modules are scripted and every demo runs on the `lab` container (`dl_lab` package + FastAPI `:8000`) and `web` playground (`:3000`).

---

## 1. How the course works
- **You teach; the agent co-pilots.** It keeps the plan, runs PyTorch scripts and API demos inside the `lab` container, holds the answer key, and tracks progress. You explain the intuition, draw on the board/slides, and guide the room.
- **One example throughout:** **ShopSense**, an e-commerce intelligence system with four tasks:
  1. Delivery-time regression (`LinearRegressionNet`)
  2. Customer churn classification (`ChurnMLP`)
  3. 28×28 product-shape vision (`ShapeCNN`)
  4. Review sentiment (`ReviewGRU`)
- **Structure:** 8 modules, each split into short *beats* (visual/slide cue, points to say, a live PyTorch/API demo, questions with answers, an exit check).

| # | Module | Teach script | Live demos | Start with |
|---|---|---|---|---|
| 1 | Tensors & Autograd | ready | all | `scripts/setup.sh` |
| 2 | Perceptrons & MLPs | ready | all | `scripts/setup.sh` |
| 3 | Training Loops & Optimization | ready | all | `scripts/setup.sh` (optional `docker-compose.cpu.yml` for Beat 3.6) |
| 4 | Regularization & Generalization | ready | all | `scripts/setup.sh` |
| 5 | CNNs & Computer Vision | ready | all | `scripts/setup.sh` |
| 6 | Sequences, RNNs & Attention | ready | all | `scripts/setup.sh` |
| 7 | Transfer Learning & Checkpointing | ready | all | `scripts/setup.sh` |
| 8 | Capstone: Serving & Debugging | ready | all six faults | `scripts/fix.sh`, then `scripts/break.sh <fault>` |

## 2. Before your first class (one time)
1. Install **Docker Desktop** and **Claude Code** (desktop app or CLI).
2. Open the `dl-pytorch-course` folder in Claude Code and start a **new session** (skills in `.claude/skills/` load at session start).
3. Say **"set up the class"** (skill `setup-dl-class`). It checks Docker, ports 8000 and 3000, builds the PyTorch container, trains baseline demo checkpoints, and runs `scripts/smoke.sh`.
4. Open `http://localhost:3000` (playground UI) and `http://localhost:8000/docs` (Swagger UI) in your browser.

## 3. Running a class
Say **"teach module 1"** (skill `teach-dl-class`).

The agent will:
1. Confirm the `lab` stack is healthy and offer to resume unfinished progress.
2. Show objectives, number of beats, and estimated time.
3. Ask **"Is your screen shared?"** Answers are held until you ask (`answer`).
4. Run each beat: visual cue → key points → demo → 1–3 questions → wait for you.

**Your controls** (plain language works too):

| Say | Effect |
|---|---|
| `next` / `back` | move between beats |
| `repeat` | re-run the demo |
| `skip` | skip and log it |
| `answer [n]` | reveal the answer to a question |
| `more` | another question or example |
| `status` | progress and time used |
| `take over` | you run a demo yourself; the agent waits |
| `jump 1.4` | go to a beat |
| `end` | wrap up |

## 4. Class-day checklist
- [ ] Docker running; `setup-dl-class` reports READY
- [ ] Playground (`http://localhost:3000`) and Swagger (`http://localhost:8000/docs`) open in browser
- [ ] Candidates have completed `setup-candidate` (see [Student Guide](student-guide.md))
- [ ] Screen sharing: decide whether answers stay hidden (default: hidden)

## 5. Troubleshooting
| Symptom | Fix |
|---|---|
| Setup says "Docker not running" (exit 11) | Start Docker Desktop, wait until it says running, re-run |
| "Port 8000/3000 in use" (exit 12) | Stop the program holding the port; the agent will not kill it without asking |
| Lab container unhealthy (exit 13) | `docker compose logs lab`; ask the agent to investigate |
| Missing checkpoint | Run `scripts/train_all.sh` |
| Skill not found | Open `dl-pytorch-course/` in a **new** session; skills load at session start |
| Windows | Use WSL2 or Git Bash for the scripts |

**Reset to clean baseline:** `scripts/setup.sh --reset`. **Stop:** `scripts/setup.sh --stop`.

## 6. After class
Read `.class/progress.md` for skipped beats, topics that confused the room, and improvement notes. `.class/` is git-ignored and personal to you.

