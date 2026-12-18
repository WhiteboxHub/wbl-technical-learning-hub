# Class-day quick start (instructor, 5 minutes)

**What is ready:** All 5 days (Monday–Friday AM Clinics + PM Project Labs Milestones 1–5 + Friday PM Extended Exit Gate), 4 track datasets (`ev`, `recruiting`, `healthcare`, `enterprise_knowledge`), 15 runnable demos (`< 2 min` each, zero external secrets required), and full pytest coverage.

## 1. Open the repo in a NEW AI coding session
Open `wbl-technical-learning-hub/week4-rag-course` (this folder holds `.claude/skills/`), then start a **new session** so skills load at session start.

## 2. Verify local setup, then say
> **set up the week 4 class**

Or run directly:
- **Windows PowerShell:** `.\scripts\setup.ps1`
- **macOS / Linux / Git Bash:** `./scripts/setup.sh`

Wait for **READY**. It verifies Python 3.11+, runs `pytest`, and runs all 15 AM clinic demos.

## 3. Confirm track alignment & source discipline
- **EV**, **Recruiting**, **Healthcare**: use the track's Week 4 RAG study guide + safe sample documents in `data/tracks/<track>/`.
- **Enterprise Knowledge**: milestone skeleton pending full study-guide details; **do not invent missing requirements**. Use its stated knowledge representation plan, source inventory, working knowledge store, retrieval demonstration, and Friday workflow demo.

## 4. Run the Live RAG Chatbot in Class (Browser or Terminal)
Start the live classroom console on `http://localhost:8010/`:
```bash
uv run uvicorn rag_app.main:app --port 8010
```
- Open **`http://localhost:8010/`** to switch tracks (`recruiting`, `healthcare`, `ev`, `enterprise_knowledge`), inspect loaded PDFs & docs, upload a `.pdf` resume/JD live, click classroom demo scenarios, toggle `hybrid`/`vector`/`bm25` + `rerank` + `cache` + `role` live, and inspect the trace waterfall.
- Prefer a terminal demo? Run `uv run python scripts/chat.py --track recruiting` (`:scenarios`, `:docs`, `:upload`, `:trace`, `:eval`).
- Full walkthrough: [Recruiting RAG Chatbot Mini-Project](mini-project-recruiting-chatbot.md).

## 5. Teach the day's session
> **teach week 4 monday** (or `tuesday`, `wednesday`, `thursday`, `friday`, `exit gate`)

| You say | What happens |
|---|---|
| `next` / `back` | Move between beats or PM lab stages |
| `demo` / `variation` | Run baseline demo, then `--variation` live toggle |
| `answer` | Reveal oral exit-check answer (held hidden when screen is shared) |
| `skip` / `status` | Skip beat (logged) or show progress & timing |
| `pm lab` | Switch to afternoon Milestone briefing, checkpoint & agent prompt handoffs |
| `end` | Run oral exit check, assign Tutor Agent prompt, log note to `.class/progress.md` |

## 6. Candidates
Send them the [Student Guide](student-guide.md) and [Local Setup Guide](local-setup-guide.md).
- Before class: say **"set up my week 4 environment"**
- Evening rhythm: **Tutor Agent (30 min)** → **Practice Agent (45 min)** → **Coding Agent (30 min)** → **Quiz & Assessment Agent (15 min)** → **Daily Project Report (5 min)**.
- Update **one Candidate State file** (`.candidate-state.md`) after every agent session.
