---
name: setup-candidate
description: Candidate (student) setup for the Git & GitHub Essentials course. Use when a candidate says "set up my environment", "docker git lab isn't starting", or needs to reset their workspace. Builds and starts the Ubuntu 24.04 Git Lab container and verifies their first git commands.
---

# Candidate Setup — Git & GitHub Course

Get a learner from a fresh laptop to their first working Git commands in `/workspace/git_lab/alice-repo`. Explain what each step does in one short sentence before running it.

## Steps

1. **Run `scripts/setup.sh`** from `git-github-course/`. Tell them the first run builds a small Ubuntu 24.04 + Git Docker container (~1 minute).
2. **If it fails, handle the exit code:**
   - `10`: Docker missing -> share Docker Desktop link (`https://www.docker.com/products/docker-desktop/`). Do not install it for them.
   - `11`: Docker not running -> ask them to open Docker Desktop, wait for running status, then re-run.
   - `12`: Port `8086` in use -> show what holds port `8086` and ask before stopping anything.
   - `13` / `14`: Check `docker compose logs gitlab`, explain plainly, re-run.
   - `15`: `curl` missing -> explain how to install for their OS.
   On Windows, run `.sh` scripts via Git Bash or WSL2.
3. **First command together:**
   ```bash
   scripts/git.sh "git status && git log --oneline --graph --all"
   ```
   Show the `main` branch (`6` commits), `v1.0.0` tag, and `feature/status-endpoint` branch (`1` commit ahead).
4. **Wrap up** with how to open an interactive shell (`scripts/git.sh`), reset (`scripts/setup.sh --reset`), stop (`scripts/setup.sh --stop`), and start learning (`"start learning"` or `"quiz me"`).

## Rules
- Never fix errors silently; explain what broke.
- Do not edit `docker/`, `solutions/`, or module files during setup.
