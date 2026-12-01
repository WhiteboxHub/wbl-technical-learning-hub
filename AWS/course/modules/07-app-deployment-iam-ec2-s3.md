# Module 07: Centrepiece Lab: Deploying a Simple App on EC2 (IAM + EC2 + S3 Integration)

Story Anchor: **The Full Integration: Launching the workbench, booting the app, connecting to the storage locker using an IAM badge, and proving zero stored keys.**  
Duration: 10 min Context + 50 min Live End-to-End Build + 30 min Verification

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Execute the end-to-end integration: EC2 + IAM Instance Profile + Amazon S3 + FastAPI App.
- Verify that the application interacts with S3 without ANY AWS access keys on the instance.
- Demonstrate permission enforcement by revoking the IAM policy and watching the app fail live.
- Prove complete end-to-end cloud architecture integration.

---

## 2. Interactive Teaching & Learning Beats
### Beat 7.1 — The Centrepiece Architecture: Zero-Key Production Deployment
- **Show:** The Integration Blueprint:
  `Client Browser -> Port 8000 -> EC2 Web App -> Attached IAM Role -> Amazon S3 Storage Bucket`
- **Say:**
  - This is the moment everything comes together: Identity (IAM), Compute (EC2), and Storage (S3).
  - The application reads and writes data to an S3 bucket, but if an attacker breaks into the EC2 instance, **they will find zero keys in the code, zero keys in config files, and zero keys in environment variables**.
- **Demo (run: agent):**
  ```bash
  # Step 1: Start local emulation stack and demo app
  ./scripts/setup.sh
  
  # Step 2: Run automated end-to-end smoke test
  ./scripts/smoke.sh
  ```
  **Point out:** The smoke test automatically validates:
  1. EC2 / App container running and healthy.
  2. S3 bucket created and writable.
  3. IAM role attached and generating temporary STS tokens.
  4. App reading and writing objects seamlessly.

---

### Beat 7.2 — Proving Security Enforcement: Live Invalidation
- **Say:**
  - "Never trust an architectural claim until you break it live."
  - We will inject an IAM permission fault using `scripts/break.sh 3`.
  - The application will immediately throw `AccessDenied (403)` when attempting to upload an asset.
- **Demo (run: agent):**
  ```bash
  # Break S3 permissions
  bash scripts/break.sh 3
  
  # Probe health endpoint (should reflect storage degradation)
  curl -s http://localhost:8000/health || echo "Storage access degraded as expected!"
  
  # Restore permissions
  bash scripts/fix.sh 3
  
  # Re-verify healthy state
  ./scripts/smoke.sh
  ```
  **Point out:** We broke the IAM policy and the cloud security boundary held firm. We restored the policy and the application healed instantly.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `./scripts/setup.sh` | **Local Terminal** | Launches the containerized EC2 and LocalStack AWS environment. |
| `./scripts/smoke.sh` | **Local Terminal** | Runs 10 automated assertions validating EC2 compute, S3 persistence, and IAM STS token exchange. |
| `bash scripts/break.sh 3` | **Local Terminal** | Injects IAM permission fault mode to demonstrate live cloud security enforcement. |
| `bash scripts/fix.sh 3` | **Local Terminal** | Remediates IAM permission boundary and restores healthy application status. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `ConnectionRefused: Port 8000 not responding` | Demo API container failed to start or Docker is inactive. | Verify Docker Desktop is running and run `docker compose up -d --build`. |
| `AccessDenied: AWS STS role cannot assume policy` | IAM instance profile trust policy does not permit EC2 service assumption. | Verify `Statement[0].Principal.Service` is set to `ec2.amazonaws.com`. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: How does an application running on EC2 get credentials to call the S3 API when no access keys are saved in its code?**
- **Answer:** The application uses the AWS SDK (Boto3), which automatically queries the EC2 Instance Metadata Service (IMDSv2) to fetch short-lived temporary STS credentials provided by the attached IAM Instance Profile.

### Question 2
**Q: What happens to an application's S3 uploads when an IAM administrator revokes its attached policy?**
- **Answer:** Subsequent S3 API calls immediately fail with `403 AccessDenied`. No server reboot is necessary; IAM evaluates policy changes in real time.

### Question 3
**Q: Why is this 3-tier integration pattern (EC2 + Role + S3) the foundation of AWS Solutions Architecture?**
- **Answer:** It completely separates compute from persistent storage, eliminates hardcoded secrets, and scales each layer independently.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
