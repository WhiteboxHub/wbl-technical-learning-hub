# Module 3: Caching and Cache Strategies

Story Anchor: **The Growing City: The city warehouse is 20 miles away. Every time a resident needs milk or bread, driving to the warehouse causes massive traffic. The solution: a corner shop (Cache) that keeps the most frequently bought goods right in the neighborhood.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain the purpose of caching: reducing latency and offloading database pressure.
- Contrast Cache-Aside, Read-Through, Write-Through, and Write-Back patterns.
- Understand the two hardest problems: Staleness and Cache Invalidation.
- Prevent cache stampedes (thundering herd) using Time-To-Live (TTL) and warming.

---

## 2. Interactive Teaching & Learning Beats
### Beat 3.1 — The Corner Shop: Latency & Read Offloading
- **Slides:** Memory Hierarchy & Latency Numbers (RAM ~100ns vs SSD ~100μs vs DB ~10ms).
- **Say:**
  - Reading from RAM (Redis) is 1,000x to 100,000x faster than reading from disk or making a remote DB query.
  - 80/20 Rule (Pareto Principle): In most systems, 80% of reads target 20% of popular data (e.g., viral URLs, trending tweets, homepage catalog).
  - Caching protects the database from crashing under read traffic.
- **Demo (run: agent):**
  ```bash
  # 1st request: Cache MISS (must query DB and populate Redis)
  curl -sI http://localhost:8080/r/wbl | grep -E "X-Cache|X-Response-Time"
  # 2nd request: Cache HIT (served directly from Redis memory)
  curl -sI http://localhost:8080/r/wbl | grep -E "X-Cache|X-Response-Time"
  ```
  **Point out:** `X-Cache: MISS` on first read vs `X-Cache: HIT` on subsequent reads, with response time dropping drastically.
- **Ask:**
  - Q: Why not cache every single piece of data in RAM?
  - A: RAM is expensive and limited in capacity compared to disk storage. You only cache hot, frequently accessed data.
- **Done when:** Candidates can explain the speedup and purpose of memory caching.

---

### Beat 3.2 — Caching Patterns: Cache-Aside vs Write-Through
- **Slides:** Flowcharts: Cache-Aside (Lazy Loading) vs Write-Through vs Write-Back.
- **Say:**
  - **Cache-Aside:** App queries cache. If miss, queries DB, then writes to cache. Only caches what is requested.
  - **Write-Through:** App writes to cache AND DB simultaneously. Data in cache is always fresh, but write latency is higher.
  - **Write-Back (Write-Behind):** App writes only to cache; cache asynchronously writes to DB in background. Blazing fast writes, but risk of data loss if cache crashes before flush.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `curl -sI http://localhost:8080/r/wbl` | **Gateway (:8080)** | Probes URL resolver to observe cache MISS on initial lookup and cache HIT on subsequent lookups. |
| `docker compose exec redis redis-cli keys '*'` | **Redis (:6379)** | Directly inspects in-memory key namespace inside the Redis container. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `Cache always reports MISS` | Redis connection string invalid or key TTL set to 0 seconds. | Inspect Redis connection in app logs using `docker compose logs api`. |
| `Cache Stampede / Thundering Herd` | Popular key expires under heavy load, causing 10,000 concurrent requests to hit DB simultaneously. | Implement probabilistic early expiration (XFetch) or mutex locking on cache misses. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the famous quote regarding computer science challenges and caching?**
- **Answer:** 'There are only two hard things in Computer Science: cache invalidation and naming things.' — Phil Karlton

### Question 2
**Q: What is a cache stampede (thundering herd problem)?**
- **Answer:** When a hot cached key expires and hundreds of concurrent incoming requests simultaneously detect a cache miss and overwhelm the backend database at the exact same millisecond.

### Question 3
**Q: What is the difference between LRU (Least Recently Used) and LFU (Least Frequently Used) cache eviction?**
- **Answer:** LRU discards the item that has not been accessed for the longest time. LFU discards the item that has the lowest access count.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
