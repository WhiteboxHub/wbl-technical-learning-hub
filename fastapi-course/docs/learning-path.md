# Learning Path

Progress sequentially through the 14 modules. Each module extends the **Student Management API**.

| Stage | Module | Focus | Key Files Introduced / Extended |
| :--- | :--- | :--- | :--- |
| **Beginner** | [01 — FastAPI Foundations](../course/modules/01-fastapi-foundations.md) | App setup, Uvicorn, OpenAPI, Swagger, ReDoc | `app/main.py`, `app/routers/health.py` |
| | [02 — Routing & Parameters](../course/modules/02-routing-and-parameters.md) | Path, query, header, cookie, form, search | `app/routers/students.py`, `app/routers/auth.py` |
| | [03 — Request Body & Validation](../course/modules/03-request-body-and-validation.md) | Pydantic v2 models, `Field`, custom validators, file upload | `app/schemas/student.py` |
| | [04 — Response Models & CRUD](../course/modules/04-response-models-and-crud.md) | `APIRouter`, response schemas, status codes, full CRUD | `app/routers/students.py`, `app/schemas/student.py` |
| **Intermediate** | [05 — Database & SQLAlchemy](../course/modules/05-database-and-sqlalchemy.md) | SQLAlchemy 2.x, MySQL, relationships, transactions | `app/database/session.py`, `app/models/` |
| | [06 — Dependency Injection & Architecture](../course/modules/06-dependency-injection-and-architecture.md) | `Depends()`, query objects, service layer, config | `app/dependencies/common.py`, `app/services/student_service.py`, `app/config.py` |
| | [07 — Async & Background Tasks](../course/modules/07-async-and-background-tasks.md) | `async`/`await`, `asyncio.gather`, `BackgroundTasks` | `app/services/notification_service.py` |
| | [08 — Redis & Caching](../course/modules/08-redis-and-caching.md) | Cache-aside, TTL, `HIT`/`MISS` headers, invalidation | `app/services/cache_service.py` |
| **Advanced** | [09 — Middleware & CORS](../course/modules/09-middleware-and-cors.md) | HTTP middleware, request ID, timing logs, CORS | `app/middleware.py` |
| | [10 — Authentication & Authorization](../course/modules/10-authentication-and-authorization.md) | Password hashing, OAuth2, JWT, RBAC (`401`/`403`), API keys | `app/dependencies/auth.py`, `app/routers/auth.py` |
| | [11 — Rate Limiting & API Security](../course/modules/11-rate-limiting-and-api-security.md) | Fixed-window quotas (`429`), `Retry-After`, secure config | `app/dependencies/rate_limit.py` |
| | [12 — Automated Testing](../course/modules/12-api-testing.md) | `pytest`, `TestClient`, isolated test DB, mocking | `tests/` |
| | [13 — Docker & Deployment](../course/modules/13-docker-and-deployment.md) | `Dockerfile`, Compose (`api + db + redis`), health checks | `Dockerfile`, `docker-compose.yml` |
| **Capstone** | [14 — Production Capstone](../course/modules/14-production-capstone.md) | End-to-end verification and production checklist | Entire repository |
