# Environment Setup

## 1. Python

- Python **3.11+** is required (tested on Python 3.13).
- Always work inside a virtual environment (`.venv`) so packages stay isolated.

```bash
python -m venv .venv
```

## 2. Environment Variables (`.env`)

Copy `.env.example` to `.env`:

| Variable | Local Default | Docker / Production |
| :--- | :--- | :--- |
| `DATABASE_URL` | `sqlite:///./students.db` | `mysql+pymysql://fapi_user:fapi_pass@db:3306/student_db` |
| `REDIS_URL` | `""` (in-memory fallback) | `redis://redis:6379/0` |
| `SECRET_KEY` | dev string | Long random secret |
| `API_KEY` | `dev-service-api-key` | Strong service key |
| `AUTO_SEED` | `true` | `false` (or `true` for demo) |

## 3. Docker & Docker Compose (Modules 5, 8, 13, 14)

Install **Docker Desktop** (includes `docker compose`). Verify with:

```bash
docker --version
docker compose version
```

Start the full stack (`FastAPI + MySQL 8.4 + Redis 7`):

```bash
docker compose up -d --build
```

## 4. Windows / WSL2 Notes

- **Running `.sh` scripts on Windows:** Use **Git Bash** or **WSL2** (`bash scripts/verify.sh`). In PowerShell, run Python commands directly (`python -m uvicorn app.main:app --reload`, `python -m pytest -v`).
- **Docker on Windows:** Enable the WSL2 backend in Docker Desktop and keep your repository on a fast local path (avoid slow network mounts if hot-reloading inside containers).
- **PowerShell `curl` alias:** In Windows PowerShell, `curl` is an alias for `Invoke-WebRequest`. Use `curl.exe` in PowerShell or run commands in Git Bash / WSL2.
