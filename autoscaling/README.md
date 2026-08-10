# KEDA + RabbitMQ

`checkout-worker` Deployment must exist before the ScaledObject. KEDA will fight HPA if both manage the same workload — pick one.

Verify:

```bash
kubectl get scaledobject -n shopfront
kubectl get hpa -n shopfront
```

When the queue drains, replicas should fall back to `minReplicaCount` after `cooldownPeriod`.
