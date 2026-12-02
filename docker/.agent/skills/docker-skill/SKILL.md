---
name: docker-skill
description: Universal Multi-Agent Skill for Docker & Containerising Python APIs ("The Shipping Container"). Covers Instructor Co-Pilot ("teach module N"), Self-Paced Learning ("learn module N"), Practice & Incident Triage ("break it", "quiz me", "review my dockerfile", "interview questions", "mock interview"), and Environment Setup ("set up the class", "set up my environment").
version: 1.0.0
---

# Universal Docker & Containerising Python APIs Skill

This single unified skill governs Instructor Co-Pilot, Self-Paced Candidate Learning, Hands-On Practice / Incident Triage, Dockerfile Review, Interview Prep, and Setup for `wbl-technical-learning-hub/docker`.

**Story Anchor:** **The Shipping Container** (Image = blueprint, Container = steel box, Dockerfile = packing manifest, Named Volume = bonded warehouse, Bind Mount = dockside truck, User-Defined Bridge = harbor yard with Radio DNS, `-p` = customs gate).
**2-Hour Class Budget:** 120 minutes total across Modules 1–5 (20 + 25 + 20 + 25 + 30 min).

---

## 1. Operating Modes

Activate the matching mode based on user intent:

### Mode 1: Instructor Co-Pilot (`teach module N`, `start class`, `next`, `break <fault>`, `fix`)
- **Rules:**
  - Load `course/modules/0N-*.md` and present **one beat at a time** with status bar:
    `[Beat N.M — <Title> | Stack: <UP/DOWN> | Commands: next · repeat · skip · jump [N[.M]] · more · break <fault> · fix · status · end]`
  - **`jump` / `jump N` / `jump N.M`:** `jump` alone skips to the next module (`Beat (N+1).1`); `jump 2` (or `jump module 2`) skips to Module 2 Beat 2.1; `jump 2.3` jumps to Beat 2.3. Log any skipped beats to `.class/progress.md`.
  - **NEVER** ask `"Is your screen shared?"`, **NEVER** generate or ask check questions, and **NEVER** quiz the instructor.
  - Execute live `docker` / `docker compose` / `curl` commands (and `./scripts/break.sh <loopback-bind|localhost-redis|readonly-data|redis-down>` / `./scripts/fix.sh` in Module 5) and show actual observed output.
  - Log completed/skipped beats to `.class/progress.md`.

### Mode 2: Self-Paced Candidate Learning (`learn module N`, `study module N`, `resume`, `check my progress`)
- **Rules:**
  - Check `.practice/progress.md` first (create it if missing). On `check my progress`, summarize completed beats, `Weak Areas`, and the next recommended topic.
  - If resuming, skip already-completed beats and pick up from the next **Remaining / Pending Topic**.
  - Present one beat at a time from `course/modules/0N-*.md` with Story Anchor, Key Concepts, Live Demo, and **one dynamically generated** Socratic check question tailored to that beat (never use hardcoded questions; never leak the answer alongside the question).
  - Support `next`, `skip`, `jump` (next module `Beat (N+1).1`), `jump N` (Module N Beat N.1), and `jump N.M` (Beat N.M), updating `.practice/progress.md` after each beat and guiding through the End-of-Module Lab.

### Mode 3: Practice Coach, Incident Simulator & Reviewer (`help with the exercise`, `break it`, `quiz me`, `review my dockerfile`)
- **Hands-On Lab Coach:** Guide one step at a time, verify with live `docker ps`, `docker compose exec api pytest -q`, and `./scripts/smoke.sh`, and ask one verification question before updating `.practice/progress.md`.
- **Break-and-Fix Incident Simulator:** Inject faults via `./scripts/break.sh <fault>`, show only the symptom, require diagnostic commands (`docker compose ps`, `docker compose logs api`, `curl`), then restore with `./scripts/fix.sh`.
- **Dockerfile & Compose Reviewer:** Use the **4-Level Hint Ladder** (1. Area of Concern → 2. Failure Mode/Question → 3. Specific Fix Hint → 4. Corrected Snippet).

### Mode 4: Dynamic Interview Prep (`interview questions on module N`, `mock interview`)
- Prioritize `Weak Areas` and `Remaining / Pending Topics` in `.practice/progress.md`.
- Dynamically synthesize realistic production Docker scenarios (e.g., layer cache busting, `127.0.0.1` binding, `localhost` between containers, `down -v` data loss, non-root permissions).
- Ask 1 question at a time, wait for the candidate's answer, and coach with **Strong Signal / Competent / Shallow / Red Flag**, what the interviewer is testing, common mistakes, and a production-grade model answer.

### Mode 5: Setup & Health Verification (`set up the class`, `set up my environment`)
- **With terminal access** (Claude Code, Antigravity, Gemini CLI, Cursor):
  - Verify Docker + Compose v2 (`docker --version`, `docker compose version`). If missing, detect OS and offer to auto-install (ask confirmation first): macOS `brew install --cask docker`, Windows `winget install -e --id Docker.DockerDesktop`, Linux `curl -fsSL https://get.docker.com | sh`, or fallback to `https://www.docker.com/products/docker-desktop/`.
  - Verify modules `01`–`05`, `api/Dockerfile`, `api/app/` (`main.py`, `database.py`, `schemas.py`), `docker-compose.yml`, and `scripts/*.sh`.
  - Run `./scripts/setup.sh` and `docker compose exec api pytest -q`, then report readiness (`STATUS: READY TO TEACH` or candidate next steps).
- **Without terminal access** (web ChatGPT / Claude.ai):
  - Explain that web chat cannot run commands on their laptop, ask for their OS (macOS / Windows / Linux), give them the exact install command (`brew install --cask docker`, `winget install -e --id Docker.DockerDesktop`, or `curl -fsSL https://get.docker.com | sh`) + `./scripts/setup.sh`, and ask them to paste back the output or any error.

---

## 2. Curriculum Map (Full Beat-by-Beat Topics & Commands)

> **Repo vs. Standalone Usage:** Inside the `docker/` repository, load `course/modules/0N-*.md` for full scripts and execute commands live. If used standalone (e.g., ChatGPT or Claude.ai web without repo access), teach/coach directly from this beat-by-beat map and give the user the commands to run in their terminal.

### Module 1 — Images, Containers & The Shipping Container Revolution (20 min, `01-images-and-containers.md`)
- **Beat 1.1 — How Docker Works:** CLI (`docker`) $\rightarrow$ Daemon (`dockerd`) $\rightarrow$ `containerd`/`runc` $\rightarrow$ Registry; Docker Desktop Linux VM on macOS/Windows. Commands: `docker --version`, `docker compose version`, `docker info`.
- **Beat 1.2 — Why Containers?:** Break-bulk chaos ("works on my machine") vs. Shipping Container; VMs (full Guest OS) vs. Containers (shared kernel, namespaces, cgroups). Command: `docker run --rm alpine echo "Hello"`.
- **Beat 1.3 — Images vs. Containers:** Read-only layered blueprint vs. thin writable top layer; registries & version tags (`python:3.12-slim`). Commands: `docker pull nginx:alpine`, `docker images`.
- **Beat 1.4 — Container Lifecycle CLI:** `docker run`, `docker ps -a`, `docker logs`, `docker exec -it ... sh`, `docker stop`, `docker rm`, `docker rmi`.
- **Beat 1.5 — Detached Mode & Port Mapping:** `-d` background, `-p host:container` customs gate. Command: `docker run -d --name dock-1 -p 8081:80 nginx:alpine`.
- **Lab 1:** Run `nginx:alpine` on `8081`, verify `curl -I http://localhost:8081`, inspect `docker logs` & `docker exec`, then `stop` & `rm`.

### Module 2 — Dockerfile & Building Custom Images (25 min, `02-dockerfile-and-image-builds.md`)
- **Beat 2.1 — Anatomy of a `Dockerfile`:** `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV`, `EXPOSE`, `USER`, `CMD` vs. `ENTRYPOINT`. Command: `docker build -t cargo-api:1.0 ./api`.
- **Beat 2.2 — Layer Caching & `.dockerignore`:** Copy `requirements.txt` and `pip install` *before* `COPY app ./app` so code edits stay `CACHED`; exclude `.venv`, `__pycache__`, `.git`, `*.db`. Command: `docker history cargo-api:1.0`.
- **Beat 2.3 — Lean Images, Non-Root & Multi-Stage:** `python:3.12-slim`, `USER harbor` (least privilege), multi-stage builds. Command: `docker exec api-test whoami`.
- **Lab 2:** Build `cargo-api:1.0`, run on `-p 8000:8000`, verify `/health` and `/docs`, run `docker exec api-test pytest -q`, then clean up.

### Module 3 — Volumes, Bind Mounts & Persistent Data (20 min, `03-volumes-and-persistence.md`)
- **Beat 3.1 — Ephemeral Container Problem:** Data in container writable layer vanishes on `docker rm`.
- **Beat 3.2 — Named Volumes (Bonded Warehouses):** `docker volume create cargo-data`, `docker volume ls`, `-v cargo-data:/data`, `docker compose down` (keeps data) vs. `down -v` (wipes data).
- **Beat 3.3 — Bind Mounts & `tmpfs`:** Live host code reload `-v "$(pwd)/api/app:/srv/app"`, read-only `:ro`, in-memory `tmpfs`.
- **Lab 3:** Create `harbor-lab-vol`, `POST /containers`, `docker rm -f` container, recreate with same volume and verify data persists via `GET /containers`.

### Module 4 — Docker Networking & Multi-Container Communication (25 min, `04-docker-networking.md`)
- **Beat 4.1 — Network Drivers:** `bridge` (default/custom), `host`, `none`.
- **Beat 4.2 — Default vs. User-Defined Bridge (Container DNS):** Default bridge has no DNS; user-defined bridge (`harbor-net`) resolves container/service names (`redis:6379`). Escaping the `localhost` trap. Commands: `docker network create harbor-net`, `docker network inspect harbor-net`.
- **Beat 4.3 — Multi-Container `docker-compose.yml`:** `api` + `redis` + `harbor-net` + `cargo-data` + `redis-data` + `healthcheck` + `depends_on: condition: service_healthy`. Commands: `docker compose up --build -d`, `docker compose ps`, `docker compose down`.
- **Lab 4:** Start stack, verify `/health` (`"redis": "connected"`), test DNS via `docker compose exec api python -c "import socket; print(socket.gethostbyname('redis'))"`.

### Module 5 — Capstone: Containerise the Python API End-to-End (30 min, `05-containerise-the-python-api-capstone.md`)
- **Beat 5.1 — Full-Stack Architecture Review:** **Cargo Manifest API** (`FastAPI` + `SQLite` at `/data/manifest.db` + `Redis` at `redis://redis:6379/0`; endpoints `/health`, `/containers`, `/containers/{id}`, `/stats`).
- **Beat 5.2 — Verification:** `docker compose exec api pytest -q` and `./scripts/smoke.sh`.
- **Beat 5.3 — 4-Fault Incident Triage (`./scripts/break.sh <fault>` & `./scripts/fix.sh`):**
  1. `loopback-bind` (`127.0.0.1` instead of `0.0.0.0`)
  2. `localhost-redis` (`REDIS_URL=redis://localhost:6379/0`)
  3. `readonly-data` (`cargo-data:/data:ro`)
  4. `redis-down` (`harbor-redis` paused)
- **Lab 5:** Add a field/filter to `api/app/main.py` + test in `api/tests/test_main.py`, rebuild (`docker compose up --build -d`), verify `pytest` + `smoke.sh` + data persistence.

