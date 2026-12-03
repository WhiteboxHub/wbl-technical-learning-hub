# Module 01 — FastAPI Foundations

## What You Will Learn
- What FastAPI, Starlette, Pydantic, and Uvicorn each do
- How to build and run a minimal Student Management API in one file
- How FastAPI auto-generates OpenAPI, Swagger UI (`/docs`), and ReDoc (`/redoc`)

## Prerequisites
- Python 3.11+ and dependencies installed (`pip install -r requirements.txt`)

## Concept
### Beat 1 — Understand
FastAPI sits on top of two core libraries:
- **Starlette** handles ASGI routing, requests, responses, middleware, and CORS.
- **Pydantic** validates data types and generates JSON Schema.
- **Uvicorn** is the ASGI server that runs your FastAPI app over HTTP.

Because routes use Python type hints, FastAPI automatically builds an OpenAPI 3 specification (`/openapi.json`) and two interactive UIs (`/docs` and `/redoc`) with zero extra configuration.

## Minimal Example
### Beat 2 — Build
Every FastAPI app begins as a single file (`main.py`) with an instance of `FastAPI()` and route decorators:

```python
from fastapi import FastAPI

app = FastAPI(title="Student Management API", version="1.0.0")

@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Welcome to the Student Management API", "docs": "/docs"}

@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}
```

## Practical Implementation
In this repository, the evolved root and health endpoints live in [app/main.py](../../app/main.py) and [app/routers/health.py](../../app/routers/health.py).

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
```bash
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health
```
Open in your browser:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## What to Observe
### Beat 4 — Observe
- Calling `/` returns JSON immediately—no manual `json.dumps` needed.
- Visiting `/docs` already lists every route, method, and response schema.

## Practice Exercise
### Beat 5 — Practice
1. Open [app/routers/health.py](../../app/routers/health.py) and add a `GET /version` endpoint returning `{"version": "1.0.0", "framework": "FastAPI"}`.
2. Save the file—watch `--reload` restart Uvicorn automatically.
3. Verify `GET /version` appears in Swagger UI and returns `200 OK`.

## Done-check
- [ ] API starts with `uvicorn app.main:app --reload`
- [ ] `/` and `/health` return `200 OK`
- [ ] Swagger UI (`/docs`) and ReDoc (`/redoc`) load cleanly
- [ ] Custom `/version` endpoint works and appears in `/docs`
