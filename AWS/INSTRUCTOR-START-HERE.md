# INSTRUCTOR START HERE: AWS Course Runbook

Welcome! This document is the **single point of orientation for any instructor** teaching the **AWS Track** in the Whitebox Learning Agentic AI Engineering Program.

Whether you are using **Antigravity, Claude Code, OpenAI Codex, Cursor**, or standard terminal CLI, this guide explains how the course is structured and delivered.

---

## 1. The Core Teaching Sequence (Modules 01–12)

```
[ Module 01: The Cloud Model & Shared Responsibility ]
   ├── Intro: The Promise (10 min): "Tonight you get the keys to a rented workshop in the cloud..."
   ├── State Safety Rules (Part A) before any login.
   └── The Estate First: Regions & AZs, Security OF vs IN the Cloud.
              ↓
[ Module 02: IAM: Users, Roles, Policies & Least Privilege ]
   ├── The Badge Office: Badges over keys; read real policies line by line.
   └── Kill the misconception: "My key in code is fine for practice" (#1 breach pattern).
              ↓
[ Module 03: EC2 Compute & Lifecycle ]
   └── The Rented Workbench: Launch, connect (SSH/SSM), stop vs terminate.
              ↓
[ Module 04: Amazon S3 Storage & Access Control ]
   └── The Storage Lockers: Globally unique bucket names, objects, bucket policies.
              ↓
[ Module 05: VPC in One Diagram & Network Security ]
   └── The Walled Perimeter in ONE clean diagram: Public/Private subnets, IGW, SGs vs NACLs.
              ↓
[ Module 06: EKS Placed in the Picture ]
   └── Managed Kubernetes: "Friday's tool, tonight's map reference" (AWS runs the control plane).
              ↓
[ Module 07: Centrepiece Lab: App Deployment (IAM + EC2 + S3) ]
   └── Deploy simple app on EC2 with IAM Role reading/writing S3 with ZERO stored keys.
              ↓
[ Module 08: Cost Management, Safety Rules & Teardown Protocol ]
   └── Narrate teardown as a core engineering skill; verify 0 orphan resources remaining.
              ↓
[ Modules 09–12: Advanced Scale, Databases & Production Capstone ]
   ├── Module 09: High Availability: ALB & Auto Scaling Groups
   ├── Module 10: Managed Cloud Databases: Amazon RDS & DynamoDB
   ├── Module 11: Cloud Observability: Amazon CloudWatch & AWS CloudTrail
   └── Module 12: Production Capstone: Multi-Tier Architecture & Break/Fix Chaos Engineering
```

---

## 2. Quick Navigation: Where Everything Lives

```
AWS/
├── INSTRUCTOR-START-HERE.md   # ← You are here: Master instructor manual
├── CANDIDATE-START-HERE.md    # Candidate orientation manual
├── candidate-state.md         # Candidate progress & mastery tracker
├── instructor-steps.md        # Step-by-step classroom delivery timeline
├── README.md                  # Stack overview and quick-start summary
│
├── .agent/skills/             # The Behavioral Engine (4 Operational Skills)
│   ├── teach-aws-class/       # In-class instructor co-pilot & live demo runner
│   ├── practice-aws/          # Post-class student tutor & hint ladder
│   ├── setup-aws-class/       # Environment health check & LocalStack verifier
│   └── setup-candidate/       # Pre-class candidate workstation verification
│
├── course/modules/            # The Content (12 Standardized Topic Modules)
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
├── docs/                      # Reference documents & guides
│   ├── candidate-state-template.md # Student memory file template
│   ├── class-day-quickstart.md     # 5-minute pre-class cheat sheet
│   ├── instructor-guide.md         # Pedagogical guide & story anchors
│   ├── student-guide.md            # AWS CLI cheatsheet, IAM policies, and teardown SOP
│   └── course-toc.md               # Complete syllabus breakdown
│
├── app/                       # Live Python API using Boto3 + S3 integration
└── scripts/                   # Automated orchestration & incident injection scripts
    ├── setup.sh & smoke.sh         # Stack lifecycle & 10-point assertion test
    ├── break.sh                    # Injects 4 live cloud fault modes
    ├── fix.sh                      # Cleans faults and restores healthy baseline
    └── teardown.sh                 # Complete zero-cost teardown
```

---

## 3. How to Teach with the AI Co-Pilot (`teach-aws-class`)

### Step 1: Open the Course Directory
In your coding agent, open this specific folder:
```bash
wbl-technical-learning-hub/AWS
```

### Step 2: Set Up the Environment
In your agent chat, type:
> **"set up the class"** (or run `./scripts/setup.sh` in the terminal)

The agent executes `setup-aws-class`:
1. Validates Docker Desktop and AWS CLI.
2. Checks ports `4566` (LocalStack) and `8000` (Demo API).
3. Launches local emulation containers and runs `scripts/smoke.sh` (10 automated verifications).
4. Outputs **`[READY]`** with active endpoints.

### Step 3: Begin Teaching a Module
In your agent chat, type:
> **"teach module 1"** (or `"teach iam"`, `"teach module 7"`, etc.)

The `teach-aws-class` skill activates:
1. Loads the module file directly from `course/modules/01-cloud-model-and-shared-responsibility.md`.
2. Displays the overview (Objectives, Total Steps, Estimated Duration, Story Hook).
3. Walks the module **step by step**.

---

## 4. In-Class Voice / Text Controls

| You Say | What the Agent Does |
|---|---|
| `next` | Moves to the next teaching step (talking points, whiteboard cue) |
| `back` | Steps back to the previous step |
| `live demonstration` / `demo` | Executes the active step's live demonstration immediately in the terminal |
| `repeat` | Re-executes the live demo commands or re-tests endpoints |
| `answer` / `answer [n]` | Reveals the answer to question N (or all questions) |
| `break [n]` | Runs `scripts/break.sh [n]` (1–4) to inject a live incident for students to debug |
| `fix [n]` | Runs `scripts/fix.sh [n]` to restore a clean environment |
| `teardown` | Runs `scripts/teardown.sh` to execute the zero-orphan teardown |
