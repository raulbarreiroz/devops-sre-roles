# Setup — K8s + GitOps + monitoring (semi-senior)

Manifiestos para 4 microservicios, ArgoCD y scrape Prometheus/Grafana.

## Requisitos
- Cluster Kubernetes (kind/minikube/EKS/AKS)
- `kubectl`, opcional `helm` y ArgoCD

## Aplicar manifiestos (lab local)

```bash
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/catalog-api.yaml
kubectl apply -f k8s/checkout-api.yaml
kubectl apply -f k8s/payments-api.yaml
kubectl apply -f k8s/storefront-web.yaml

# valores de ejemplo para Helm
# helm upgrade --install shop ./charts -f k8s/helm-values.yaml
```

## GitOps
Aplica los Application YAML en `gitops/` desde ArgoCD UI o `kubectl apply -f gitops/`.

## Monitoring
Revisa configs en `monitoring/` (Prometheus scrape / Grafana / Loki notes).

## Cómo probar
```bash
kubectl get pods -A
kubectl get svc -n shop   # o el namespace del lab
kubectl port-forward svc/storefront-web 8080:80
curl -I http://localhost:8080
```
