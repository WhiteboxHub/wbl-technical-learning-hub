# Module 14 — Production Capstone

## What You Will Learn
- Reviewing and verifying the complete production-style **Student Management API**
- Checking every architectural, security, caching, testing, and deployment pillar together

## Prerequisites
- Completion of Modules 01–13

## Concept
Your single `main.py` from Module 1 has evolved into a clean, layered FastAPI service combining:
- Modular `APIRouter` endpoints + Pydantic v2 schemas
- SQLAlchemy 2.x + MySQL persistence (`Student`, `Enrollment`, `User`)
- Dependency Injection + Service Layer (`StudentService`)
- Concurrent `async`/`await` + `BackgroundTasks`
- Redis cache-aside (`X-Cache`) + cache invalidation
- Custom middleware (`X-Request-ID`, `X-Process-Time-Ms`, security headers) + CORS
- OAuth2 + JWT authentication, RBAC (`401`/`403`), and API key diagnostics
- Rate limiting (`429` + `Retry-After`)
- Isolated `pytest` suite + Docker Compose (`FastAPI + MySQL + Redis`)

## Run It
Run the full stack and automated verification:
```bash
docker compose up -d --build
bash scripts/verify.sh
```
*(Or run `bash scripts/verify.sh` locally without Docker.)*

## Verify It
Walk through an end-to-end production flow:
1. `GET /health` -> `200 OK`
2. `POST /auth/login` as `admin@fapi.dev` -> JWT access token
3. `POST /students` with JWT -> `201 Created` + background audit event
4. `GET /students` -> `X-Cache: MISS`, repeat -> `X-Cache: HIT`
5. `PATCH /students/{id}` -> updates GPA and invalidates cache
6. `DELETE /students/{id}` as `student@fapi.dev` -> `403 Forbidden`; as `admin@fapi.dev` -> `204 No Content`
7. `pytest -v` -> all tests pass

## Capstone Evaluation Checklist
- [ ] **Foundations & Docs**: `/`, `/health`, `/docs`, `/redoc`, and `/openapi.json` work cleanly
- [ ] **Validation**: Invalid student payloads return `422` with clear field errors
- [ ] **CRUD & Persistence**: `POST`, `GET`, `PUT`, `PATCH`, `DELETE`, enrollments, and avatar uploads persist in SQLite/MySQL
- [ ] **Architecture**: Clean separation across `routers/`, `schemas/`, `models/`, `services/`, `dependencies/`, and `database/`
- [ ] **Async & Caching**: `/students/async-summary` runs concurrently; `GET /students` shows `MISS` -> `HIT` -> invalidation
- [ ] **Middleware & Security**: `X-Request-ID`, `X-Process-Time-Ms`, CORS, `401`/`403` RBAC, `X-API-Key`, and `429` rate limiting all enforced
- [ ] **Testing & Operations**: `pytest -v` passes, `scripts/verify.sh` passes, `scripts/reset.sh` restores clean state, and `docker compose up` starts all 3 services healthy
