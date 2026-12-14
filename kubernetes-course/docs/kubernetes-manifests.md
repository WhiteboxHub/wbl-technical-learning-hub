# Kubernetes Manifests Reference (`k8s/`)

Run commands from the `kubernetes-course/` root folder.

## 1. Quick Apply All Core Manifests
```bash
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl rollout status deployment/restaurant-api --timeout=120s
```
*(Optional, once an Ingress controller is enabled: `kubectl apply -f k8s/ingress.yaml`)*

---

## 2. File-by-File Breakdown

| File | Kind (`apiVersion`) | Restaurant Analogy | Key Fields to Inspect |
|---|---|---|---|
| [k8s/configmap.yaml](../k8s/configmap.yaml) | `ConfigMap` (`v1`) | Kitchen chalkboard | `APP_NAME`, `APP_ENV`, `KITCHEN_SPECIAL` — non-sensitive settings decoupled from image |
| [k8s/deployment.yaml](../k8s/deployment.yaml) | `Deployment` (`apps/v1`) | Kitchen manager | `replicas: 3`, `selector.matchLabels.app: restaurant-api`, `envFrom.configMapRef`, Downward API `POD_NAME`, `readinessProbe`/`livenessProbe` on `/health`, `resources.requests`/`limits`, `runAsNonRoot: true` |
| [k8s/service.yaml](../k8s/service.yaml) | `Service` (`v1`) | Front desk | `type: ClusterIP` (switchable to `NodePort`), `selector.app: restaurant-api`, `port: 80` -> `targetPort: http` (`8000`) |
| [k8s/ingress.yaml](../k8s/ingress.yaml) | `Ingress` (`networking.k8s.io/v1`) | Street awning / HTTP router | Routes `/` (`Prefix`) -> `service/restaurant-api:80` |

---

## 3. Useful Notes (Minikube vs Kind vs EKS)
- **Local image pull rule:** `imagePullPolicy: IfNotPresent` lets `kind` and `minikube` run your locally built `restaurant-api:dev` image without pushing to Docker Hub — remember to load the image into the cluster first (`scripts/deploy-local.sh` / `.ps1` handles this automatically).
- **Minikube NodePort note (PPT slides 216 & 224):** If you change `k8s/service.yaml` `type: ClusterIP` to `type: NodePort`, run `minikube service restaurant-api --url` to open the cluster IP/port URL directly.
- **Minikube Ingress note (PPT slide 222):** Run `minikube addons enable ingress` before applying `k8s/ingress.yaml`.
- **PPT Slide 220 clarification:** Earlier course slides accidentally duplicated `kind: ConfigMap` under the `ingress.yaml` header. Our [k8s/ingress.yaml](../k8s/ingress.yaml) uses the real `networking.k8s.io/v1` `Ingress` spec.
- **Never commit secrets:** Passwords, API tokens, and `KUBECONFIG` credentials belong in Kubernetes `Secret`s / GitHub Secrets / Jenkins Credentials — never in `ConfigMap` or Git.
