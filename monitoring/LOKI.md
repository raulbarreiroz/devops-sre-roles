# Loki (quick notes)

We run Grafana Loki via the `loki-distributed` Helm chart in the `observability` namespace.

## App side

Promtail (or the Grafana Agent) ships container stdout. Label carefully:

- `namespace`, `app`, `pod` are enough for most queries
- do **not** label high-cardinality fields (`user_id`, `request_id`)

## Handy LogQL

```logql
{namespace="shopfront", app="checkout-api"} |= "payment_failed"
sum by (app) (rate({namespace="shopfront"} |= "ERROR" [5m]))
```

## Retention

Lab cluster: 7 days. Prod sketch: 30 days in S3/MinIO with boltdb-shipper.

If logs go missing after a node drain, check Promtail DaemonSet readiness before blaming Loki.
