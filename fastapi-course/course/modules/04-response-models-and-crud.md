# Module 04 — Response Models and CRUD

## What You Will Learn
- Grouping endpoints with `APIRouter`
- Filtering outgoing fields with `response_model` and `ConfigDict(from_attributes=True)`
- Using proper HTTP verbs (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) and status codes (`200`, `201`, `204`, `404`, `409`)
- Raising clean `HTTPException` errors

## Prerequisites
- [Module 03 — Request Body and Validation](03-request-body-and-validation.md)

## Concept
### Beat 1 — Understand
By Module 4, a single `main.py` starts getting crowded with routes and schemas. We split them into:
- `app/schemas/` -> request and response Pydantic shapes
- `app/routers/` -> focused `APIRouter` modules registered onto `app`

Key CRUD semantics:
- `POST` -> `201 Created` (or `409 Conflict` on duplicate unique keys)
- `GET` -> `200 OK` (or `404 Not Found`)
- `PUT` -> `200 OK`, replaces the full resource (`StudentUpdate`)
- `PATCH` -> `200 OK`, updates only provided fields via `model_dump(exclude_unset=True)` (`StudentPatch`)
- `DELETE` -> `204 No Content` (empty body)

## Minimal Example
```python
from fastapi import APIRouter, HTTPException, status

router = APIRouter(prefix="/students", tags=["Students"])

@router.patch("/{student_id}", response_model=StudentResponse)
def patch_student(student_id: int, payload: StudentPatch):
    updates = payload.model_dump(exclude_unset=True)
    if not student_exists(student_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return apply_updates(student_id, updates)
```

## Practical Implementation
### Beat 2 — Build
Review [app/routers/students.py](../../app/routers/students.py) and `PaginatedStudentsResponse` in [app/schemas/student.py](../../app/schemas/student.py):
- `response_model=UserResponse` in [app/routers/auth.py](../../app/routers/auth.py) guarantees `hashed_password` is never leaked.
- `PUT /students/{student_id}` requires all fields; `PATCH /students/{student_id}` applies `exclude_unset=True`.
- `DELETE /students/{student_id}` returns `status_code=204`.

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
In Swagger UI (authenticated as `admin@fapi.dev` / `admin123`):
1. `POST /students` -> note the returned `id` (`201 Created`).
2. `PATCH /students/{id}` with `{"gpa": 3.99}` -> only `gpa` changes (`200 OK`).
3. `DELETE /students/{id}` -> returns `204 No Content`.
4. `GET /students/{id}` -> returns `404 Not Found`.

## What to Observe
### Beat 4 — Observe
- `PUT` rejects payloads missing required fields (`422`), whereas `PATCH` accepts single-field updates.
- `UserResponse` omits `hashed_password` automatically because `response_model` filters fields.

## Practice Exercise
### Beat 5 — Practice
1. Add a `DELETE /students/{student_id}/enrollments/{enrollment_id}` endpoint in [app/routers/students.py](../../app/routers/students.py) and corresponding method in [app/services/student_service.py](../../app/services/student_service.py) returning `204 No Content` (or `404` if missing).
2. Test deleting an enrollment via Swagger UI.

## Done-check
- [ ] `POST`, `GET`, `PUT`, `PATCH`, and `DELETE` work with expected status codes
- [ ] `404` and `409` errors return clean JSON details
- [ ] Enrollment delete exercise works end-to-end
