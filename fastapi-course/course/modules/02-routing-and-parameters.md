# Module 02 — Routing and Parameters

## What You Will Learn
- Path parameters with automatic type conversion (`int`)
- Query parameters for filtering, searching, sorting, and pagination
- Reading HTTP headers, cookies, and form data
- Why route declaration order matters in FastAPI

## Prerequisites
- [Module 01 — FastAPI Foundations](01-fastapi-foundations.md)

## Concept
### Beat 1 — Understand
FastAPI reads parameters from different parts of an HTTP request based on function signatures:
- **Path** (`/students/{student_id}`): identifies a specific resource; typed as `int` so `/students/abc` automatically returns `422`.
- **Query** (`/students?department=CS&skip=0&limit=10`): optional filters, search (`q`), sorting, and pagination.
- **Header / Cookie / Form**: `Header(...)`, `Cookie(...)`, and `Form(...)` extract metadata or form-encoded values cleanly.

**Route order rule:** Declare fixed paths (`/students/async-summary`) *before* parameterized paths (`/students/{student_id}`), or FastAPI will try to parse `"async-summary"` as an integer ID.

## Minimal Example
```python
from fastapi import FastAPI, Header, Query

app = FastAPI()

@app.get("/students/{student_id}")
def get_student(
    student_id: int,
    include_courses: bool = Query(default=True),
    x_client_version: str | None = Header(default=None),
):
    return {"student_id": student_id, "include_courses": include_courses, "client": x_client_version}
```

## Practical Implementation
### Beat 2 — Build
Inspect how the Student Management API combines path, query, header, cookie, and form parameters:
- List filtering, search, sorting, and pagination: `StudentQueryParams` in [app/dependencies/common.py](../../app/dependencies/common.py) and `GET /students` in [app/routers/students.py](../../app/routers/students.py).
- Single student lookup: `GET /students/{student_id}` in [app/routers/students.py](../../app/routers/students.py).
- Form + Header + Cookie handling: `POST /auth/preferences` in [app/routers/auth.py](../../app/routers/auth.py).

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
```bash
curl "http://127.0.0.1:8000/students?department=Computer+Science&sort_by=gpa&order=desc"
curl "http://127.0.0.1:8000/students/1"
curl "http://127.0.0.1:8000/students/not-an-id"
curl -X POST "http://127.0.0.1:8000/auth/preferences" \
  -H "X-Client-Version: 1.0" \
  -b "preferred_page_size=20" \
  -d "theme=dark"
```

## What to Observe
### Beat 4 — Observe
- `/students/not-an-id` returns `422 Unprocessable Entity` without writing a single `if` check.
- `q=maya` searches across student name, email, code, and department.

## Practice Exercise
### Beat 5 — Practice
1. Add an optional `max_gpa: float | None = Query(default=None, ge=0.0, le=4.0)` query parameter to `StudentQueryParams` in [app/dependencies/common.py](../../app/dependencies/common.py) and wire it into `StudentService.list_students` in [app/services/student_service.py](../../app/services/student_service.py).
2. Test `GET /students?max_gpa=3.5` in Swagger UI and verify only students with GPA <= 3.5 are returned.

## Done-check
- [ ] Path parameter type errors return `422`
- [ ] Filtering, search (`q`), sorting, and pagination work via query parameters
- [ ] `max_gpa` exercise implemented and verified in Swagger
