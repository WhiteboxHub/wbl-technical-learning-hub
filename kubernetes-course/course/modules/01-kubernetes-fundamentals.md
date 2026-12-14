# Module 1 — Kubernetes Architecture & Fundamentals

Story Anchor: **The Restaurant, Fully Staffed**  
Time Budget: **35 minutes**

## Objectives
By the end of this module, candidates can:
1. Observe self-healing live before definitions ("Tonight your software starts looking after itself").
2. Explain why orchestration exists and map Control Plane vs Worker Node components.
3. Read the one-diagram Restaurant Object Map (`Ingress -> Service -> Deployment -> ReplicaSet -> Pods` + `ConfigMap`) and explain **where the restaurant analogy breaks**.
4. Run core `kubectl` commands (`get`, `describe`, `logs`, `scale`, `delete pod`, `config current-context`).

## Stack Requirements
- Local Kubernetes cluster (`kind` or `minikube`, or class EKS context) with `restaurant-api:dev` available, OR local `kubectl` manifest dry-run + `pytest` fallback.

---

### Beat 1.1 — The Promise: The Cook Disappears (Self-Healing Demo First)

- **Story Anchor (The Restaurant, Fully Staffed):**
  Thursday's shipping container gave us one reliable kitchen box (`docker run`). Now it is Friday night with many kitchens' worth of orders. If a cook goes home sick mid-shift, nobody wakes up the restaurant owner at 3 a.m. — the kitchen manager already has standing orders ("keep 3 cooks on shift") and sends a replacement cook immediately without being asked.

- **Say (Key Talking Points):**
  - Open with the **live self-healing demo before any definitions**: *"Tonight your software starts looking after itself."*
  - A single container is just one process. If it crashes, stops, or loses its host VM, something must notice and start a replacement.
  - **Desired state vs Actual state:** In Kubernetes, you do not issue imperative orders like *"start 3 containers now and walk away."* You declare your desired state (`replicas: 3`), and controllers continuously reconcile actual state until it matches.
  - **One-sentence self-healing definition:** A controller detects that actual healthy Pods no longer match the declared `replicas` count and schedules a new replacement Pod automatically.

- **Demo / Command Trace (run: instructor):**
  Deploy the Restaurant API and delete one Pod live so the class watches self-healing happen:
  ```bash
  kubectl apply -f k8s/configmap.yaml
  kubectl apply -f k8s/deployment.yaml
  kubectl get pods -l app=restaurant-api
  # Delete one running cook (Pod) and watch Kubernetes replace it immediately:
  kubectl delete pod <pod-name>
  kubectl get pods -l app=restaurant-api
  ```
  *(Note: The deleted Pod stays gone forever; a brand-new Pod with a new random suffix takes its place to maintain 3/3.)*

- **Done when:** Candidates observe that deleting a Pod triggers automatic replacement with a brand-new Pod name and can define self-healing in one sentence.

---

### Beat 1.2 — Why Orchestration Exists & Cluster Architecture

- **Story Anchor (The Restaurant, Fully Staffed):**
  One restaurant location has two teams: the **back-office management desk (Control Plane)** taking orders, checking who is on shift, and assigning stations; and the **kitchen line stations (Worker Nodes)** where the ovens (`container runtime`) and cooks (`Pods`) actually prepare dishes.

- **Say (Key Talking Points):**
  - **Why orchestration exists:** Running one container with `docker run` works on one laptop. Running dozens of replicas across multiple machines requires automatic scheduling, health checks, zero-downtime rollouts, service discovery, and self-healing.
  - **Control Plane (Master Node):**
    - `kube-apiserver`: Front door for all `kubectl` and CI/CD requests; validates and stores objects.
    - `etcd`: Consistent key-value store holding cluster desired state (the master ledger).
    - `kube-scheduler`: Chooses which Worker Node has CPU/memory capacity for a newly created Pod.
    - `kube-controller-manager`: Runs reconciliation loops (e.g., ReplicaSet controller checking desired vs actual Pod count).
  - **Worker Nodes (Where Containers Run):**
    - `kubelet`: Node agent talking to the API server; ensures assigned Pods and probes stay healthy.
    - `kube-proxy`: Maintains network rules so Service virtual IPs route to healthy Pods.
    - Container runtime (`containerd` / CRI-O): Pulls images and runs containers.

- **Demo / Command Trace (run: agent or instructor):**
  ```bash
  kubectl config current-context
  kubectl cluster-info
  kubectl get nodes -o wide
  ```
  **Point out:** `kubectl` always talks to the cluster **API Server** listed in your active `kubeconfig` context (`kind-k8s-course`, `minikube`, or EKS).

- **Done when:** Candidates can name the Control Plane (`apiserver`, `etcd`, `scheduler`, `controller-manager`) vs Worker Node (`kubelet`, `kube-proxy`, runtime) roles.

---

### Beat 1.3 — The Restaurant Object Map & Where the Analogy Breaks

- **Story Anchor (One-Diagram Object Map):**
  ```text
  Guests / Browsers
         |
         v
  [ Ingress ]        <-- Street awning / HTTP router (routes URL paths like / or /menu)
         |
         v
  [ Service ]        <-- Front desk (steady phone number + ClusterIP/DNS routing via labels)
         |
         v
  [ Deployment ]     <-- Kitchen manager ("always keep 3 cooks on shift"; handles rollouts)
         |
         v
  [ ReplicaSet ]     <-- Shift supervisor (enforces exact headcount = 3)
         |
     +---+---+
     |   |   |
    Pod Pod Pod      <-- Replaceable cooks (each wraps 1+ container + ConfigMap settings)
     ^   ^   ^
     +---+---+
         |
  [ ConfigMap ]      <-- Kitchen chalkboard (APP_ENV, KITCHEN_SPECIAL decoupled from image)
  ```

- **Misconceptions Corrected Explicitly:**
  1. **"You deploy to a Pod."** -> **False!** You never deploy directly to a bare Pod in production. Pods are ephemeral and mortal; you apply a **Deployment** (or rollout) that owns a ReplicaSet that creates Pods.
  2. **"Service is a Pod."** -> **False!** A Service has no container process. It is a virtual IP + DNS name backed by dynamic `Endpoints` matching Pod labels (`app: restaurant-api`).

- **Where the Restaurant Analogy Breaks (Say Explicitly!):**
  - **Memory & identity:** Human cooks remember skills and yesterday's orders in their heads; Kubernetes Pods are **stateless, disposable replicas** stamped identically from an immutable image. If `POST /orders` only writes to one Pod's memory, a replacement Pod loses those orders (Week 1 PM Q3!).
  - **Physical vs virtual routing:** A front-desk host walks back to speak with a cook; a Kubernetes Service does not forward requests sequentially in person — `kube-proxy` updates iptables/IPVS kernel rules across nodes to load-balance packets directly to Ready Pod IPs.
  - **Scaling speed:** Hiring a new cook takes weeks; scheduling a new Pod takes seconds (if the image is cached and nodes have capacity).

- **Done when:** Candidates can trace `Ingress -> Service -> Deployment -> ReplicaSet -> Pod` and state at least two places where the restaurant metaphor breaks.

---

### Beat 1.4 — `kubectl` Essentials (The 10 Commands That Matter)

- **Say (Key Talking Points):**
  Keep a consistent diagnostic flow whenever inspecting Kubernetes workloads:
  1. `kubectl config current-context` — Which cluster am I touching? (`minikube`, `kind`, or EKS)
  2. `kubectl apply -f k8s/` — Declare desired state from YAML manifests.
  3. `kubectl get deployments,rs,pods,svc` — Overview of actual vs desired state.
  4. `kubectl get pods -o wide` — Check IP addresses and which Worker Node runs each Pod.
  5. `kubectl describe pod <pod-name>` — Always read the bottom **Events** section for scheduling or image-pull errors!
  6. `kubectl logs <pod-name>` — Inspect stdout/stderr logs from `uvicorn` inside the container.
  7. `kubectl scale deployment/restaurant-api --replicas=3` — Change desired staffing live.
  8. `kubectl rollout status deployment/restaurant-api` — Wait for zero-downtime update completion.
  9. `kubectl delete pod <pod-name>` — Test self-healing or force a Pod recreation.
  10. `kubectl port-forward service/restaurant-api 8000:80` — Open a local tunnel to a `ClusterIP` Service.

- **Demo / Command Trace (run: instructor):**
  ```bash
  kubectl get deployment,rs,pods -l app=restaurant-api
  kubectl describe deployment restaurant-api
  kubectl logs deployment/restaurant-api --tail=10
  ```

- **Done when:** Each candidate runs `get`, `describe`, and `logs` on a live cluster (or dry-run inspection).

---

## End-of-Module Lab
1. Run `kubectl get pods -l app=restaurant-api` and record one Pod's exact name.
2. Delete that Pod (`kubectl delete pod <name>`) and immediately watch `kubectl get pods -l app=restaurant-api`.
3. Run `kubectl describe pod <new-pod-name>` and read the `Events:` section (`Scheduled -> Pulled -> Created -> Started`).
4. Leave the Deployment running for Module 2.
