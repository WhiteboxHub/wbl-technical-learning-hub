---
name: setup-candidate
description: Prepare a candidate laptop for Kubernetes + CI/CD labs and Opening Night capstone. Use when a student says "set up my environment" or "help with setup".
---

# Setup Candidate Environment (`kubernetes-course`)

Walk the candidate cleanly through setup from `kubernetes-course/`:
1. Confirm Python 3.12+, install requirements if missing, and run `pytest -v` (`8 passed`).
2. Check if Docker Desktop, `kubectl`, and a local cluster (`kind` or `minikube`) or EKS `kubeconfig` are available:
   - **Windows PowerShell:** `.\scripts\setup.ps1`
   - **macOS / Linux / Git Bash:** `./scripts/setup.sh`
3. If Docker Desktop or Kubernetes cluster is not installed/running yet:
   - Offer clear, copy-ready install instructions (`winget` / `brew`) from [Student Guide](../../../docs/student-guide.md) AND confirm they can immediately practice FastAPI + `pytest` + local CI/CD gate simulation (`.\scripts\pipeline-local.ps1` / `./scripts/pipeline-local.sh`) while installing Docker/cluster tools.
4. Create `.practice/progress.md` if missing and ask if they want to start with **`learn module 1`** or **`break it`**.
