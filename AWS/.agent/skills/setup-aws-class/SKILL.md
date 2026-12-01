---
name: setup-aws-class
description: Setup and health-check skill for the AWS Cloud Architecture class. Use when the instructor says "set up the class", "check environment", or runs pre-class verification. Validates Docker, ports, LocalStack, and executes the 10-point cloud assertion test.
---

# Setup AWS Class

Verify and launch the local cloud classroom environment.

## Execution Sequence
1. Check that Docker Desktop is active:
   ```bash
   docker info > /dev/null 2>&1
   ```
2. Verify ports `4566` (LocalStack) and `8000` (Demo API) are free.
3. Start the stack:
   ```bash
   ./scripts/setup.sh
   ```
4. Run the 10-point smoke test:
   ```bash
   ./scripts/smoke.sh
   ```
5. Confirm output displays `[READY]` with endpoints:
   - LocalStack Gateway: `http://localhost:4566`
   - Cloud Demo App: `http://localhost:8000`
   - App Health: `http://localhost:8000/health`
