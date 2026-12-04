# Class-day quick start (instructor, 5 minutes)

**What is ready:** all 8 modules, each with live PyTorch demos inside the `lab` container and interactive endpoints on `:8000` / `:3000`.

## 1. Open the repo in a NEW Claude Code session
Open the `dl-pytorch-course` folder, then start a **new session** in it. Skills load only at session start.

## 2. Start Docker Desktop, then say
> **set up the class**

Wait for **READY**. It builds the PyTorch + FastAPI container (`:8000`), starts the Playground UI (`:3000`), trains baseline checkpoints, and runs the smoke test.

## 3. Open the browser tools
- Playground UI: `http://localhost:3000`
- Swagger API Docs: `http://localhost:8000/docs`

## 4. Say
> **teach module 1**

(or `teach module 2` .. `teach module 8`). The agent asks whether your screen is shared, then runs it beat by beat.

| You say | What happens |
|---|---|
| `next` / `back` | move beats |
| `repeat` | re-run the demo |
| `skip` | skip, logged |
| `answer` | reveal the answer to the question just asked |
| `more` | another question or example |
| `status` | progress and time |
| `take over` | you run the demo, agent waits |
| `jump 1.4` | go to a beat |
| `end` | wrap up with exercise and done-check |

## Start commands by module
| Module | Start with |
|---|---|
| 1–7 | `scripts/setup.sh` (the "set up the class" skill does this) |
| 3 (CPU cap demo) | `docker compose -f docker-compose.yml -f docker-compose.cpu.yml up -d` |
| 8 | `scripts/fix.sh` then `scripts/break.sh <fault>` |

After Module 3 CPU cap or Module 8, run `scripts/fix.sh` to return to the healthy baseline.

## 5. Candidates
Send them the [Student Guide](student-guide.md). Before class they say **"set up my environment"**. After class they can say **"quiz me"** or **"help with the exercise"** (skill `practice-dl`).

## 6. After class
`.class/progress.md` has what you skipped, what confused the room, and improvement notes. Run `scripts/setup.sh --stop` to shut Docker down.

