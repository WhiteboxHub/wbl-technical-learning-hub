# Instructor Steps: How to Start and Teach System Design

Course: **System Design — Scaling, Load Balancing, Caching, Queues**, taught with an AI co-pilot (`teach-system-design-class`) and a live runnable URL Shortener / System Scaling demo stack.

Project folder: `System Design/` (inside `wbl-technical-learning-hub`). More detail: `docs/instructor-guide.md` and `docs/class-day-quickstart.md`.

---

## Before Class

1. **Open the right folder.** In Antigravity / Claude Code / Cursor, open `wbl-technical-learning-hub/System Design` (which holds `.agent/skills/`) and start a **new session**. Skills load at session start.
2. **Start Docker Desktop** and wait until the daemon is active.
3. **Verify the environment.** Say: **"set up the class"** (skill `setup-system-design-class`). It verifies ports 8080, 8000, 6379, starts the stack, runs the 10-point smoke test, and reports **READY**.

---

## Starting the Class

1. Say **"teach module 1"** (or module N).
2. The agent verifies the stack state and shows the module overview: objectives, beats, and key demos.
3. The agent begins Step 1 immediately.

---

## Start Commands by Module

| Module | Topic | Start Command |
|---|---|---|
| 1 | Client-Server, Scaling & Statelessness | `scripts/setup.sh` |
| 2 | Load Balancing & Traffic Routing | `scripts/setup.sh --scale` |
| 3 | Caching & Cache Strategies (Corner Shop) | `scripts/setup.sh` |
| 4 | Message Queues & Asynchronous Decoupling | `scripts/setup.sh` |
| 5 | Database Bottlenecks & Read Replicas | `scripts/setup.sh --nocache` |
| 6 | Monolith vs. Microservices Trade-offs | `scripts/setup.sh` |
| 7 | The Repeatable 5-Step Design Method | Whiteboard / Conceptual |
| 8 | Capstone Studio & Fault Diagnosis | `scripts/fix.sh`, then `scripts/break.sh <fault>` |

After Module 2, 5, or 8, run `scripts/fix.sh` to return to the healthy single-node baseline.

---

## During Class

The agent works one beat at a time: it provides the story anchor point, key bullets to speak, executes live curl/load demos, and presents check questions.

| You Say | What Happens |
|---|---|
| `next` / `back` | Move forward or back one beat |
| `live demonstration` / `demo` | Executes the active beat's live demonstration immediately in the terminal |
| `repeat` | Re-run the current demo |
| `answer` / `answer [n]` | Reveal the answer key for the question asked |
| `troubleshoot [error]` | Pulls root-cause analysis from the module's Common Errors table |
| `take over` | You run commands manually; the agent waits |
| `status` | Shows progress, beats remaining, and elapsed time |
| `break [fault]` | Injects chaos scenario (`redis-down`, `db-bottleneck`, `rate-limit`, `queue-backlog`) |
| `fix` | Restores clean environment |
| `end` | Concludes module, hands over candidate exercise, runs exit check |

---

## At the End of Each Module

1. Say `end` to conclude the teaching session.
2. Hand over the **Exercise** text to the room.
3. The agent logs session progress and timing in `.class/progress.md`.
4. Run `scripts/fix.sh` to ensure the environment is ready for the next session.
