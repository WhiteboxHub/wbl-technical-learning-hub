---
name: setup-week4-candidate
description: Candidate (student) environment setup for Week 4 Production RAG. Use when a candidate says "set up my week 4 environment", "initialize candidate state", or needs help running the local RAG stack and selecting their track.
---

# Candidate Setup — Week 4

Get a candidate running locally on their chosen domain track (`ev`, `recruiting`, `healthcare`, or `enterprise_knowledge`). Work locally—never rely on CoderPad.

## Steps

1. **Run the local setup script** from `week4-rag-course/`:
   - Windows PowerShell: `.\scripts\setup.ps1`
   - macOS / Linux / Git Bash: `./scripts/setup.sh`
   Explain in one sentence what it checks (Python 3.11+, dependencies, pytest, and runnable demos). If PowerShell blocks execution, explain `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.
2. **Confirm their selected domain track** (`ev`, `recruiting`, `healthcare`, or `enterprise_knowledge`) and keep that same track all week.
   - Read the corresponding `course/tracks/<track>.md` and point to `data/tracks/<track>/` (including sample PDFs under `data/tracks/<track>/docs/` and `docs/mini-project-recruiting-chatbot.md` if on Recruiting).
3. **Initialize their single Candidate State file & Starter Project Workspace:**
   - If `.candidate-state.md` does not exist at the repo root, copy `docs/templates/candidate-state-template.md` to `.candidate-state.md` and fill in their chosen track.
   - Point them to `candidate_workspace/README.md` (copy-paste prompts) and `candidate_workspace/my_recruiting_rag.py` (starter mini-project script).
4. **Run a first local Chatbot & API check together:**
   - Run starter mini-project: `uv run python candidate_workspace/my_recruiting_rag.py` (or `uv run python scripts/chat.py --track <track>`)
   - Start Web Console & API: `uv run uvicorn rag_app.main:app --port 8010` -> open `http://localhost:8010/` (Interactive RAG Chatbot + Live PDF Upload) and `http://localhost:8010/docs` (Swagger)
5. **Wrap up** with their evening rhythm (`tutor-week4` -> `practice-week4` -> `coding-week4` -> `quiz-week4` -> Daily Project Report).

## Rules
- Never ask for or store real API keys or real PII/PHI.
- Never write their milestone code or assignment during setup.
