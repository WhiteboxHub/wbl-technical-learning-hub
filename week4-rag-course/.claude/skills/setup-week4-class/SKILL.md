---
name: setup-week4-class
description: Instructor setup for Agentic AI Engineering Week 4 (Production RAG). Use when the instructor says "set up the week 4 class", "get ready to teach week 4", or wants to verify the local RAG stack, track datasets, tests, and runnable demos before class.
---

# Instructor Setup — Week 4

Prepares the instructor's machine to run Week 4 AM Clinics and PM Project Labs locally with zero external secret dependencies.

## Steps

1. **Run the cross-platform setup script** from `week4-rag-course/`:
   - macOS / Linux / Git Bash: `./scripts/setup.sh`
   - Windows PowerShell: `.\scripts\setup.ps1`
   If exit code `10`, Python 3.11+ or `uv` is missing — point to `docs/local-setup-guide.md` and do not install system packages silently.
   If exit code `14`, inspect the failing `pytest` or `scripts/run_all_demos.py` output and diagnose against `rag_app/`.
2. **Verify the teaching materials, PDFs, and track corpora:**
   - `docs/course-toc.md`, `docs/instructor-guide.md`, and `docs/mini-project-recruiting-chatbot.md` exist
   - `course/modules/01` through `06` exist
   - `data/tracks/{ev,recruiting,healthcare,enterprise_knowledge}/{documents.json,eval_cases.json}` and real PDFs under `data/tracks/*/docs/*.pdf` (including all 6 TalentScreen Recruiting knowledge sources) exist
   - `scripts/run_all_demos.py` passes all 30 demo runs (`15 demos x baseline & --variation`)
3. **Verify the live Classroom Chatbot Console & HTTP API** (`GET /`, `/health`, `/documents`, `/ingest/upload`):
   - Start `uv run uvicorn rag_app.main:app --port 8010` and open `http://localhost:8010/` (or run `uv run python scripts/chat.py --track recruiting` for terminal teaching)
   - Run `./scripts/smoke.sh` (or `.\scripts\smoke.ps1` on Windows)
4. **Report a concise READY checklist** with exact run commands, track options, live Chatbot UI URL (`http://localhost:8010/`), CLI (`scripts/chat.py`), and next step (`teach week 4 monday`).

## Rules
- Never print or invent raw secrets; `rag_app/config.py` masks keys by default.
- Do not run `--reset` without asking if `.class/progress.md` or release manifests exist.
- Work strictly inside `week4-rag-course/` and respect track source discipline (`enterprise_knowledge` is a milestone skeleton; do not invent missing study-guide requirements).
