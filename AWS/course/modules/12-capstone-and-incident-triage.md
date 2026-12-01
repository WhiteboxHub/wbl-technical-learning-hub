# Module 12: Production Capstone: Multi-Tier Resilient System & Incident Triage

Story Anchor: **The Grand Workshop Inspection & The Packing Day: End-to-end multi-tier architecture defense, simulated black-friday chaos injection, and the final zero-orphan teardown.**  
Duration: 20 min Architecture + 60 min Break/Fix Drill + 30 min Teardown

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Architect, verify, and defend an end-to-end 3-tier resilient cloud architecture.
- Diagnose and remediate 4 real-world failure modes using deterministic break/fix scripts.
- Execute the 5-stage zero-orphan teardown leaving 0 billable assets running.
- Pass the final course architectural review.

---

## 2. Interactive Teaching & Learning Beats
### Beat 12.1 — The Multi-Tier Capstone Architecture
- **Say:**
  - This capstone combines all 11 previous modules into a single production-grade system:
    - Custom VPC with Public & Private Subnets across 2 AZs.
    - Application Load Balancer handling inbound public traffic.
    - Auto Scaling EC2 fleet running in private subnets with IAM roles.
    - Amazon S3 bucket storing static assets.
    - Managed persistence tier with CloudWatch alarms.
- **Demo (run: agent):**
  ```bash
  # Execute full architecture smoke test
  ./scripts/smoke.sh
  ```
  **Point out:** 10/10 assertions pass. Architecture is healthy.

---

### Beat 12.2 — Chaos Engineering: The 4 Break/Fix Drills
- **Say:**
  - We will inject 4 simulated production outages:
    1. Security Group Inbound Blackout.
    2. Compute Host Crash.
    3. Storage IAM Permission Revocation.
    4. Database Credential Desync.
- **Demo (run: agent):**
  ```bash
  # Run break scenario 1
  bash scripts/break.sh 1
  
  # Diagnose and fix
  bash scripts/fix.sh 1
  
  # Re-verify
  ./scripts/smoke.sh
  ```
  **Point out:** We diagnose using HTTP status codes and CloudWatch, restore using least privilege, and prove recovery.

---

### Beat 12.3 — The Final Zero-Orphan Teardown
- **Say:**
  - Complete the final lease handover.
- **Demo (run: agent):**
  ```bash
  ./scripts/teardown.sh
  ```
  **Point out:** Spotless empty slab. Zero billing liability confirmed.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `./scripts/smoke.sh` | **Local Terminal** | Executes full multi-tier architectural assertion test suite. |
| `bash scripts/break.sh <1-4>` | **Local Terminal** | Injects deterministic fault modes for candidate diagnostic triage. |
| `bash scripts/fix.sh <1-4>` | **Local Terminal** | Applies architectural fixes and restores production health baseline. |
| `./scripts/teardown.sh` | **Local Terminal** | Automates 5-stage dependency-ordered zero-orphan infrastructure deletion. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `SmokeTestFailed: HTTP 502 returned` | ALB cannot establish connection to backend target group. | Inspect target group health and verify web server daemon is active. |
| `BreakScriptPermissionDenied: Execution blocked` | Scripts lack executable permissions in git shell. | Run `chmod +x scripts/*.sh` before executing. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: Explain the full journey of an HTTP GET request in a 3-tier AWS architecture.**
- **Answer:** Client -> Route 53 DNS -> Internet Gateway -> Public ALB (Multi-AZ) -> Stateful Security Group -> Private EC2 Instance -> IAM Role -> S3/RDS -> Response returned through stateful connection.

### Question 2
**Q: What are the 5 essential stages of a zero-orphan cloud teardown?**
- **Answer:** 1. Load Balancers & Target Groups, 2. Auto Scaling & Compute Instances, 3. Databases & S3 buckets, 4. NAT Gateways & Elastic IPs, 5. VPC & Subnets.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
