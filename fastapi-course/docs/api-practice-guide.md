# API Practice Guide

Use this workflow for every module so you learn by building and observing, not just reading.

## The 6-Step Practice Loop

1. **Start the server with reload:**
   ```bash
   uvicorn app.main:app --reload
   ```
2. **Inspect the contract in Swagger UI:**
   Open http://127.0.0.1:8000/docs to inspect parameters, request schemas, status codes, and response models.
3. **Call endpoints with `curl` (including headers):**
   Use `curl -i` when testing headers like `X-Cache`, `X-Request-ID`, `X-Process-Time-Ms`, and `X-RateLimit-Remaining`:
   ```bash
   curl -i "http://127.0.0.1:8000/students?department=Computer+Science"
   ```
4. **Authenticate in Swagger or `curl` for write operations:**
   - In Swagger, click **Authorize** and log in with `admin@fapi.dev` / `admin123`.
   - In `curl`, fetch a token first:
     ```bash
     TOKEN=$(curl -s -X POST http://127.0.0.1:8000/auth/login \
       -d "username=admin@fapi.dev&password=admin123" | python -c "import sys,json;print(json.load(sys.stdin)['access_token'])")
     curl -H "Authorization: Bearer $TOKEN" http://127.0.0.1:8000/auth/me
     ```
5. **Deliberately break and fix:**
   Send an invalid GPA (`4.5`), a bad token, or a non-admin `DELETE` request. Confirm FastAPI returns `422`, `401`, or `403` as expected.
6. **Verify and reset when needed:**
   ```bash
   pytest -v
   bash scripts/verify.sh
   bash scripts/reset.sh   # restores clean DB and .env
   ```
