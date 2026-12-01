# Module 2: Load Balancing and Traffic Routing

Story Anchor: **The Growing City: The traffic junction at the entrance of the city is gridlocked. A traffic controller (Load Balancer) stands at the roundabout, directing vehicles across open parallel avenues.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain the role of a Load Balancer (Reverse Proxy) as the entry point to horizontal scaling.
- Compare Layer 4 (Transport) vs. Layer 7 (Application) load balancing.
- Evaluate load balancing algorithms: Round Robin, Least Connections, and IP Hash.
- Understand active/passive health checks and graceful failover.

---

## 2. Interactive Teaching & Learning Beats
### Beat 2.1 — What a Load Balancer Does
- **Slides:** Diagram: Clients -> Load Balancer -> Pool of Stateless Servers.
- **Say:**
  - A load balancer acts as a reverse proxy sitting between the internet and internal servers.
  - Responsibilities:
    1. Distributes incoming requests across healthy worker instances.
    2. Prevents any single server from becoming overwhelmed.
    3. Provides a single public IP/domain while hiding internal infrastructure.
    4. Terminates SSL/TLS and enforces security rate limits at the edge.
- **Demo (run: agent):**
  ```bash
  cat gateway/nginx.scale.conf | grep -A 5 "upstream backend_servers"
  ```
  **Point out:** The upstream pool definition referencing `api-1:8000`, `api-2:8000`, `api-3:8000`.
- **Ask:**
  - Q: What happens if an app server dies when behind a load balancer?
  - A: The load balancer stops routing traffic to the failed node and redirects incoming requests to healthy instances.
- **Done when:** Candidates can describe the 4 core duties of a load balancer.

---

### Beat 2.2 — Balancing Algorithms
- **Slides:** Algorithm Comparison Table (Round Robin, Least Connections, IP Hash / Consistent Hashing).
- **Say:**
  - **Round Robin**: Requests go in circular order: 1 -> 2 -> 3 -> 1. Ideal when requests take similar processing time.
  - **Least Connections**: Request goes to the server currently handling the fewest active connections. Ideal for long-lived connections (e.g. file uploads, WebSocket streams).
  - **IP Hash / Source Hashing**: Hashes client IP to assign them consistently to the same server (used for sticky sessions when an app is regrettably stateful).
- **Demo (run: agent):**
  ```bash
  ./scripts/load-test.sh http://localhost:8080/health 15
  ```
  **Point out:** The requests distribute evenly across `replica-node-1`, `replica-node-2`, and `replica-node-3`.
- **Ask:**
  - Q: If request processing time varies wildly (some take 10ms, some take 5 seconds), which algorithm is better than Round Robin?
  - A: Least Connections, because Round Robin might pile slow jobs onto an already struggling server.
- **Done when:** Candidates justify algorithm choice for variable vs uniform workloads.

---

### Beat 2.3 — L4 vs. L7 Load Balancing
- **Slides:** OSI Layers Diagram: Transport (L4) vs Application (L7).
- **Say:**
  - **Layer 4 (Transport / TCP/UDP):** Routes raw network packets based on IP and port. It cannot read HTTP headers, URLs, or cookies. Extreme speed, low CPU overhead.
  - **Layer 7 (Application / HTTP/HTTPS):** Inspects the HTTP request. Can route `/api` to one cluster and `/static` to another; can terminate TLS and inspect authorization headers.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `cat gateway/nginx.scale.conf` | **Local Terminal** | Inspects Nginx upstream block and reverse proxy routing configuration. |
| `./scripts/load-test.sh http://localhost:8080/health 15` | **Gateway (:8080)** | Sends concurrent traffic through load balancer to observe real-time round-robin distribution. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `502 Bad Gateway from Nginx` | All upstream application servers are offline or crashed. | Check backend API logs using `docker compose logs api`. |
| `Traffic sticking to one node unevenly` | Upstream configuration has `ip_hash` enabled or keepalive connections are pinned. | Verify load balancing directive is set to round-robin or least_conn in Nginx config. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the difference between a forward proxy and a reverse proxy?**
- **Answer:** A forward proxy sits in front of clients and acts on their behalf (e.g., corporate web filter). A reverse proxy sits in front of servers and acts on behalf of the application (e.g., load balancer, API gateway).

### Question 2
**Q: When would you choose Layer 4 load balancing over Layer 7?**
- **Answer:** When you require ultra-high throughput (millions of packets/sec) with minimal CPU latency and do not need to inspect HTTP headers or route based on URL paths.

### Question 3
**Q: How does a load balancer detect that a backend instance has crashed?**
- **Answer:** Through active periodic health checks (polling an endpoint like `/health` every 5-10s) or passive health checks (detecting consecutive TCP timeouts or 5xx responses).

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
