# Capstone Live Demo Runbook: Opening Night

> **"This afternoon nobody presents slides about a deployment. You deploy, live, and the room places orders."**

This runbook gives you the exact chronological commands, keystrokes, and expected terminal outputs to execute during your live capstone demo.

---

## 1. Pre-Flight Preparation (5 Minutes Before Stage)
Ensure terminal window is clean and legible.

```bash
# Verify working directory
cd "project path"

# Clean any existing background containers
docker compose down -v 2>/dev/null || true
```

---

## 2. Stage-by-Stage Live Demo Execution

### Act 1: The Agile Board & Architecture (1 Minute)
1. Point observers to [PROJECT_BOARD.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/PROJECT_BOARD.md) and [ARCHITECTURE.md](file:///c:/Users/VISHNU%20VARDHAN%20REDDY/capstone%20project/ARCHITECTURE.md).
2. **Spoken Cue**: *"Here is our Week 1 story arc: From Monday's blueprint and Jira sprint board, Tuesday's caching city, Wednesday's rented workshop, Thursday's shipping container, to Friday's fully-staffed restaurant ready for Opening Night."*

---

### Act 2: Clean Automated Testing (30 Seconds)
Run the test suite live to prove code health and contract enforcement:

```bash
python -m pytest tests/ -v
```

**Expected Output**:
```
collected 13 items
tests/test_api.py::test_root_endpoint PASSED
tests/test_api.py::test_liveness_probe PASSED
tests/test_api.py::test_readiness_probe PASSED
...
tests/test_resilience.py::test_opening_night_traffic_burst PASSED
======================= 13 passed in 0.75s =======================
```

---

### Act 3: Container Build & Verification (1 Minute)
Build the clean multi-stage Docker container live without cache:

```bash
docker build -t bistro-api:latest .
```

**Expected Highlights**:
- Multi-stage build executes (Stage 1 `builder`, Stage 2 `runtime`).
- User created: `appuser` (UID 10001) – non-root security.
- Image tagged cleanly as `bistro-api:latest`.

---

### Act 4: Live Deployment (1 Minute)

#### Option A: Docker Compose Deployment (Local / Fallback)
```bash
docker compose up -d
```

#### Option B: Kubernetes Cluster Deployment (Target Cluster)
```bash
kubectl apply -k k8s/
kubectl rollout status deployment/bistro-api-deployment -n bistro-production --timeout=60s
```

---

### Act 5: Health & Readiness Probe Verification (1 Minute)
Run the automated pre-flight health script:

```bash
python scripts/health_check.py
```

**Expected Output**:
```
=================================================================
  CAPSTONE PRE-DEMO HEALTH CHECK
  Target: http://localhost:8000
=================================================================
 [PASS] Liveness Probe (Chef Breathing) (http://localhost:8000/healthz/live) -> Status: 200
        Anchor: The Chef is Breathing
 [PASS] Readiness Probe (Kitchen Prepped) (http://localhost:8000/healthz/ready) -> Status: 200
        Anchor: The Kitchen is Prepped
 [PASS] System Diagnostics (http://localhost:8000/healthz) -> Status: 200
 [PASS] Menu Cache Retrieval (http://localhost:8000/api/v1/menu) -> Status: 200
 [PASS] Live Kitchen Stats (http://localhost:8000/api/v1/stats) -> Status: 200
-----------------------------------------------------------------
  [SUCCESS] All health checks passed. Environment is STABLE.
=================================================================
```

---

### Act 6: The Audience Places Orders (2 Minutes)
Invite an observer or evaluator in the room to specify an order:

```bash
# Order placed by audience member
curl -X POST http://localhost:8000/api/v1/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "CEO Observer",
    "table_number": 1,
    "items": [
      {"item_id": "item-01", "quantity": 1, "special_instructions": "Medium rare"},
      {"item_id": "item-05", "quantity": 1}
    ]
  }'
```

**Live Simulated Traffic Surge**:
```bash
python scripts/demo_traffic.py --count 5
```

**View Live Restaurant Telemetry**:
```bash
curl -s http://localhost:8000/api/v1/stats | jq .
# Or on Windows PowerShell:
# (Invoke-RestMethod http://localhost:8000/api/v1/stats) | ConvertTo-Json
```

---

### Act 7: Clean Teardown Verification (1 Minute)
Execute the automated cleanup script to prove zero lingering cloud costs:

```bash
# On Linux / macOS
bash scripts/teardown.sh

# On Windows PowerShell
powershell -ExecutionPolicy Bypass -File scripts/teardown.ps1
```

**Terminal Proof**:
- Kubernetes namespace deleted.
- Local containers and networks destroyed.
- AWS CLI queries confirm `0` running instances and `0` remaining demo buckets.
