# Troubleshooting

## Port 8000 Already in Use
- **Symptom:** `OSError: [Errno 98] Address already in use` or `WinError 10048`.
- **Fix:** Stop the old server or run on another port: `uvicorn app.main:app --reload --port 8001`.

## `ModuleNotFoundError: No module named 'app'`
- **Symptom:** Running `python app/main.py` or `uvicorn main:app` from the wrong directory.
- **Fix:** Run from the repository root using the package path: `uvicorn app.main:app --reload` or `python -m pytest`.

## Docker Not Running
- **Symptom:** `Cannot connect to the Docker daemon` or `pipe/docker_engine` error.
- **Fix:** Start Docker Desktop, wait until the engine reports running, then retry `docker compose up -d --build`.

## MySQL Connection Error
- **Symptom:** `Can't connect to MySQL server` when `DATABASE_URL` points to MySQL.
- **Fix:** Check `docker compose ps` to ensure `db` is `healthy`. For Modules 1–4 without Docker, reset `DATABASE_URL="sqlite:///./students.db"` in `.env`.

## Redis Connection Error or `X-Cache` Always `memory`
- **Symptom:** Expecting Redis caching, but `/health` shows `"cache": "memory"`.
- **Fix:** Ensure Redis is running (`docker compose up -d redis`), `REDIS_URL="redis://localhost:6379/0"` is set in `.env`, and `redis` is installed (`pip install redis`).

## Swagger UI (`/docs`) Not Loading
- **Symptom:** Blank page or 404.
- **Fix:** Check the exact URL (`http://127.0.0.1:8000/docs`), confirm `uvicorn` is running without syntax errors, and check browser console for corporate proxy/CDN blocks on Swagger static assets.

## Tests Failing After Manual Experiments
- **Symptom:** Stale local files or modified `.env`.
- **Fix:** Run `bash scripts/reset.sh` (or remove `students.db` and restore `.env` from `.env.example`), then run `pytest -v`. Note that `tests/` uses an isolated in-memory database regardless of `.env`.
