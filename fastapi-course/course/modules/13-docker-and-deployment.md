# Module 13 — Docker and Deployment

## What You Will Learn
- Packaging the FastAPI app in a production-friendly `Dockerfile` (non-root user, `HEALTHCHECK`)
- Orchestrating **FastAPI + MySQL 8.4 + Redis 7** with `docker-compose.yml`
- Wiring environment variables and service health checks

## Prerequisites
- [Module 12 — API Testing](12-api-testing.md)
- Docker Desktop / Docker Engine installed

## Concept
### Beat 1 — Understand
Running locally on SQLite + in-memory cache keeps early modules fast. In production, containers guarantee identical runtime dependencies and wire real **MySQL** and **Redis** services together over a private Compose network.

Key production container practices used here:
- Slim Python base image (`python:3.12-slim`)
- Non-root container user (`appuser`)
- `HEALTHCHECK` probing `/health`
- `depends_on` with `condition: service_healthy` so FastAPI starts only after MySQL and Redis are ready

## Minimal Example
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## Practical Implementation
### Beat 2 — Build
Review [Dockerfile](../../Dockerfile) and [docker-compose.yml](../../docker-compose.yml).

## Run It
### Beat 3 — Run
```bash
docker compose up -d --build
docker compose ps
```

## Verify It
```bash
curl http://127.0.0.1:8000/health
curl -H "X-API-Key: dev-service-api-key" http://127.0.0.1:8000/health/details
curl -i http://127.0.0.1:8000/students
curl -i http://127.0.0.1:8000/students
```

## What to Observe
### Beat 4 — Observe
- `/health` reports `"database": "ok"` and `"cache": "redis"`.
- `/health/details` reports `"database_dialect": "mysql"` and `"cache_ping": true`.
- Calling `GET /students` twice shows `X-Cache: MISS` then `X-Cache: HIT` backed by the `redis` container.

## Practice Exercise
### Beat 5 — Practice
1. Check container logs with `docker compose logs -f api` while sending requests to `/students`.
2. Stop only the stack cleanly with `docker compose down`, then bring it back up (`docker compose up -d`) and verify student records persist in the `mysql_data` volume.

## Done-check
- [ ] `docker compose up -d --build` succeeds
- [ ] `db`, `redis`, and `api` containers are healthy
- [ ] `/health/details` confirms `mysql` + `redis`
- [ ] Data persists across `docker compose down` / `up`
