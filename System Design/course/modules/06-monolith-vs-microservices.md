# Module 6: Monolith vs. Microservices: Honest Costs Both Ways

Story Anchor: **The Growing City: The giant department store where every department shares one cash register vs. a street of specialized shops, each managing their own inventory, cash register, and suppliers.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Evaluate Monolithic vs Microservices architectures with honest operational trade-offs.
- Understand Conway's Law: team structure dictates software architecture.
- Identify the hidden operational taxes of microservices: network latency, distributed tracing, and data consistency.
- Design clear service boundaries using Domain-Driven Design (DDD) bounded contexts.

---

## 2. Interactive Teaching & Learning Beats
### Beat 6.1 — Honest Trade-Offs: The Operational Tax
- **Say:**
  - A monolith is not an anti-pattern. A well-structured monolith has single-binary deployment, zero network latency between calls, and trivial ACID transactions.
  - Microservices do not solve code quality; they solve **organizational scaling bottlenecks** (Conway's Law) when hundreds of engineers block each other on deploys.
  - The Microservices Tax:
    1. Distributed network latency replacing in-memory function calls.
    2. Eventual consistency replacing ACID transactions (Sagas vs 2PC).
    3. Operational complexity: Requires API gateways, service discovery, distributed tracing (Jaeger/Zipkin), and Kubernetes.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `docker compose ps` | **Local Terminal** | Lists microservices components (gateway, api, worker, redis, db) and active network bridges. |
| `curl -s http://localhost:8080/metrics` | **Gateway (:8080)** | Inspects cross-service latency and request throughput telemetry. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `Cascading failure across services` | One failing downstream service causes upstream callers to exhaust connection pools. | Implement Circuit Breaker pattern (Resilience4j / Envoy) to fail fast when downstream is degraded. |
| `Distributed transaction inconsistency` | Service A succeeds but Service B fails mid-checkout. | Use the Saga Pattern (choreographed or orchestrated compensating transactions) to roll back state. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is Conway's Law?**
- **Answer:** 'Organizations which design systems are constrained to produce designs which are copies of the communication structures of these organizations.' — Melvin Conway

### Question 2
**Q: Why is starting with microservices on Day 1 often a mistake for early-stage startups?**
- **Answer:** Early startups don't know their domain boundaries yet. Premature microservices incur massive distributed systems overhead without having the engineering headcount to justify it.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
