# DevOps / SRE - Senior

## Definition
Define SLOs/SLIs y practica Chaos Engineering para garantizar resiliencia. Diseña estrategias avanzadas de despliegue (Canary, Blue/Green), gestiona seguridad de red y IAM en la nube, e implementa auto-scaling predictivo para optimizar costes y rendimiento.

## Specific Project
SRE implementación de SLOs con error budgets para un sistema de pagos crítico, inyección de fallos controlados (Chaos Mesh) y auto-escalado predictivo (KEDA) basado en métricas de cola (RabbitMQ).

## Core Concepts
SLO/SLI/Error Budget (cálculo de disponibilidad), Chaos Engineering (experimentos, steady-state), KEDA (scaled objects basados en prometheus), Distributed Tracing (Jaeger/Zipkin con contexto W3C), Security (SBOM con Trivy, secrets con HashiCorp Vault), FinOps (Spot instances, right-sizing con Kubecost), Disaster Recovery (Velero para backups cross-cloud).

## Recommended Modern Technologies
Crossplane, Cilium Tetragon, KEDA, Chaos Mesh / Gremlin, HashiCorp Vault, OpenCost / Kubecost, Backstage, Velero.
