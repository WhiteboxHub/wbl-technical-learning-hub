# Course Map — From `main.py` to Production API

This repository grows **one continuous project**—the **Student Management API**—across 14 modules.

## How the Architecture Evolves

You do not need every folder on day one. Each folder in `app/` solves a specific scaling pain introduced in a later module:

```text
Modules 1–3:  app/main.py                    (Single file: app, routes, Pydantic models)
                  │
Module 4:         ├── app/schemas/           (Separate request/response Pydantic contracts)
                  ├── app/routers/           (Split endpoints via APIRouter)
                  │
Module 5:         ├── app/database/          (SQLAlchemy 2.x engine & SessionLocal)
                  ├── app/models/            (ORM tables: Student, Enrollment, User)
                  │
Module 6:         ├── app/dependencies/      (Reusable Depends() helpers & query params)
                  ├── app/services/          (Business logic isolated from HTTP transport)
                  ├── app/config.py          (Typed BaseSettings configuration)
                  │
Modules 7–8:      └── app/services/          (+ async tasks, BackgroundTasks, Redis cache)
Module 9:         ├── app/middleware.py      (CORS, request ID, timing logs, security headers)
Modules 10–11:    └── app/dependencies/      (+ JWT auth, RBAC, API keys, rate limiting)
Modules 12–14:    tests/, Dockerfile, docker-compose.yml, scripts/
```

## Module Index

1. [01 — FastAPI Foundations](modules/01-fastapi-foundations.md)
2. [02 — Routing & Parameters](modules/02-routing-and-parameters.md)
3. [03 — Request Body & Validation](modules/03-request-body-and-validation.md)
4. [04 — Response Models & CRUD](modules/04-response-models-and-crud.md)
5. [05 — Database & SQLAlchemy](modules/05-database-and-sqlalchemy.md)
6. [06 — Dependency Injection & Architecture](modules/06-dependency-injection-and-architecture.md)
7. [07 — Async & Background Tasks](modules/07-async-and-background-tasks.md)
8. [08 — Redis & Caching](modules/08-redis-and-caching.md)
9. [09 — Middleware & CORS](modules/09-middleware-and-cors.md)
10. [10 — Authentication & Authorization](modules/10-authentication-and-authorization.md)
11. [11 — Rate Limiting & API Security](modules/11-rate-limiting-and-api-security.md)
12. [12 — API Testing](modules/12-api-testing.md)
13. [13 — Docker & Deployment](modules/13-docker-and-deployment.md)
14. [14 — Production Capstone](modules/14-production-capstone.md)
