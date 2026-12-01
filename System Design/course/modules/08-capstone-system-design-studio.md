# Module 8: Capstone Studio & Fault-Finding Workshop

Story Anchor: **The Grand City Inspection: Putting the entire city infrastructure to the test under real traffic, injecting chaos engineering faults, and defending architectural designs.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Architect, defend, and benchmark an end-to-end distributed system under load.
- Diagnose and remediate 4 real-world fault modes using deterministic break/fix scripts.
- Measure P50, P95, and P99 latency percentiles before and after architectural caching.
- Present a completed 1-page system architecture blueprint.

---

## 2. Interactive Teaching & Learning Beats
### Beat 8.1 — The Chaos Drills: 4 Real-World Failures
- **Say:**
  - In production, systems do not fail cleanly; they degrade under load.
  - We will inject 4 simulated production outages using `scripts/break.sh`:
    1. `redis-down`: Redis crashes; verify cache fallback to DB and observe latency rise.
    2. `db-bottleneck`: DB locked with 1.5s delay; observe how un-cached endpoints freeze.
    3. `rate-limit`: Gateway tightens to 1 r/m; verify HTTP 429 Too Many Requests response.
    4. `queue-backlog`: Worker paused; observe queue buffering without dropping writes.
- **Demo (run: agent):**
  ```bash
  # Run full automated smoke test
  ./scripts/smoke.sh
  
  # Inject fault 1: Redis Crash
  bash scripts/break.sh redis-down
  
  # Probe endpoint (should survive with fallback)
  curl -sI http://localhost:8080/r/smoke-test | grep X-Cache
  
  # Restore healthy baseline
  bash scripts/fix.sh
  ```
  **Point out:** The architecture survived the Redis outage because the code implemented graceful cache degradation.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `./scripts/smoke.sh` | **Local Terminal** | Runs complete 10-point end-to-end system verification suite. |
| `bash scripts/break.sh redis-down` | **Local Terminal** | Simulates cache crash and verifies database fallback resilience. |
| `bash scripts/break.sh queue-backlog` | **Local Terminal** | Simulates worker pause and tests asynchronous buffer queue resilience. |
| `bash scripts/fix.sh` | **Local Terminal** | Restores all containers, resets rate limits, and unpauses background workers. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `Load test shows high P99 latency (>1000ms)` | Cache misses forcing slow disk I/O on unindexed database columns. | Add database indexes on query keys and implement cache warming. |
| `Worker queue memory growing unbounded` | Producers generating messages faster than single worker can consume. | Scale worker process horizontally or increase thread concurrency. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: Why is P99 latency a better indicator of system health than average latency?**
- **Answer:** Average latency hides outliers. If 95% of requests take 5ms but 5% take 10 seconds, average latency looks fine (~500ms), but 1 in 20 customers experiences a broken website. P99 reflects the worst experience.

### Question 2
**Q: What is graceful degradation in distributed systems architecture?**
- **Answer:** The ability of a system to continue operating at reduced functionality or higher latency when a non-critical component (like Redis or recommendations) fails, rather than crashing entirely.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
