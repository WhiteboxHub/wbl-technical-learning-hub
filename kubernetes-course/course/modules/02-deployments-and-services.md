# Module 2 — Deployments, Services, ConfigMaps, Ingress & EKS

Story Anchor: **The Restaurant, Fully Staffed**  
Time Budget: **35 minutes**

## Objectives
By the end of this module, candidates can:
1. Read `k8s/deployment.yaml` line by line and demonstrate live scaling (`1 -> 3 -> 2`) and rolling updates.
2. Explain how `k8s/service.yaml` decouples callers from changing Pod IPs via labels, selectors, and `Endpoints` (`ClusterIP` vs `NodePort` vs `LoadBalancer`).
3. Decouple non-secret runtime settings with `k8s/configmap.yaml`, explain readiness vs liveness probes, and route HTTP traffic with `k8s/ingress.yaml`.
4. Explain **AWS EKS** as managed Kubernetes ("hiring the building's management company") plus least-privilege IAM access.

## Stack Requirements
- `k8s/configmap.yaml`, `k8s/deployment.yaml`, `k8s/service.yaml`, and `k8s/ingress.yaml` inspected and applied to cluster.

---

### Beat 2.1 — The Manager's Rota: `deployment.yaml` & Live Scaling

- **Story Anchor (The Restaurant, Fully Staffed):**
  Lunch rush slows down -> scale down to 1 cook (`replicas: 1`). Dinner rush hits -> scale up to 3 cooks (`replicas: 3`). When the recipe changes (new image tag), the manager swirls in new cooks one at a time while keeping tables served (**rolling update**).

- **Say (Key Talking Points):**
  - Every `Deployment` has three essential parts: `metadata.name`, `spec.replicas` (desired count), `spec.selector.matchLabels` (which Pods belong to it), and `spec.template` (the cookie-cutter blueprint for new Pods).
  - Always set `resources.requests` (what the scheduler reserves) and `resources.limits` (hard ceiling so one noisy cook cannot starve the whole kitchen), plus `securityContext.runAsNonRoot: true`.

- **Demo / Command Trace (run: agent or instructor):**
  Scale down to 1, then back up to 3, watching ReplicaSet adjust Pod count:
  ```bash
  kubectl scale deployment/restaurant-api --replicas=1
  kubectl get deployment,rs,pods -l app=restaurant-api
  kubectl scale deployment/restaurant-api --replicas=3
  kubectl rollout status deployment/restaurant-api --timeout=120s
  kubectl get pods -l app=restaurant-api -o wide
  ```

- **Done when:** Candidates observe desired replica scaling (`1 -> 3`) and inspect `spec.selector` vs `spec.template.metadata.labels`.

---

### Beat 2.2 — The Front Desk: `service.yaml`, Labels & Endpoints

- **Story Anchor (The Restaurant, Fully Staffed):**
  Guests never phone a cook's personal cell number — cooks change every shift. Guests call **one steady front desk phone number (`Service`)**, and the front desk checks its clipboard (`Endpoints`) of which cooks currently have matching name badges (`app: restaurant-api`) and are ready for orders.

- **Say (Key Talking Points):**
  - **Why Services exist:** Every time a Pod restarts or scales, it gets a brand-new IP address. Hardcoding Pod IPs breaks immediately.
  - **Selectors -> Endpoints:** `service.yaml` declares `selector: app: restaurant-api`. Kubernetes watches every Ready Pod carrying that label and populates the Service's `Endpoints` list automatically.
  - **Service Types (PPT + Cloud progression):**
    - `ClusterIP` (default): Reachable inside the cluster; developers tunnel locally via `kubectl port-forward`.
    - `NodePort` (PPT Minikube lab): Exposes a high port (`30000–32767`) on each node; on Minikube run `minikube service restaurant-api --url`.
    - `LoadBalancer`: Provisions a cloud load balancer (e.g., AWS ELB/NLB) in front of the cluster.

- **Demo / Command Trace (run: instructor):**
  Tunnel through the Service and watch `served_by_pod` rotate across the 3 Pods:
  ```bash
  kubectl get service,endpoints restaurant-api
  kubectl port-forward service/restaurant-api 8000:80
  # In a second terminal (PowerShell or Bash):
  curl -s http://localhost:8000/
  curl -s http://localhost:8000/
  ```
  **Point out:** Look at `"served_by_pod"` in the JSON response — requests go through ONE steady endpoint (`localhost:8000` -> `service/restaurant-api:80`), while different backend Pods answer!

- **Done when:** `endpoints` lists 3 Pod IPs and `curl http://localhost:8000/health` returns `200 OK`.

---

### Beat 2.3 — ConfigMaps, Probes & Ingress

- **Story Anchor (The Restaurant, Fully Staffed):**
  - **ConfigMap:** The kitchen chalkboard (`APP_ENV`, `KITCHEN_SPECIAL`). You change tonight's special on the chalkboard without tearing down and rebuilding the entire kitchen (`Dockerfile`). **Critical safety rule:** Never write safe combinations, passwords, or AWS keys on the public chalkboard — secrets do not go in `ConfigMap` or Git!
  - **Readiness vs Liveness Probes:** A cook standing in the kitchen (`Container Running`) might still be tying their apron or out of ingredients. **Readiness probe (`/health`)** tells the front desk when a cook can accept new tickets; **Liveness probe** restarts a cook who froze at the stove.
  - **Ingress (`k8s/ingress.yaml`):** The street-level host directing `/` or `/menu` or hostname `api.restaurant.local` to the right internal Service (and terminating HTTPS/TLS). *(Note for PPT review: our `k8s/ingress.yaml` uses real `networking.k8s.io/v1` `kind: Ingress`, fixing the copy-paste typo in slide 220 that showed `kind: ConfigMap`.)*

- **Demo / Command Trace (run: agent):**
  ```bash
  kubectl get configmap restaurant-config -o yaml
  kubectl apply --dry-run=client -f k8s/ingress.yaml
  ```
  Point out `envFrom: - configMapRef: name: restaurant-config` in `k8s/deployment.yaml` and show `kitchen_special` appearing live at `GET /`.

- **Done when:** Candidates can explain readiness vs liveness probes, ConfigMap vs Secret, and Ingress vs Service.

---

### Beat 2.4 — Managed Kubernetes: AWS EKS ("Hiring the Building's Management Company")

- **Story Anchor (The Restaurant, Fully Staffed):**
  Installing and patching Kubernetes Master Nodes (`apiserver`, `etcd` backups, control-plane upgrades) yourself is like maintaining your own building generator and security desk. **AWS EKS** is hiring the building's management company: AWS runs and patches the **Control Plane** across multiple Availability Zones, while you attach **Worker Nodes** (EC2 Managed Node Groups or serverless AWS Fargate) and keep your least-privilege IAM badges (`kubeconfig` via IAM roles, zero hardcoded keys!).

- **Say (Key Talking Points):**
  - **Local clusters (`kind` / `minikube`) vs EKS:** Same YAML manifests (`configmap.yaml`, `deployment.yaml`, `service.yaml`, `ingress.yaml`), different infrastructure tier.
  - **AWS connects Modules from Week 1 PM:** Least-privilege IAM role -> EKS cluster -> ECR/GHCR container image -> Kubernetes Deployment + Service (`LoadBalancer` / AWS Load Balancer Controller Ingress).
  - **Cleanup discipline:** Always tear down demo Services (`LoadBalancer`) and test clusters so AWS bills stop cleanly.

- **Done when:** Candidates can contrast self-managed local Kubernetes vs EKS Control Plane ownership and explain why IAM roles replace static credentials in `kubeconfig`.

---

## End-of-Module Lab
1. Inspect `k8s/configmap.yaml`, update `KITCHEN_SPECIAL` (temporarily or in your branch), apply (`kubectl apply -f k8s/configmap.yaml`), restart pods (`kubectl rollout restart deployment/restaurant-api`), and verify the updated special in `GET /`.
2. Verify `kubectl get endpoints restaurant-api` has one IP per Ready Pod.
3. Run `./scripts/smoke.sh` (or `.\scripts\smoke.ps1` on Windows) through `kubectl port-forward service/restaurant-api 8000:80`.
