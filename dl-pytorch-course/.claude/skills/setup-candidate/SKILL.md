---
name: setup-candidate
description: Candidate (student) setup for the Deep Learning, Neural Networks & PyTorch course. Use when a candidate wants to get their laptop ready for class, says "set up my environment", "I can't get PyTorch running", or needs to reset their practice stack. Walks them through Docker, starts the PyTorch lab stack, and runs their first tensor & prediction check.
---

# Candidate setup

Get a learner from a fresh laptop to their first PyTorch script and live model prediction. Be friendly and concrete; assume they may be new to Docker and PyTorch. Explain what each step does in one short sentence before running it.

## Steps

1. **Run `scripts/setup.sh`** from the repo root. Tell them the first run can take a few minutes because Docker downloads Python and PyTorch.
2. **If it fails, use the exit code:**

| Exit | Say this, then |
|---|---|
| 10 | "Docker isn't installed." Give the Docker Desktop link from the output. Do not install it for them. |
| 11 | "Docker is installed but not running." Ask them to open Docker Desktop and wait until it shows running, then re-run. |
| 12 | "Something else is using port 8000 or 3000." Show what it is, and ask before stopping anything. |
| 13 / 14 | Read the logs (`docker compose logs lab`), explain in plain words, fix repo issues, re-run. If it is their machine (disk full, low memory), say so. |
| 15 | They need curl. Explain how to get it on their OS. |

   On Windows, scripts need WSL2 or Git Bash. If they are in plain PowerShell, point them to WSL2 instead of working around it.
3. **First PyTorch & API check, together.** Once it says READY, have them run:
   ```bash
   docker compose exec -T lab python -c "import torch; x = torch.tensor([2.0, 3.0]); print('sum:', x.sum().item())"
   curl -s -X POST http://localhost:8000/predict/delivery -H 'Content-Type: application/json' -d '{"distance_km": 12.0, "items": 3, "is_express": 1}'
   ```
   Explain the tensor output and the JSON prediction. Then open `http://localhost:3000` (playground UI) and `http://localhost:8000/docs` (Swagger UI).
4. **Confirm and wrap up** with what is running, where, and how to reset (`scripts/setup.sh --reset`) or stop (`scripts/setup.sh --stop`).

## Rules
- Never solve their problem silently: say what broke and what you changed.
- Do not edit course files, answer keys or exercises while setting up.
- If they ask about class content, say that comes in class; keep this skill to environment setup.

