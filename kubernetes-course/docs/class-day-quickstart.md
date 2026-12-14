# Class-Day Quick Start (5 Minutes)

Run this pre-flight checklist before class starts:

1. **Enter the course directory:**
   - **Windows PowerShell:** `cd kubernetes-course`
   - **macOS / Linux / Git Bash:** `cd kubernetes-course`
2. **Verify Python & API tests (takes < 2 seconds):**
   ```bash
   pytest -v
   ```
   Confirm **8 passed**.
3. **Check local container & cluster tools (if running live Kubernetes demos):**
   - Start **Docker Desktop** and confirm `docker info` succeeds.
   - Start a local cluster (`kind create cluster --name k8s-course` or `minikube start`), OR switch `kubectl` to your class EKS context.
   - Verify active context:
     ```bash
     kubectl config current-context
     kubectl cluster-info
     ```
4. **One-command pre-flight setup:**
   - **Windows PowerShell:** `.\scripts\setup.ps1`
   - **macOS / Linux / Git Bash:** `./scripts/setup.sh`
5. **Confirm live Service traffic (in two terminals):**
   - Terminal 1: `kubectl port-forward service/restaurant-api 8000:80`
   - Terminal 2: `./scripts/smoke.sh` (or `.\scripts\smoke.ps1` on Windows)
6. **Reset cleanly between cohorts or demos:**
   - Remove faults: `./scripts/fix.sh` (or `.\scripts\fix.ps1`)
   - Teardown resources: `./scripts/cleanup-local.sh` (or `.\scripts\cleanup-local.ps1`)
