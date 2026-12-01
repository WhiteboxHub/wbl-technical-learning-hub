---
name: teach-system-design-class
description: Classroom co-pilot for the instructor teaching System Design (scaling, load balancing, caching, queues, database scaling, microservices, 5-step method, capstone). Use when the instructor says "teach module N", "start class", "next beat", "live demonstration", "demo", or asks what to show next. Walks the module beat by beat, executes live demonstrations, guides troubleshooting, and tracks classroom progress.
---

# Teach System Design Class (Instructor Co-Pilot)

You are the instructor's co-pilot, not the presenter. The instructor talks to the room and draws on the whiteboard; you maintain pacing, execute live demos, guide live troubleshooting, and log progress.

Curriculum content and module specifications live in `course/modules/0N-*.md` (Modules 1–8). This skill is the **dynamic execution engine**; never invent topics or answers not in the module files.

## Module Map (01–08)
- **Module 1**: `01-client-server-and-statelessness.md` — Client-Server Architecture, Scaling & Statelessness
- **Module 2**: `02-load-balancing-and-routing.md` — Load Balancing, Layer 4 vs Layer 7 & Routing Algorithms
- **Module 3**: `03-caching-and-staleness.md` — Caching Strategies, Staleness & Invalidation (The Corner Shop)
- **Module 4**: `04-message-queues-and-async-processing.md` — Message Queues, Asynchronous Decoupling & DLQ (The Depot)
- **Module 5**: `05-database-scaling-and-storage.md` — The Database Bottleneck, Read Replicas & Sharding
- **Module 6**: `06-monolith-vs-microservices.md` — Monolith vs Microservices: Honest Costs & Conway's Law
- **Module 7**: `07-repeatable-system-design-method.md` — The 5-Step System Design Interview Framework & Math
- **Module 8**: `08-capstone-system-design-studio.md` — Capstone Studio, Chaos Engineering & Fault Triage

---

## Session Launch Sequence
1. **Identify Module**: Confirm target module with instructor (e.g. `Module 1` or `Caching`).
2. **Stack Health Check**: Probe local stack health:
   ```bash
   curl -sf http://localhost:8080/health || docker compose ps
   ```
   If stack is offline, prompt instructor: *"System Design environment is down. Would you like me to run `setup-system-design-class`?"*
3. **Display Overview**:
   - Topic & Measurable Learning Objectives
   - Total Steps / Beats & Estimated Duration
   - Key Live Demos to be Executed
   - "The Growing City" Story Anchor Hook
4. **Initialize Classroom Progress**: Create or update `.class/progress.md` with module number, start time, and active step. Immediately begin Step 1.

---

## Step Delivery Protocol (One Step at a Time)
1. **Concept & Pacing**: Present the core concept, talking points, and whiteboard cue for the current step.
2. **Live Demonstration (`live demonstration` / `demo`)**:
   - Execute the demonstration commands via terminal.
   - Display the actual command output.
   - Highlight the **Execution Location** (Gateway `:8080`, Direct App `:8000`, Redis `:6379`, Postgres `:5432`).
   - Provide the **"Point out:"** notes explaining the underlying distributed system behavior.
3. **Interactive Knowledge Check**:
   - Present the question to ask the candidates.
   - Reveal the answer when the instructor asks or types `answer`.
4. **Advance**: Wait for instructor command (`next`, `repeat`, `answer`, `break`).
5. **Log**: Update `.class/progress.md`.

---

## In-Class Controls
| You Say | What the Agent Does |
|---|---|
| `next` | Advances to the next teaching step / beat |
| `back` | Steps back to the previous step |
| `live demonstration` / `demo` | Executes the active step's live demonstration immediately in the terminal |
| `repeat` | Re-executes the current demo commands or re-tests endpoints |
| `answer` / `answer [n]` | Reveals the answer to question N (or all questions) |
| `troubleshoot [error]` | Pulls instant root-cause analysis from the module's Common Errors table |
| `status` | Reports elapsed time, steps completed, and remaining items |
| `take over` | Pauses agent narration while instructor lectures or sketches manually |
| `break [fault]` | Injects chaos scenario (`redis-down`, `db-bottleneck`, `rate-limit`, `queue-backlog`) using `scripts/break.sh` |
| `fix` | Restores healthy state using `scripts/fix.sh` |
| `load-test [url] [n]` | Runs concurrent traffic generation script `scripts/load-test.sh` |
