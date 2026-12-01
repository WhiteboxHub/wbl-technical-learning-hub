# CANDIDATE START HERE: AWS Cloud Architecture Learning Guide

Welcome to the **AWS Cloud Architecture Track** (The Cloud Model, IAM, EC2, S3, VPC, EKS, Application Deployment, Cost & Teardown)!

This document is your **complete guide to navigating this folder**, setting up your local machine, running live experiments, and using your AI tutor (`practice-aws`) every evening.

---

## 1. How This Folder is Structured

```
AWS/
├── CANDIDATE-START-HERE.md    # ← You are here: Your personal study roadmap
├── README.md                  # Stack overview and quick-start guide
├── candidate-state.md         # Your personal progress & mastery file
│
├── docs/                      # Your Core References & Templates
│   ├── candidate-state-template.md # Template for your progress tracking file
│   ├── student-guide.md       # Cheat sheets: AWS CLI, IAM Policies, Teardown SOP
│   └── course-toc.md          # Complete syllabus breakdown for Modules 01 to 12
│
├── course/modules/            # 12 Topic Modules in Pedagogical Order
│   ├── 01-cloud-model-and-shared-responsibility.md
│   ├── 02-iam-least-privilege-and-security.md
│   ├── 03-ec2-compute-and-lifecycle.md
│   ├── 04-s3-object-storage-and-access-control.md
│   ├── 05-vpc-in-one-diagram.md
│   ├── 06-eks-placed-in-the-picture.md
│   ├── 07-app-deployment-iam-ec2-s3.md
│   ├── 08-cost-safety-and-teardown.md
│   ├── 09-alb-load-balancing-and-auto-scaling.md
│   ├── 10-managed-databases-rds-and-dynamodb.md
│   ├── 11-cloud-observability-cloudwatch-and-cloudtrail.md
│   └── 12-capstone-and-incident-triage.md
│
├── .agent/skills/             # AI Agents that coach you on your machine
│   ├── setup-candidate/       # Pre-flight workstation setup auditor
│   └── practice-aws/          # Evening coach, 4-rung hint ladder & quiz master
│
├── scripts/                   # Runnable cloud engineering tools
│   ├── setup.sh               # Starts LocalStack offline lab environment
│   ├── smoke.sh               # 10-point health check
│   ├── break.sh               # Injects simulated cloud outages (Scenarios 1-4)
│   ├── fix.sh                 # Restores healthy baseline
│   └── teardown.sh            # 5-Stage Zero-Orphan Teardown
└── app/                       # The live FastAPI service you package and deploy
```

---

## 2. Laptop Setup (Day 0)

Before class begins, ensure your machine has the required tools:
1. **Docker Desktop** installed and running.
2. **Terminal** (Git Bash / WSL2 on Windows, Terminal on macOS/Linux).
3. **AWS CLI v2** (`aws --version`).
4. **Python 3.10+** (`python --version`).

### Automated Setup Verification
Open this folder in your coding agent (Antigravity, Claude Code, Cursor) and type:
> **"set up my environment"**

Or run in your terminal:
```bash
./scripts/setup.sh
```
When it finishes with `[READY]`, your machine is fully verified!

---

## 3. Your Personal Memory: `candidate-state.md`

AI agents reset context between sessions. Your **[`candidate-state.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/AWS/candidate-state.md)** is pre-created in this folder to track your journey throughout all 12 modules.
1. Open `candidate-state.md` and enter your name and target cloud role.
2. At the end of every evening study session with `practice-aws`, your AI coach logs your hands-on exercise status and knowledge-check score directly into this file.
3. Bring any questions noted in your state file to the instructor during the next class session.

---

## 4. The 2-Hour Evening Routine

Every evening after class, complete the structured 5-step loop with the AI:

```
[ Step 1: Module Review (30 min) ]
   ↓ Tell your agent: "Review Module [number] using The Rented Workshop story."
[ Step 2: Hands-On Practice (45 min) ]
   ↓ Tell your agent: "practice aws: give me today's scenario task. Hint ladder mode only."
[ Step 3: Security & Code Review (30 min) ]
   ↓ Tell your agent: "Review my IAM policy and infrastructure CLI commands for least privilege."
[ Step 4: Closed-Book Knowledge Check (15 min) ]
   ↓ Tell your agent: "Quiz me on today's module. One question at a time."
[ Step 5: Teardown & Daily State Update (5 min) ]
   ↓ Run scripts/teardown.sh and update candidate-state.md.
```

---

## 5. The Golden Cloud Security Rules
* Never put AWS Access Keys or Secret Keys in any code, config file, or Git commit.
* Always check `scripts/teardown.sh` or the AWS console after a lab to ensure no billable instances, load balancers, or storage volumes remain.
