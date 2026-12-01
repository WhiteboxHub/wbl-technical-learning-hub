# Module 09: High Availability: Application Load Balancers & Auto Scaling

Story Anchor: **The Intake Turntable & Elastic Workbenches: Directing customer trucks across factory halls and automatically rolling out extra workbenches during demand spikes.**  
Duration: 15 min Concepts + 45 min Live Demos + 30 min Lab

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Deploy an Application Load Balancer across multiple public subnets.
- Configure Target Groups and deep HTTP health checks.
- Set up Auto Scaling Groups with dynamic CPU-based scale-out policies.
- Simulate AZ outage and demonstrate zero-downtime failover.

---

## 2. Interactive Teaching & Learning Beats
### Beat 9.1 — The Intake Turntable: Application Load Balancer (ALB)
- **Say:**
  - The ALB operates at Layer 7 (HTTP/HTTPS). It inspects HTTP headers, paths (`/api` vs `/static`), and query parameters.
  - Target Groups define healthy backends. The ALB continuously polls `/health`. If an EC2 instance crashes, the ALB stops sending traffic within seconds.
- **Demo (run: agent):**
  ```bash
  # Check ALB target health
  curl -s http://localhost:8000/health | jq . 2>/dev/null || curl -s http://localhost:8000/health
  ```
  **Point out:** Healthy 200 OK confirms traffic routing.

---

### Beat 9.2 — Auto Scaling Groups: Elasticity in Action
- **Say:**
  - Auto Scaling Groups maintain minimum, desired, and maximum instance counts.
  - Scale-out policy: When average CPU exceeds 70%, launch 2 more workbenches in separate AZs. When traffic drops, scale back down to save money.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `aws elbv2 describe-load-balancers` | **Local Terminal** | Lists active Application Load Balancers and their DNS endpoints. |
| `aws autoscaling describe-auto-scaling-groups` | **Local Terminal** | Inspects ASG instance counts (Min, Desired, Max) and health status. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `HTTP 502 Bad Gateway from ALB` | Target instances are unhealthy or application server is not listening on the registered port. | Inspect Target Group health check path and verify backend web service is running. |
| `ASG LaunchFailure: InsufficientInstanceCapacity` | Target AZ is temporarily out of requested instance family capacity. | Configure Auto Scaling Group to span multiple AZs and specify multiple instance types. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the difference between an Application Load Balancer (ALB) and a Network Load Balancer (NLB)?**
- **Answer:** ALB operates at Layer 7 (HTTP/HTTPS) with path-based and host-based routing; NLB operates at Layer 4 (TCP/UDP) with extreme performance and ultra-low latency.

### Question 2
**Q: Why must an Application Load Balancer be deployed across at least two Availability Zones?**
- **Answer:** To ensure high availability; if an entire AZ suffers an outage, the ALB continues routing traffic through the remaining healthy AZs.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core concepts in their own words.
- [ ] Hands-on demonstration executed and verified live.
- [ ] No unattached or orphan cloud resources left behind.
