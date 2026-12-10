---
name: setup-dl-class
description: Instructor setup for the Deep Learning, Neural Networks & PyTorch course. Use when an instructor wants to prepare their machine for teaching, says "set up the class", "get ready to teach", or the demo stack is not running. Checks prerequisites, starts the PyTorch lab stack with Docker Compose, runs the smoke test, and reports readiness.
---

# Instructor setup

Gets the instructor's machine ready to teach. The work is done by `scripts/setup.sh`; your job is to run it, interpret the result, and fix what you safely can.

## Steps

1. **Run the setup script** from the repo root: `scripts/setup.sh`. First run downloads the Python image and installs PyTorch, which can take a few minutes; run it in the background if needed and report progress.
2. **Handle the exit code:**

| Exit | Meaning | What to do |
|---|---|---|
| 0 | Ready | Go to step 3 |
| 10 | Docker missing | Tell the instructor to install Docker Desktop (link in the script output). Do not install it for them. |
| 11 | Docker not running | On macOS, ask before running `open -a Docker`, then wait up to ~2 minutes for `docker info` to succeed and re-run. On other systems, ask them to start Docker. |
| 12 | Port 8000 or 3000 in use | Show which program holds the port. Ask before stopping anything. Never kill a process without the instructor's approval. |
| 13 | Lab API unhealthy | Read `docker compose logs lab`, explain the cause, fix if it is in this repo, re-run. |
| 14 | Smoke test failed | Show the FAIL lines, investigate against `lab/dl_lab/`, re-run. |
| 15 | curl missing | Ask them to install curl. |

3. **Check the teaching environment** (report each as ready or missing; do not invent missing items):
   - `docs/course-toc.md` exists
   - PyTorch works inside container: `docker compose exec -T lab python -c "import torch; print(torch.__version__)"`
   - Lab API responds: `curl -s localhost:8000/health`
   - Swagger UI loads: `curl -sI localhost:8000/docs` returns 200
   - Playground UI loads: `curl -sI localhost:3000` returns 200
   - Test suite passes: `docker compose run --rm lab pytest -q`
4. **Report a short readiness checklist**, with URLs (Inference API, Swagger, Playground UI), and how to reset (`scripts/setup.sh --reset`) and stop (`scripts/setup.sh --stop`).
5. **Point to the next step:** the instructor starts a class with `teach module 1` (skill `teach-dl-class`).

## Rules
- Idempotent: running again on a healthy stack is safe and quick.
- `--reset` clears trained artifacts and fault state. Only use it if the instructor asks or demo state was altered.
- Do not modify `docker-compose.yml` or application code just to get setup to pass without telling the instructor what and why.

