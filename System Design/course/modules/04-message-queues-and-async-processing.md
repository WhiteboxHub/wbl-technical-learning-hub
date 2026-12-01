# Module 4: Message Queues and Asynchronous Decoupling

Story Anchor: **The Growing City: The post office counter is flooded with thousands of parcels. Rather than making every customer stand in line while clerks drive parcels across the state, the counter accepts the parcel, issues a tracking receipt (HTTP 202 Accepted), drops it in a sorting depot (Queue), and background vans process it.**

---

## 1. Learning Objectives
By the end of this module, candidates can:
- Explain synchronous request-response bottlenecks vs. asynchronous queue processing.
- Define Producer, Consumer, Queue, Broker, and Dead Letter Queue (DLQ).
- Differentiate Point-to-Point queues (RabbitMQ/SQS) from Event Streaming (Kafka).
- Trace HTTP 202 Accepted patterns for long-running batch operations.

---

## 2. Interactive Teaching & Learning Beats
### Beat 4.1 — The Sorting Depot: Synchronous vs Asynchronous
- **Slides:** Diagram: Synchronous Blocking Call vs Asynchronous Message Queue.
- **Say:**
  - In a synchronous call, the client waits on an open TCP socket while the server does work (e.g. video encoding, credit card billing, email delivery). If any step is slow, the client times out.
  - In an asynchronous queue pattern:
    1. Producer accepts request in 5ms, validates payload.
    2. Writes job message to Queue.
    3. Returns **HTTP 202 Accepted** with a job ID.
    4. Worker consumer processes message in the background.
- **Demo (run: agent):**
  ```bash
  # Send asynchronous shorten request
  curl -i -X POST http://localhost:8080/api/shorten     -H "Content-Type: application/json"     -d '{"url": "https://whiteboxlearning.com/async-job", "custom_code": "queue-demo", "async_queue": true}'
  ```
  **Point out:** The immediate HTTP 202 Accepted response. The heavy write work is decoupled into the Redis queue.
- **Ask:**
  - Q: Why should an e-commerce checkout never generate invoice PDFs synchronously in the web request thread?
  - A: PDF generation takes 2-5 seconds and consumes heavy CPU. If 1,000 customers check out simultaneously, all web worker threads will lock up and crash the site.
- **Done when:** Candidates can explain why long tasks must return HTTP 202.

---

## 3. Command Execution Locations Matrix

| Command | Execution Location | Exact Purpose & Internal Mechanics |
|---|---|---|
| `curl -i -X POST http://localhost:8080/api/shorten ... async_queue=true` | **Gateway (:8080)** | Dispatches an asynchronous job to the message broker, receiving an immediate HTTP 202 response. |
| `docker compose logs -f worker` | **Local Terminal** | Streams live background consumer worker execution and queue consumption. |

---

## 4. Common Errors & Troubleshooting Procedures

| Symptom / Error Message | Root Cause | Remediation Procedure |
|---|---|---|
| `Queue backlog growing infinitely` | Worker consumers are paused, crashed, or processing slower than incoming producer message rate. | Check worker logs using `docker compose logs worker` or scale consumer replicas. |
| `Poison pill message crashes worker repeatedly` | A malformed message triggers an unhandled exception in consumer code. | Configure a Dead Letter Queue (DLQ) with a max retry count of 3 to quarantine bad payloads. |

---

## 5. Instructor Knowledge-Check Questions & Answers

### Question 1
**Q: What is the role of a Dead Letter Queue (DLQ)?**
- **Answer:** A DLQ stores messages that failed processing multiple times (due to crashes or malformed payloads) so they don't block the main queue or crash worker loops infinitely.

### Question 2
**Q: What is the difference between RabbitMQ and Apache Kafka?**
- **Answer:** RabbitMQ is a traditional message broker (smart broker, dumb consumer) where messages are deleted once acknowledged. Kafka is an immutable distributed append-only log (dumb broker, smart consumer) where messages are retained on disk and can be replayed by multiple consumer groups.

### Question 3
**Q: What does the HTTP 202 Accepted status code signify?**
- **Answer:** It indicates that the server has accepted the request for processing, but processing has not yet been completed.

---

## 6. Exit Check & Done Checklist
- [ ] Candidates can explain the core architectural trade-offs in plain words.
- [ ] Live terminal demonstrations executed and verified.
- [ ] Hands-on exercises and calculations completed.
