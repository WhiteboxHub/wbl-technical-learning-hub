# Module 3 — CI/CD Pipelines (GitHub Actions & Jenkins)

Story Anchor: **The Restaurant, Fully Staffed** (The Assembly Line at the Pass)  
Time Budget: **30 minutes**

## Objectives
By the end of this module, candidates can:
1. Explain CI/CD as an automated engineering practice (not a single vendor tool) in `Build -> Test -> Deploy` order.
2. Read `.github/workflows/ci-cd.yml` and `Jenkinsfile` side-by-side and explain stage dependencies (`needs:`), container builds, and secret handling.
3. Deliberately trip the **Test Gate** (`failing-test`), observe that **Deploy is skipped**, and diagnose the exact failure lines in the log.

## Stack Requirements
- Python 3.12 + `pytest`, `.github/workflows/ci-cd.yml`, `Jenkinsfile`, and `scripts/pipeline-local.sh` (or `scripts/pipeline-local.ps1`).

---

### Beat 3.1 — CI/CD Is a Practice, Not a Tool

- **Story Anchor (The Restaurant, Fully Staffed):**
  Inside a busy kitchen, no dish goes straight from the prep table to a guest's table without stopping at **the pass** for inspection. Every code commit moves down an automated assembly line:
  1. **Build:** Package the dish cleanly (build Docker image + check manifest syntax).
  2. **Test (The Taste-Test Gate):** Run automated checks (`pytest -v`).
  3. **Deploy:** Roll out the verified artifact (`kubectl apply` + `rollout status`).
  If a dish fails the taste test, the assembly line stops immediately — it **never** reaches a guest's table.

- **Misconceptions Corrected Explicitly:**
  1. **"CI/CD is Jenkins / GitHub Actions."** -> **False!** Continuous Integration (frequent merges + automated build/test) and Continuous Delivery/Deployment are engineering **practices**. Jenkins, GitHub Actions, GitLab CI, and CircleCI are just different conveyor belts running those stages.
  2. **"A green build means my code is production-safe."** -> **False!** A pipeline is only as trustworthy as its **tests** and **readiness gates**. If your test suite only checks `assert True`, a green pipeline happily ships broken code!

- **Say (Key Talking Points):**
  - **Continuous Integration (CI):** Every push / PR runs automated build + test on a clean runner.
  - **Continuous Delivery vs Continuous Deployment:** Delivery prepares a tested artifact ready to promote (manual or gated approval); Deployment automatically pushes every green `main` commit straight to the cluster.

- **Done when:** Candidates name the 3 stages (`build -> test -> deploy`) in order and explain both misconceptions above.

---

### Beat 3.2 — Same Assembly Line, Two Tools: GitHub Actions & Jenkins

- **Say (Key Talking Points):**
  Compare `.github/workflows/ci-cd.yml` and `Jenkinsfile` side-by-side — notice the **same 3-stage shape**:

| Concept | GitHub Actions (`.github/workflows/ci-cd.yml`) | Jenkins (`Jenkinsfile`) |
|---|---|---|
| Trigger | `on: push / pull_request / workflow_dispatch` | SCM webhook / manual build / cron |
| Compute | `runs-on: ubuntu-latest` | `agent any` |
| Secrets | `${{ secrets.KUBE_CONFIG }}`, `${{ secrets.GITHUB_TOKEN }}` | `withCredentials([...])` |
| Stage Gating | `needs: test`, `needs: [test, build]` | Sequential `stages { stage(...) }` (stops on non-zero exit) |
| Build Stage | `docker build` + `kubectl apply --dry-run=client` | `docker build -t "${IMAGE_NAME}" .` |
| Test Stage | `pytest -v` | `docker run --rm "${IMAGE_NAME}" pytest -v` |
| Deploy Stage | `kubectl apply` + `kubectl set image` + `rollout status` + `smoke.sh` | `kubectl apply` + `kubectl set image` + `rollout status` |

- **Demo / Command Trace (run: agent):**
  Run our local 3-stage pipeline simulator end-to-end (matching `ci-cd.yml` & `Jenkinsfile`):
  - **Bash (macOS/Linux/Git Bash):** `./scripts/pipeline-local.sh`
  - **PowerShell (Windows):** `.\scripts\pipeline-local.ps1`
  Point out how Stage 1 builds, Stage 2 runs `pytest -v` (all 8 tests green), and Stage 3 deploys or dry-run validates manifests.

- **Done when:** Candidates can map each job/stage in both `.github/workflows/ci-cd.yml` and `Jenkinsfile` and verify why `needs:` exists.

---

### Beat 3.3 — Reading a Failing Build Together (Taste-Test Gate Demo)

- **Story Anchor (The Restaurant, Fully Staffed):**
  A cook burns the pizza and sets it on the pass. The head chef stops the plate right there: guests never see it, and the ticket shows the exact station and reason (`AssertionError: Taste-test gate tripped`). Reading a red build calmly — stage first, then first error line — is an everyday engineering skill.

- **Demo / Command Trace (run: instructor):**
  Deliberately inject a failing test and run the pipeline to watch **Stage 3 (Deploy) get skipped**:
  - **Bash:**
    ```bash
    ./scripts/break.sh failing-test
    ./scripts/pipeline-local.sh || true
    ./scripts/fix.sh
    ```
  - **PowerShell:**
    ```powershell
    .\scripts\break.ps1 -Fault failing-test
    .\scripts\pipeline-local.ps1
    .\scripts\fix.ps1
    ```
  **Point out in the output:**
  1. Stage 1 (`BUILD`) passed.
  2. Stage 2 (`TEST`) failed with `FAILED tests/test_gate_demo.py::test_deliberate_pipeline_gate_failure`.
  3. Stage 3 (`DEPLOY`) **never executed** (`PIPELINE ABORTED AT TEST STAGE`).
  4. Never bypass a red test stage — **fix forward** (`./scripts/fix.sh` or `.\scripts\fix.ps1`) and re-run cleanly.

- **Done when:** Candidates read the exact failing test name from output, confirm deploy did not run, and restore a passing pipeline.

---

## End-of-Module Lab
1. Inspect `.github/workflows/ci-cd.yml` and identify what prevents `deploy` from running on pull requests or failed tests.
2. Run the failing-test gate demo (`break` -> `pipeline-local` -> `fix`), recording the exact failing assertion line and confirming `8 passed` afterward.
3. Verify zero credentials or kubeconfigs are committed in any workflow, `Jenkinsfile`, or manifest file.
