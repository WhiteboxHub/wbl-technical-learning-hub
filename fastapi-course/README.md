# FastAPI Learning Repository — Student Management API

A hands-on, progressive FastAPI course where you build and evolve a single real-world **Student Management API** from a 20-line `main.py` to a tested, cached, secured, containerized production application.

## What You Will Build

One continuous project across 14 modules:

- **Modules 1–4**: FastAPI foundations, routing, path/query/header/cookie/form/upload handling, Pydantic v2 validation, response models, and full CRUD
- **Modules 5–7**: SQLAlchemy 2.x with MySQL (and SQLite local start), dependency injection, service layer, `async`/`await`, and `BackgroundTasks`
- **Modules 8–11**: Redis cache-aside (`HIT`/`MISS`/invalidation), custom middleware & CORS, OAuth2 + JWT authentication, RBAC (`401`/`403`), API keys, and rate limiting (`429`)
- **Modules 12–14**: Automated `pytest` testing, Docker + Docker Compose (`FastAPI + MySQL + Redis`), health checks, and the production-style capstone

## Prerequisites

- **Python 3.11+** (`python --version`)
- **pip** (or virtual environment tool)
- **Docker & Docker Compose** (only needed from Module 5/8/13 onward; Modules 1–4 run locally with zero external services)

## Quick Start

1. **Install dependencies and prepare `.env`:**
   ```bash
   python -m venv .venv
   # Windows PowerShell: .venv\Scripts\Activate.ps1
   # macOS/Linux/WSL:  source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```
   Or run `./scripts/setup.sh` (Git Bash / WSL / macOS / Linux).

2. **Start the API:**
   ```bash
   uvicorn app.main:app --reload
   ```

3. **Open interactive docs & verify:**
   - Swagger UI: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc
   - Health check: http://127.0.0.1:8000/health

4. **Run automated tests and verification:**
   ```bash
   pytest -v
   bash scripts/verify.sh   # probes live endpoints + runs pytest
   bash scripts/reset.sh    # restores clean local DB and .env
   ```

## Repository Map

| Path | Purpose |
| :--- | :--- |
| [course/course-map.md](course/course-map.md) | Full 14-module progression and how each folder in `app/` evolves |
| [course/modules/](course/modules/) | Step-by-step hands-on lessons (`01` through `14`) |
| [docs/getting-started.md](docs/getting-started.md) | First-run walkthrough (install -> Swagger -> first request) |
| [docs/learning-path.md](docs/learning-path.md) | Learning path from beginner to production capstone |
| [docs/api-practice-guide.md](docs/api-practice-guide.md) | Daily practice loop (Swagger, `curl`, break/fix, verify) |
| [docs/environment-setup.md](docs/environment-setup.md) | Python, Docker, `.env`, and Windows/WSL2 setup |
| [docs/troubleshooting.md](docs/troubleshooting.md) | Common errors and fast fixes |
| [app/](app/) | Student Management API source code |
| [tests/](tests/) | Automated `pytest` suite using an isolated test database |
| [scripts/](scripts/) | `setup.sh`, `verify.sh`, and `reset.sh` operational scripts |
| [Dockerfile](Dockerfile) & [docker-compose.yml](docker-compose.yml) | Containerized FastAPI + MySQL + Redis stack |

## Where to Start

1. Read [docs/getting-started.md](docs/getting-started.md) to boot the API and call your first endpoint.
2. Open [course/course-map.md](course/course-map.md) to see the big picture.
3. Start [Module 01 — FastAPI Foundations](course/modules/01-fastapi-foundations.md).
