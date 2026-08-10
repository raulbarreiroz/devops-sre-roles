# Chaos experiments

Apply only on the staging cluster. Chaos Mesh dashboard is easier for one-offs; these YAMLs are for repeatable game days.

```bash
kubectl apply -f chaos/catalog-pod-kill.yaml
kubectl apply -f chaos/payments-network-delay.yaml
```

Success criteria we use:

- catalog-api: clients retry, error budget burn < 2% for the hour
- checkout → payments delay: p99 stays under SLO or degrades gracefully with timeouts
