# Module 8 — Capstone: Serving & Debugging

Teach-skill content file. All demos run on the current stack.
Time: about 90–120 minutes.

## Objectives
Trace one inference request from browser → FastAPI → PyTorch `eval()` + `torch.no_grad()`; diagnose 6 classic deep learning bugs from evidence; deliver a small PyTorch model end to end.

## Stack requirements
`scripts/setup.sh` READY, then `scripts/fix.sh` once to reach the healthy baseline.

---

### Beat 8.1 — Tracing a Production Inference Request
- **Visual:** NEW slide: "Browser / curl → Pydantic validation → Tensor preprocessing → `model.eval()` + `torch.no_grad()` → Softmax → JSON"
- **Say:**
  - Serving a PyTorch model is software engineering + tensor discipline: validate inputs, match training preprocessing **exactly**, call `model.eval()`, wrap in `torch.no_grad()`, and convert logits to probabilities/JSON.
- **Demo (run: agent):**
  ```bash
  curl -s -X POST http://localhost:8000/predict/churn \
    -H 'Content-Type: application/json' \
    -d '{"days_since_order":60,"support_tickets":4,"avg_spend":40,"app_sessions":2}' | python3 -m json.tool
  ```
  **Point out:** Notice `server.py` divides `days_since_order / 30.0`, `avg_spend / 100.0`, `app_sessions / 10.0`—matching `make_churn_dataset`!
- **Ask:**
  - Q: What happens if training scaled `avg_spend / 100` but serving forgets to divide by `100`? — A: Training-serving skew: the model receives out-of-distribution numbers and outputs nonsense with high confidence.
- **Done when:** candidates can narrate the 5-step inference pipeline.

### Beat 8.2 — Break It, Diagnose It (6 Classic DL Bugs)
- **Visual:** None (terminal + playground UI)
- **Say:** The instructor injects one fault at a time; candidates diagnose from evidence (loss curves, gradients, HTTP 500 tracebacks, predictions) before anyone fixes it.
- **Demo (run: agent):** run one fault at a time, let the room diagnose, then reveal and run `scripts/fix.sh`:
  ```bash
  scripts/break.sh lr-explosion      # evidence: loss jumps to inf/nan in a few epochs
  scripts/break.sh vanishing-grad    # evidence: layer 0 grad norm ~0.00000001 vs last layer
  scripts/break.sh data-leakage      # evidence: scaler mean includes shifted validation data
  scripts/break.sh missing-eval      # evidence: POST /predict/churn returns HTTP 500 BatchNorm error on batch=1
  scripts/break.sh shape-mismatch    # evidence: POST /predict/shape returns HTTP 500 Conv2d expected 4D, got 3D
  scripts/break.sh stale-checkpoint  # evidence: POST /predict/delivery returns wild hours; /models shows mae: 99.9
  scripts/fix.sh                     # restores healthy baseline
  ```
  **Point out (instructor answer key):**
  - `lr-explosion`: learning rate too high → lower LR or add gradient clipping.
  - `vanishing-grad`: deep Sigmoid saturates → use ReLU/GELU + BatchNorm/LayerNorm or residual connections.
  - `data-leakage`: normalization computed before train/val split → fit scalers on train split only.
  - `missing-eval`: `model.train()` left on during inference → BatchNorm fails on batch=1.
  - `shape-mismatch`: forgot `.unsqueeze(1)` channel dim → `(1, 28, 28)` instead of `(1, 1, 28, 28)`.
  - `stale-checkpoint`: untrained or mismatched `.pt` artifact deployed → verify checkpoint metrics & retrain.
- **Ask (per fault):**
  - Q: What is the evidence, which stage failed (data, architecture, training loop, or serving), and how do you fix it? — A: See key above.
- **Done when:** the room diagnoses at least 4 of 6 faults without hints.

### Beat 8.3 — Capstone Mini-Project
- **Visual:** NEW slide: "Mini-project brief: Add a new ShopSense predictor"
- **Say:** Each candidate or pair builds a small PyTorch model (e.g. predicting product return risk from 5 synthetic features), trains it with train/val split + `AdamW` + `BCEWithLogitsLoss`, saves `state_dict()`, writes 2 `pytest` tests, and exposes a `POST /predict/...` endpoint.
- **Done when:** deliverables and rubric are clear.

---

## Rubric (for the mini-project)
- Correct tensor shapes, `nn.Module` design, and loss function
- Proper train/val split (no data leakage) and `DataLoader`
- `model.eval()` and `torch.no_grad()` used at inference
- Clean `state_dict()` save/load and passing `pytest` tests

## Done-check
1. Narrate the end-to-end serving pipeline.
2. Diagnose at least 4 of 6 injected faults.
3. Submit the mini-project against the rubric.

## Clean-up
`scripts/fix.sh` or `scripts/setup.sh --reset`.

