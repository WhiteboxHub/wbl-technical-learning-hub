# Week 4 — Project Week 1: The RAG System

Part of the **Whitebox Learning Technical Learning Hub** (`Agentic AI Engineering • Week 4 • Monday–Friday`).

Morning clinics (**AM Clinics**) teach production AI engineering against the live project. Afternoon labs (**PM Project**) build the RAG system, milestone by milestone (**Milestones 1–5**), on **one consistent domain track**:
- **EV** (`RAG EV-Customer Call Center UseCase (90p)` · Week 5 bridge: `EV Customer Care Agentic AI 2.0 (86p)`)
- **Recruiting** (`RAG TalentScreen Use Case (90p)` · Week 5 bridge: `Talent Management Agentic AI 2.0 (84p, LangGraph)`)
- **Healthcare** (`RAG Healthcare Medicaid Knowledge Assistant 2.0 (79p)` or `RAG Healthcare-Customer CallCenter (81p)` · Week 5 bridge: `Healthcare Medicaid Agentic AI 2.0 (119p)`)
- **Enterprise Knowledge (new)** (Knowledge Bases, Ontologies, Knowledge Graphs, Semantic Layers, Agents, and Enterprise Workflows — healthcare claims and prior authorization; milestone skeleton pending full study guide details)

Friday PM concludes with an extended **Demo Session — Week 4 Exit Gate**. Weekend: no class — instructor follow-up only.

> For domain details and repo links per track, see [course/tracks/README.md](course/tracks/README.md).

## Guides
- [Class-day quick start](docs/class-day-quickstart.md) — 5-minute instructor checklist
- [Recruiting RAG Chatbot Mini-Project](docs/mini-project-recruiting-chatbot.md) — TalentScreen PDF corpus (Resumes PDFs, JDs, Rubrics, Policies, SOPs, KB) + Candidate/Instructor live UI & CLI walkthrough
- [Using With Any AI Tool](docs/using-with-any-ai-tool.md) — works in Claude, Antigravity, ChatGPT / Codex, Cursor, or pure local mode (`AGENTS.md`, `CLAUDE.md`, `.claude/skills/`)
- [Instructor Guide](docs/instructor-guide.md) — how to run Week 4, timings, track discipline, 5A–5D materials, and Exit Gate
- [Instructor steps](instructor-steps.md) — day-by-day session commands and agent controls
- [Student (Candidate) Guide](docs/student-guide.md) — local setup, daily evening rhythm, the 5 agent prompts, deliverables, and Friday demo
- [Local setup guide (5C)](docs/local-setup-guide.md) — Windows, macOS, and Linux setup, verification commands, and common fixes
- [Course Table of Contents](docs/course-toc.md) — Monday–Friday AM Clinics + PM Milestones 1–5 + Exit Gate

## Quick Start (Local, Zero External Secrets Required)

Requires **Python 3.11+** (recommended: `uv`) or optional **Docker Desktop** for containerized staging.

### macOS / Linux / Git Bash / WSL2
```bash
cd week4-rag-course
./scripts/setup.sh
./scripts/setup.sh --serve
```

### Windows PowerShell
```powershell
cd week4-rag-course
powershell -ExecutionPolicy Bypass -File .\scripts\setup.ps1
powershell -ExecutionPolicy Bypass -File .\scripts\setup.ps1 -Serve
```
*(If scripts are already allowed in your shell, `.\scripts\setup.ps1` and `.\scripts\setup.ps1 -Serve` work directly.)*

### Optional Docker Compose (Staging & Containerized Service)
```bash
docker compose up --build -d
curl -s http://localhost:8010/health
```

- **Web Chatbot & Live Classroom Console**: `http://localhost:8010/` (track switcher, live `.pdf`/`.md` upload, RBAC/mode/rerank/cache toggles, trace waterfall, and 1-click eval gate)
- **Swagger API**: `http://localhost:8010/docs` (`/health`, `/documents`, `/ingest`, `/ingest/upload`, `/ingest/track/{track}`, `/query`, `/traces`, `/metrics`, `/evaluate/{track}`)
- **Terminal Chatbot CLI**: `uv run python scripts/chat.py --track recruiting`
- **Run test suite**: `uv run pytest -q` (or `pytest -q`)
- **Run all 15 AM clinic demos**: `uv run python scripts/run_all_demos.py`
- **Deploy / Eval Gate / Rollback**: `uv run python scripts/deploy.py deploy --track ev` and `uv run python scripts/deploy.py rollback`

## Endpoints (Reference RAG API)
| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Liveness, indexed chunk count, safe masked config summary |
| POST | `/ingest` | Parse, PII-redact, chunk, attach tenant/access metadata, and index documents |
| POST | `/ingest/track/{track}` | Load safe sample corpus (`ev`, `recruiting`, `healthcare`, `enterprise_knowledge`) |
| POST | `/query` | Full RAG path: input guardrail → cache → tenant-isolated retrieval → grounded generation → output check |
| GET | `/traces` | Recent request traces with spans, token counts, cost, and latency |
| GET | `/traces/{trace_id}` | Ordered diagnostic trace view (retrieved chunks, prompt, model, spans, slowest span) |
| GET | `/metrics` | Aggregated cost/latency per tenant, cache hit rate, abstention/block rates, top bottleneck |
| POST | `/evaluate/{track}` | Run evaluation suite (citation rate, abstention accuracy, guardrail accuracy, gate verdict) |
| POST | `/cache/clear` | Clear response cache |

## Layout
```text
week4-rag-course/
├── .claude/skills/          # Instructor & Candidate AI coaching skills (setup, teach, tutor, mentor, practice, coding, quiz)
├── candidate_workspace/     # Candidate mini-project starter (my_recruiting_rag.py + copy-paste agent prompts)
├── course/
│   ├── modules/             # Mon-Fri AM Clinics + PM Milestones 1-5 + Friday Exit Gate (5A/5B/5C/5D + checkpoints)
│   └── tracks/              # Track alignment guides (ev, recruiting, healthcare, enterprise-knowledge)
├── data/tracks/             # Safe sample documents + known-answer / abstention / hostile eval sets per track
├── demos/                   # 15 runnable AM clinic demos (3 per day, <2 min each, with --variation live toggle)
├── docs/                    # Quickstart, Instructor Guide, Student Guide, Local Setup Guide, Templates
├── rag_app/                 # Reference production RAG FastAPI service (ingest, retrieve, guardrails, generate, observe, cache, evaluate)
├── scripts/                 # Cross-platform setup, smoke checks, deploy/eval-gate/rollback, run_all_demos
├── tests/                   # pytest suite covering all 5 milestones and all 15 demos
├── docker-compose.yml       # Optional containerized API + staging profile
├── instructor-steps.md      # Instructor day-to-day playbook
├── pyproject.toml           # Python 3.11+ project config
└── requirements.txt         # Standard pip requirements
```
