# Architecture & System Design Document: Cloud-Native Restaurant Order API ("The Bistro")

## 1. Executive Summary & Design Vision
**Story Anchor Connection**:
- **Monday: Building a House** – Clean architectural foundation, modular components, and solid structural blueprints.
- **Tuesday: The Growing City** – High-concurrency scalability, caching layers, load balancing, and async queue decouplings.

This system is a resilient, cloud-native REST API designed to power real-time order processing for a modern digital restaurant ("Opening Night"). The architecture follows Twelve-Factor App principles, ensuring stateless compute, externalized configuration, strict boundary isolation, and zero embedded secrets.

---

## 2. High-Level System Architecture Diagram

```
                                      [ Clients / Guests / Demo Audience ]
                                                       │
                                                       ▼ HTTP Requests (Orders, Menu, Health)
                                      [ Cloud Ingress / Load Balancer ]
                                            (TLS Termination, Port 80/443)
                                                       │
                           ┌───────────────────────────┴───────────────────────────┐
                           │                                                       │
                           ▼                                                       ▼
                [ K8s Pod 1: API Replica ]                               [ K8s Pod 2: API Replica ]
                ┌─────────────────────────┐                             ┌─────────────────────────┐
                │  FastAPI Application    │                             │  FastAPI Application    │
                │  - Auth & Validation    │                             │  - Auth & Validation    │
                │  - Order Controller     │                             │  - Order Controller     │
                │  - Health Probes        │                             │  - Health Probes        │
                └────────────┬────────────┘                             └────────────┬────────────┘
                             │                                                       │
                             └───────────────────────────┬───────────────────────────┘
                                                         │
                                        ┌────────────────┴────────────────┐
                                        │                                 │
                                        ▼                                 ▼
                          [ In-Memory / Redis Cache ]            [ Cloud Storage: AWS S3 ]
                          - Active Menu Items                    - Order Receipts Archive
                          - Fast Session / Rate Limit            - Daily Rollup Reports
                          - Live Table State                     - Backup Snapshots
```

---

## 3. Core Architectural Pillars

### A. Stateless Application Layer (The Restaurant Floor)
- Built with Python (FastAPI/ASGI) for asynchronous high-throughput I/O.
- Every API pod is disposable and stateless; no order state is held purely in local memory that cannot be rebuilt or retrieved.
- Graceful shutdown handles SIGTERM, completing in-flight transactions before pod termination.

### B. High Availability & Autoscaling (The Growing City)
- **Horizontal Pod Autoscaling (HPA)**: Dynamically scales replicas from 2 to 10 based on CPU utilization (>70%) and request latency.
- **Pod Anti-Affinity**: Ensures replicas are scheduled across distinct worker nodes and availability zones to eliminate single points of failure.
- **Readiness & Liveness Probes**:
  - `/healthz/live`: Validates process liveness.
  - `/healthz/ready`: Validates upstream service readiness (cache, storage, disk) before receiving load balancer traffic.

### C. Caching & Fast Read Strategy
- Frequently requested endpoints (`GET /api/v1/menu`) utilize Redis caching with Time-To-Live (TTL) expiration.
- Cache-aside pattern: Checks cache first; on cache miss, reads from primary data store, writes back to cache, and returns response.

### D. Security & Secrets Management (Zero-Key Exposure)
- **Strict Least-Privilege IAM**: Kubernetes service accounts map to IAM roles via IRSA (IAM Roles for Service Accounts).
- **Environment Decoupling**: Sensitive credentials injected exclusively at runtime via Kubernetes Secrets and environment variables.
- Zero plaintext credentials stored in code, Git commits, Docker images, or CI/CD logs.

---

## 4. API Interface Specification

| Endpoint | Method | Purpose | Response Code | Story Context |
| :--- | :--- | :--- | :--- | :--- |
| `/healthz/live` | `GET` | Pod liveness probe | `200 OK` | The Chef is breathing |
| `/healthz/ready` | `GET` | Readiness probe (checks dependencies) | `200 OK` / `503 Unavailable` | The Kitchen is prepped |
| `/api/v1/menu` | `GET` | Fetch active restaurant menu | `200 OK` (Cached) | Guest reviews the menu |
| `/api/v1/orders` | `POST` | Place a new live order | `201 Created` | Opening Night: Guest places order |
| `/api/v1/orders` | `GET` | List active orders & statuses | `200 OK` | Kitchen order queue |
| `/api/v1/orders/{id}` | `GET` | Retrieve specific order details | `200 OK` / `404 Not Found` | Order status tracking |
| `/api/v1/stats` | `GET` | Real-time telemetry, uptime, order count | `200 OK` | PM Exit Gate Telemetry |

---

## 5. Defense: "Why Did You Do It This Way?"

1. **Why FastAPI over standard Flask?**
   - *Defense*: FastAPI provides native asynchronous concurrency (`async/await`), automatic OpenAPI/Swagger interactive documentation, and high-performance validation through Pydantic with type safety. This handles concurrent guest orders without blocking worker threads.
2. **Why decoupled Health & Readiness probes?**
   - *Defense*: Liveness checks whether the web server process is alive (if failed, K8s restarts the container). Readiness checks whether downstream dependencies (cache, database, storage) are reachable. If the cache is warming up, the pod is NOT killed; it simply stops receiving live traffic until it is ready.
3. **Why multi-stage Docker builds?**
   - *Defense*: The build stage contains compilers, build tools, and pip caches. The final runtime image copies only the compiled virtual environment into a slim Debian/Alpine image and runs under an unprivileged non-root user (`appuser`, UID 10001). This drastically reduces attack surface and image transfer latency.
4. **Why declarative Cloud Infrastructure (Terraform/CloudFormation)?**
   - *Defense*: Immutable infrastructure prevents configuration drift and allows deterministic one-command creation and teardown, guaranteeing a clean AWS billing record for the PM exit gate.
