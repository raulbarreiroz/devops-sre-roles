# Setup — SRE SLOs / Chaos / KEDA (senior)

Calculadora de error budget, experimentos Chaos Mesh y ScaledObject KEDA para colas.

## Requisitos
- Python 3.10+ (para el script de SLO)
- Cluster K8s con Chaos Mesh y KEDA instalados (opcional para aplicar YAMLs)

## Probar el error budget (sin cluster)

```bash
python sre/error_budget.py
# o edita sre/slos.yaml y vuelve a ejecutar el script
```

## Chaos Mesh
```bash
kubectl apply -f chaos/
kubectl get chaosengine -A
```

## Autoscaling KEDA
```bash
kubectl apply -f autoscaling/
kubectl get scaledobject -A
```

## Cómo validar
1. El script imprime availability vs error budget restante.
2. Tras Chaos, confirma que el steady-state se recupera (pods Ready).
3. Con carga en la cola RabbitMQ, KEDA debe subir réplicas (revisa `kubectl get hpa` / ScaledObject status).
