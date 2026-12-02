# Docker & Containerising Python APIs — Course Table of Contents

5 hands-on modules covering the 2-hour (120-minute) Docker curriculum.  
**Story Anchor**: **The Shipping Container** (Intermodal Steel Boxes, Shipyard Packing Manifests, Bonded Warehouses, Harbor Yards & Customs Gates).

---

## Quick Start
- **Instructor**: Read [Instructor Guide](instructor-guide.md) → run `set up the class` → `teach module 1`
- **Student / Candidate**: Read [Student Guide](student-guide.md) → run `./scripts/setup.sh` (or `set up my environment`) → `learn module 1`

---

## Curriculum Map (120 Minutes Total)

| # | Module | Time | Key Concepts & Commands |
|---|---|---|---|
| 1 | [Images, Containers & The Shipping Container Revolution](../course/modules/01-images-and-containers.md) | 20 min | CLI/Daemon/Registry, VMs vs Containers, Image layers vs writable layer, `pull`, `run -d -p`, `ps`, `logs`, `exec`, `stop`, `rm`, `rmi` |
| 2 | [Dockerfile & Building Custom Images](../course/modules/02-dockerfile-and-image-builds.md) | 25 min | `FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV`, `EXPOSE`, `USER`, `CMD` vs `ENTRYPOINT`, layer caching, `.dockerignore`, `docker build` |
| 3 | [Volumes, Bind Mounts & Persistent Data](../course/modules/03-volumes-and-persistence.md) | 20 min | Ephemeral container layer, Named Volumes (`cargo-data:/data`), Bind Mounts, `tmpfs`, `:ro`, `docker volume create/ls`, `down` vs `down -v` |
| 4 | [Docker Networking & Multi-Container Communication](../course/modules/04-docker-networking.md) | 25 min | `bridge`/`host`/`none`, Container DNS (`redis:6379`), escaping `localhost`, `docker network create/inspect`, `docker-compose.yml` |
| 5 | [Capstone — Containerise the Python API End-to-End](../course/modules/05-containerise-the-python-api-capstone.md) | 30 min | `docker compose exec api pytest -q`, `./scripts/smoke.sh`, 4-fault incident triage (`./scripts/break.sh` + `./scripts/fix.sh`), API extension |
