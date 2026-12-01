---
name: setup-candidate
description: Pre-flight workstation setup verification for candidates studying the AWS Cloud Architecture track. Use when the candidate says "set up my environment", "verify my laptop", or checks Day-0 prerequisites.
---

# Setup Candidate Workstation

Verify that the candidate's local machine has all necessary tools installed for AWS labs.

## Automated Verification Steps
1. Verify Docker Desktop is installed and responsive.
2. Verify AWS CLI v2:
   ```bash
   aws --version
   ```
3. Verify Python 3.10+ and pip:
   ```bash
   python --version
   pip --version
   ```
4. Verify candidate memory state file:
   - Check if `candidate-state.md` exists in the course root. If missing, copy from `docs/candidate-state-template.md`.
5. Run local test:
   ```bash
   ./scripts/setup.sh
   ./scripts/smoke.sh
   ```
6. Report `[READY]` or list missing tools with clear installation commands.
