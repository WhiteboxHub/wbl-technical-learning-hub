# Week 4 Local Setup Guide (5C — Cross-Platform)

Reuses the `week4-rag-course` repository stack directly with zero unnecessary dependencies and zero external paid API keys required by default.

## 1. Required Tools & Versions
| Tool | Minimum Version | Purpose |
|---|---|---|
| Python | 3.11+ | Runtime for `rag_app`, `demos`, `scripts/deploy.py`, and `pytest` |
| `uv` *(recommended)* or `pip` + `venv` | `uv 0.4+` | Fast reproducible dependency sync |
| `curl` *(or PowerShell `Invoke-RestMethod`)* | Any modern | Calling `/health`, `/query`, `/traces`, `/metrics`, `/evaluate` |
| Docker Desktop *(optional)* | Compose v2 | Containerized staging & deployment parity (`docker-compose.yml`) |

## 2. Install & Verify Commands (in order)

### Windows (PowerShell)
```powershell
cd week4-rag-course
uv sync --group dev
uv run python --version
uv run pytest -q
uv run python scripts/run_all_demos.py
```
*(Or run the one-shot script: `.\scripts\setup.ps1`)*

### macOS / Linux / WSL2 / Git Bash
```bash
cd week4-rag-course
uv sync --group dev
uv run python --version
uv run pytest -q
uv run python scripts/run_all_demos.py
```
*(Or run the one-shot script: `./scripts/setup.sh`)*

### Without `uv` (standard `venv` + `pip`)
```bash
python3 -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PS : .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

### Verification after API startup
Start server in terminal 1:
```bash
uv run uvicorn rag_app.main:app --port 8010
```
Verify in terminal 2:
- macOS/Linux/Git Bash: `./scripts/smoke.sh`
- Windows PowerShell: `.\scripts\smoke.ps1`

## 3. Sample Data & Starter Files
- Track corpora & eval sets: `data/tracks/{ev,recruiting,healthcare,enterprise_knowledge}/{documents.json,eval_cases.json}`
- Sample PDFs (TalentScreen Resumes, JDs, Rubrics, Policies, SOPs, KB + Healthcare/EV PDFs): `data/tracks/*/docs/*.pdf`
- Candidate starter mini-project: `candidate_workspace/my_recruiting_rag.py` + `candidate_workspace/README.md`
- Reference RAG pipeline & Browser UI: `rag_app/{config.py,models.py,ingest.py,retrieve.py,guardrails.py,generate.py,observe.py,cache.py,evaluate.py,ui.py,main.py}`
- Printable demos (3 per day) & interactive chat CLI: `demos/{mon,tue,wed,thu,fri}_demo{1,2,3}_*.py` & `scripts/chat.py`

## 4. Three Likely Setup Failures and Fixes
1. **Failure: `ModuleNotFoundError: No module named 'rag_app'` or `'demos'` when running a demo directly**
   - **Cause:** Running `python demos/mon_demo1_architecture_walkthrough.py` without the repo root on `PYTHONPATH` or without running from the venv.
   - **Fix:** Run from `week4-rag-course/` with `PYTHONPATH=.` (macOS/Linux) or `$env:PYTHONPATH="."` (PowerShell), or run via `uv run python -m demos.mon_demo1_architecture_walkthrough`.
2. **Failure: `Port 8010 already in use` when starting Uvicorn**
   - **Cause:** An earlier API server instance is still running.
   - **Fix:** Stop the existing terminal process (`Ctrl+C`) or run on another port: `uv run uvicorn rag_app.main:app --port 8012`.
3. **Failure: PowerShell blocks `setup.ps1` or `Activate.ps1` (`ExecutionPolicy` error)**
   - **Cause:** Default Windows Restricted execution policy.
   - **Fix:** Run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in the current PowerShell window, or run `uv run pytest -q` directly.
