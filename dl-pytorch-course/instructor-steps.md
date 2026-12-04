# Instructor steps: how to start and take the class

Course: Deep Learning, Neural Networks & PyTorch, taught with an AI co-pilot (Claude Code) and a shared **ShopSense** PyTorch lab system.
Project folder: `dl-pytorch-course/`. More detail: `docs/instructor-guide.md` and `docs/class-day-quickstart.md`.

## Before class

1. **Open the right folder.** In Claude Code, open `dl-pytorch-course/` (the folder that holds `.claude/skills/`) and start a **new session**. Skills only load at session start.
2. **Start Docker Desktop** and wait until it says it is running.
3. **Run initial build early** (`scripts/setup.sh`) so PyTorch and FastAPI images are cached before class starts.
4. **Open your slides** (or whiteboard) alongside the terminal and browser (`http://localhost:3000` and `http://localhost:8000/docs`).

## Starting the class

1. Say **"set up the class"**. It checks Docker and ports, starts the lab and web UI, runs the smoke test, and ends with **READY** and the URLs.
2. Say **"teach module N"**, for example `teach module 1`.
3. The agent checks which parts of the stack that module needs and tells you if anything is missing.
4. It asks whether your screen is shared. If yes, answers stay hidden until you ask for them.

## Start commands by module

| Module | Start with |
|---|---|
| 1–7 | `scripts/setup.sh` (the "set up the class" step) |
| 3 (CPU batching demo) | `docker compose -f docker-compose.yml -f docker-compose.cpu.yml up -d` |
| 8 (Capstone debugging) | `scripts/fix.sh`, then `scripts/break.sh <fault>` |

After Module 3 CPU cap or Module 8, run `scripts/fix.sh` to return to the healthy baseline.

## During class

The agent works one beat at a time: it gives the key points, runs or hands over the demo, and asks 1 to 3 questions. You present and talk to the room.

| You say | What happens |
|---|---|
| `next` / `back` | move between beats |
| `repeat` | re-run the demo |
| `skip` | skip it and log it |
| `answer` | reveal the answer to the question just asked |
| `more` | another question or example |
| `status` | progress and time |
| `take over` | you run the demo yourself; the agent waits |
| `jump 1.4` | go to a beat |
| `end` | wrap up |

- **Modules 1 to 7:** the agent runs most PyTorch CLI/API demos inside the `lab` container and you narrate. Browser playground demos (`http://localhost:3000`) are yours.
- **Module 8:** run one fault at a time (`scripts/break.sh <fault>`): `lr-explosion`, `vanishing-grad`, `data-leakage`, `missing-eval`, `shape-mismatch`, `stale-checkpoint`. Give the room the evidence, let them diagnose, then run `scripts/fix.sh`.

## At the end of each module

1. Say `end`. The agent recaps, gives you the candidate exercise, runs the done-check (you report how the room did), and offers a reset.
2. It writes a post-class note to `.class/progress.md`: skipped beats, confusing topics, slide gaps.
3. Run `scripts/fix.sh` before the next module.

## If something goes wrong

| Problem | Do this |
|---|---|
| Docker is not running | Start Docker Desktop, then say "set up the class" again |
| Demo output looks different | Say "reset the data" (runs `scripts/setup.sh --reset`) |
| Skill not found | You are in an old session; open `dl-pytorch-course/` in a new one |
| Stack is stuck | `scripts/setup.sh --stop`, then `scripts/setup.sh` |
| Missing model checkpoint | `scripts/train_all.sh` |

## Candidates

Send them `docs/student-guide.md`. Before class they say **"set up my environment"**; afterwards they say **"quiz me"** or **"help with the exercise"**.

