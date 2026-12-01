# Module 5: The Database as the Usual Bottleneck

Story Anchor: **The Growing City: The municipal land registry office has one central ledger book. Even if you hire 100 clerks (stateless web servers), they all queue up at the single book. The book is the bottleneck.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain why the database is almost always the ultimate bottleneck in distributed systems.
- Compare Read Replicas (scaling reads) with Database Sharding (scaling writes).
- Contrast SQL (ACID consistency) with NoSQL (Horizontal scale, BASE).
- Understand the CAP Theorem and practical PACELC trade-offs.

---

## 2. Interactive Teaching & Learning Beats
### Beat 5.1 — The Ledger Bottleneck: Reads vs Writes
- **Say:**
  - Stateless app servers are easy to scale: just launch more containers.
  - Databases are hard to scale because state requires disk I/O, lock contention, and ACID consistency guarantees.
  - Scaling Reads: **Read Replicas**. One Primary writes; multiple secondary replicas replicate data asynchronously for read traffic.
  - Scaling Writes: **Horizontal Partitioning (Sharding)**. Splitting database tables across multiple physical database instances by a Shard Key (e.g. `user_id % 4`).
- **Demo (run: agent):**
  ```bash
  # Inject artificial DB locking and slow disk I/O
  bash scripts/break.sh db-bottleneck
  # Measure latency spike
  time curl -s http://localhost:8080/r/smoke-test >/dev/null
  # Restore healthy DB performance
  bash scripts/fix.sh
  ```
  **Point out:** Notice how a slow database immediately cascades back to freeze the entire application tier.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `bash scripts/break.sh db-bottleneck` | **Local Terminal** | Injects artificial 1.5s query delay and locking to demonstrate database starvation. |
| `bash scripts/fix.sh` | **Local Terminal** | Clears database lock fault and restores sub-10ms response baseline. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `FATAL: remaining connection slots are reserved` | Application replicas opened more database connections than max_connections allows. | Deploy connection pooling (PgBouncer) between app nodes and the database. |
| `Replication lag causing dirty reads` | Read replica is trailing behind the Primary database by several seconds. | Route critical read-after-write operations to the Primary database instead of replicas. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the CAP Theorem in distributed data systems?**
- **Answer:** A distributed data store can simultaneously provide at most two out of three guarantees: Consistency (every read receives most recent write), Availability (every non-failing node returns a response), and Partition Tolerance (system continues operating despite network packet loss). In practice, network partitions cannot be avoided, so systems must choose between CP and AP.

### Question 2
**Q: What is the difference between vertical partitioning and horizontal sharding?**
- **Answer:** Vertical partitioning splits tables by columns (e.g. putting user login in one DB and user profile blobs in another). Horizontal sharding splits a single table's rows across multiple servers using a shard key.

### Question 3
**Q: What is replication lag in read-replica setups?**
- **Answer:** The delay between when a write commits on the primary database and when that change is replicated and visible on the read replica.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
