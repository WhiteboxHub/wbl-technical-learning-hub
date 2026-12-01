# Module 7: The Repeatable 5-Step System Design Method

Story Anchor: **The Architectural Blueprint: How a master architect designs a skyscraper before laying a single brick: Requirements, Math, APIs, Data Model, and High-Level Design.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Master the industry-standard 5-step framework used in Staff/Principal System Design interviews.
- Perform real-time back-of-the-envelope calculations (QPS, bandwidth, storage over 5 years).
- Design clean RESTful and gRPC API contracts and database schemas.
- Identify single points of failure (SPOF) and proactively propose mitigation levers.

---

## 2. Interactive Teaching & Learning Beats
### Beat 7.1 — The 5-Step System Design Framework
- **Say:**
  - **Step 1: Scoping & Requirements (5 min):** Functional (what it does) vs Non-Functional (availability, latency, consistency, read-to-write ratio).
  - **Step 2: Back-of-the-Envelope Calculations (5 min):**
    - Daily Active Users (DAU) -> Read/Write QPS -> Storage per year -> Network Bandwidth.
    - Rule of thumb: 1 day ≈ 100,000 seconds (86,400).
    - 10M DAU with 10 reads/day = 100M reads/day ≈ 1,000 Read QPS.
  - **Step 3: API Design & Data Model (10 min):** Endpoints (`POST /api/shorten`, `GET /r/{code}`), schema fields, primary keys.
  - **Step 4: High-Level Architecture Diagram (15 min):** Drawing the boxes: Client -> CDN -> Load Balancer -> App Nodes -> Cache -> DB + Queue.
  - **Step 5: Deep Dive & Bottleneck Triage (10 min):** Handling scale, SPOFs, partitioning, rate limiting.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `python3 -c 'print(10_000_000 * 10 / 86400)'` | **Local Terminal** | Calculates instantaneous queries per second (QPS) based on 10M daily active users. |
| `python3 -c 'print(1_000_000 * 500 * 365 / 1e9)'` | **Local Terminal** | Calculates yearly storage growth in Gigabytes for 1M daily writes at 500 bytes per record. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `Interview candidate jumps straight to drawing boxes` | Skipping requirements clarification leads to building the wrong system. | Always enforce Step 1: Clarify functional and non-functional bounds before drawing a single box. |
| `Math paralysis during estimation` | Trying to use exact numbers (86,400) instead of engineer approximations (100,000). | Round aggressively: 86,400 -> 10^5 seconds. 1 KB -> 10^3 bytes. 1 TB -> 10^12 bytes. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: If a service handles 500 million writes per day, what is its average write QPS?**
- **Answer:** 500,000,000 / 100,000 = ~5,000 Write QPS (or 5,787 exact QPS using 86,400).

### Question 2
**Q: What is the peak QPS estimation formula commonly used in industry?**
- **Answer:** Peak QPS is typically estimated as 2x to 5x of average QPS.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
