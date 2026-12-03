# Getting Started

Follow this 5-minute flow to run the Student Management API and verify everything works.

## 1. Install Requirements

```bash
python -m venv .venv
```

Activate your environment:

- **Windows (PowerShell):** `.venv\Scripts\Activate.ps1`
- **macOS / Linux / WSL / Git Bash:** `source .venv/bin/activate`

Install packages and copy environment defaults:

```bash
pip install -r requirements.txt
cp .env.example .env
```

*(Alternatively, run `bash scripts/setup.sh`.)*

## 2. Start the API

```bash
uvicorn app.main:app --reload
```

By default, the app uses a local SQLite database (`students.db`) and an in-memory cache fallback, so you do **not** need MySQL or Redis running yet. On first startup, it creates tables and seeds 5 sample students and 3 demo accounts:

| Role | Email | Password |
| :--- | :--- | :--- |
| `admin` | `admin@fapi.dev` | `admin123` |
| `instructor` | `instructor@fapi.dev` | `instructor123` |
| `student` | `student@fapi.dev` | `student123` |

## 3. Open Swagger UI

Open http://127.0.0.1:8000/docs in your browser (ReDoc is at http://127.0.0.1:8000/redoc).

## 4. Call Your First Endpoint

In Swagger UI, expand **`GET /`** or **`GET /health`**, click **Try it out** -> **Execute**, or run:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{"status":"healthy","database":"ok","cache":"memory"}
```

Next, call `GET /students` to inspect the seeded students:

```bash
curl http://127.0.0.1:8000/students
```

## 5. Run Verification

```bash
pytest -v
```

You are ready for [Module 01 — FastAPI Foundations](../course/modules/01-fastapi-foundations.md).
