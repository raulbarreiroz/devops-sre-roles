# GitOps layout (expected in the config repo)

```
overlays/prod/   # kustomize that points at raw manifests or the Helm chart
base/            # optional shared bits
```

Argo CD Application: `gitops/shopfront-application.yaml`.
Apply once:

```bash
kubectl apply -f gitops/shopfront-application.yaml
```

After that, merges to `main` on the config repo are the deploy mechanism — not `kubectl apply` from laptops.
