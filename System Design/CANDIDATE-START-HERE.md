# CANDIDATE START HERE: System Design Learning Guide

Welcome to the **System Design Track** (Scaling, Load Balancing, Caching, Queues, Database Scaling, Microservices & The 5-Step Method)!

This document is your **complete guide to navigating this folder**, setting up your local machine, running live experiments, and using your AI tutor (`practice-system-design`) every evening.

---

## 1. How This Folder is Structured

```
System Design/
├── CANDIDATE-START-HERE.md    # ← You are here: Your personal study roadmap
├── README.md                  # Stack overview and quick-start guide
├── candidate-state.md         # Your pre-configured progress & mastery tracker
│
├── docs/                      # Your Core References & Templates
│   ├── candidate-state-template.md # Template for your progress tracking file
│   ├── student-guide.md       # Cheat sheets: Math constants, latency rules, 5-step template
│   └── course-toc.md          # Syllabus breakdown for Modules 1 to 8
│
├── course/modules/            # 8 Standardized Hybrid Topic Modules (Readings & Exercises)
│   ├── 01-client-server-and-statelessness.md
│   ├── 02-load-balancing-and-routing.md
│   ├── 03-caching-and-staleness.md
│   ├── 04-message-queues-and-async-processing.md
│   ├── 05-database-scaling-and-storage.md
│   ├── 06-monolith-vs-microservices.md
│   ├── 07-repeatable-system-design-method.md
│   └── 08-capstone-system-design-studio.md
│
├── .agent/skills/             # AI Agents that coach you on your machine
│   ├── setup-candidate/       # Pre-flight workstation setup auditor
│   └── practice-system-design/# Quiz coach, design reviewer, hint ladder
│
├── scripts/                   # Runnable system design engineering tools
│   ├── setup.sh               # Starts local URL Shortener & Redis cluster
│   ├── load-test.sh           # Simulates concurrent traffic to test cache & scaling
│   ├── break.sh               # Injects simulated outages (redis-down, db-bottleneck, etc.)
│   ├── fix.sh                 # Restores clean baseline
│   └── smoke.sh               # 10-point health check
└── api/ & worker/ & gateway/  # The live codebase you inspect and scale
```

---

## 2. Laptop Setup (Day 0)

Before class begins, ensure your machine has the required tools:
1. **Docker Desktop** installed and running.
2. **Terminal** (Git Bash / WSL2 on Windows, Terminal on macOS/Linux).
3. **Curl** (`curl --version`).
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

AI agents reset context between sessions. Your **[`candidate-state.md`](file:///c:/Users/AI%20ML%20PC%20Ajmeer/Desktop/Course%20Restructure/wbl-technical-learning-hub/System%20Design/candidate-state.md)** is pre-created in this folder to track your journey throughout all 8 modules.
1. Open `candidate-state.md` and enter your name and target engineering role.
2. At the end of every evening study session with `practice-system-design`, your AI coach logs your hands-on exercise status and knowledge-check score directly into this file.
3. Bring any architecture design questions noted in your state file to the instructor during the next class session.

---

## 4. The 2-Hour Evening Routine

Every evening after class, complete the structured 5-step loop with the AI:

```
[ Step 1: Concept Review (30 min) ]
   ↓ Tell your agent: "Review Module [number] using The Growing City story."
[ Step 2: Hands-On Practice (45 min) ]
   ↓ Tell your agent: "practice system design: give me today's design drill. Hint ladder mode only."
[ Step 3: Architecture & Code Review (30 min) ]
   ↓ Tell your agent: "Review my 1-page system design for URL Shortener / Photo Sharing."
[ Step 4: Closed-Book Knowledge Check (15 min) ]
   ↓ Tell your agent: "Quiz me on today's module. One question at a time."
[ Step 5: State Update (5 min) ]
   ↓ Run scripts/fix.sh and update candidate-state.md.
```

---

## 5. Running Local System Design Experiments

Don't just memorize theory—run it live on your laptop:

### 1. Test Cache Acceleration (Corner Shop)
```bash
# 1st read: Cache MISS (queries DB, takes ~5-15ms)
curl -sI http://localhost:8080/r/wbl | grep -E "X-Cache|X-Response-Time"

# 2nd read: Cache HIT (served from Redis RAM, takes <2ms)
curl -sI http://localhost:8080/r/wbl | grep -E "X-Cache|X-Response-Time"
```

### 2. Test Horizontal Load Balancing across 3 Replicas
```bash
# Start in scaled mode
./scripts/setup.sh --scale

# Run 30 requests and see the Traffic Controller (Nginx) balance load
./scripts/load-test.sh http://localhost:8080/health 30
```

### 3. See What Happens When the Database Jams
```bash
# Start with no cache to simulate DB lock contention
./scripts/setup.sh --nocache

# Observe response latency increase by 200ms+
curl -sI http://localhost:8080/r/wbl | grep -E "X-Cache|X-Response-Time"

# Restore healthy baseline
./scripts/fix.sh
```

---

## 6. The Program Exit Gate: What "Done" Looks Like

At the end of this course, you will demonstrate:
1. **The 5-Step Method**: Write a one-page architecture for a **Photo-Sharing App (1M users)** covering functional scope, QPS/storage calculations, high-level sketch, bottlenecks, and defended trade-offs.
2. **Live Request Walkthrough**: Walk one request through client, load balancer, stateless app, cache, database, and background queue out loud.
3. **Incident Diagnosis**: Look at HTTP status codes and response headers to diagnose a cache outage (`redis-down`) vs. database lock bottleneck (`db-bottleneck`).
