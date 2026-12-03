# Module 10 — Authentication and Authorization

## What You Will Learn
- Authentication (`401 Unauthorized`) vs Authorization (`403 Forbidden`)
- Password hashing (`pbkdf2_sha256`), OAuth2 Password Flow, and JWT expiry/validation
- Role-based access control (`admin`, `instructor`, `student`)
- API key protection (`X-API-Key`) for service endpoints

## Prerequisites
- [Module 09 — Middleware and CORS](09-middleware-and-cors.md)

## Concept
### Beat 1 — Understand
**The progression:**
```text
Public write endpoint -> Security problem -> Password login + JWT (401 if missing/expired) -> Role check (403 if forbidden)
```

- **401 Unauthorized**: Who are you? Missing, malformed, or expired credentials.
- **403 Forbidden**: I know who you are, but your role (`student`) cannot perform this action (`POST` or `DELETE`).

## Minimal Example
```python
def require_roles(*allowed_roles: str):
    def role_checker(current_user: User = Depends(get_current_user)) -> User:
        if current_user.role not in allowed_roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return current_user
    return role_checker
```

## Practical Implementation
### Beat 2 — Build
Inspect [app/dependencies/auth.py](../../app/dependencies/auth.py) and [app/routers/auth.py](../../app/routers/auth.py):
- `POST /auth/register` hashes passwords with `CryptContext(schemes=["pbkdf2_sha256"])`.
- `POST /auth/login` verifies credentials via `OAuth2PasswordRequestForm` and issues a signed HS256 JWT with `exp`.
- `POST /students`, `PUT`, `PATCH`, `POST /enrollments`, `POST /avatar` require `admin` or `instructor`.
- `DELETE /students/{id}` requires `admin` only.
- `GET /health/details` requires `X-API-Key`.

## Run It
### Beat 3 — Run
```bash
uvicorn app.main:app --reload
```

## Verify It
1. Try `POST /students` without a token -> `401 Unauthorized`.
2. Log in via `POST /auth/login` as `student@fapi.dev` / `student123` and try `POST /students` -> `403 Forbidden`.
3. Log in as `instructor@fapi.dev` / `instructor123`: `POST /students` returns `201`, but `DELETE /students/1` returns `403`.
4. Log in as `admin@fapi.dev` / `admin123`: `DELETE` succeeds (`204`).

## What to Observe
### Beat 4 — Observe
- Passwords are never stored in plaintext and `UserResponse` never returns `hashed_password`.
- Swagger's **Authorize** button integrates seamlessly with `OAuth2PasswordBearer(tokenUrl="/auth/login")`.

## Practice Exercise
### Beat 5 — Practice
1. Register a new user via `POST /auth/register`, log in via `POST /auth/login`, and call `GET /auth/me`.
2. Add a `GET /auth/admin-check` endpoint protected by `Depends(require_roles("admin"))` and verify `student` gets `403` while `admin` gets `200`.

## Done-check
- [ ] Unauthenticated protected calls return `401`
- [ ] Insufficient role calls return `403`
- [ ] JWT login and `/auth/me` work in Swagger UI
- [ ] `GET /auth/admin-check` exercise implemented and verified
