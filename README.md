# DevOps and reliability engineering

A technical knowledge base organized by role and increasing engineering complexity. Independent labs demonstrate design decisions, implementations and trade-offs; they are not production systems or claims of professional seniority.

[Portfolio](https://raulbarreiroz.github.io/portfolio-design-lab/) · [Engineering standard](docs/ENGINEERING_STANDARD.md)

## Explore the labs

| Level | Project | Setup |
| --- | --- | --- |
| [junior](https://github.com/raulbarreiroz/devops-sre-roles/tree/junior) | VPS deployment — Bash, systemd, Nginx and TLS notes | [Run instructions](https://github.com/raulbarreiroz/devops-sre-roles/blob/junior/SETUP.md) |
| [semi-senior](https://github.com/raulbarreiroz/devops-sre-roles/tree/semi-senior) | Kubernetes/GitOps — manifests, ArgoCD and monitoring examples | [Run instructions](https://github.com/raulbarreiroz/devops-sre-roles/blob/semi-senior/SETUP.md) |
| [senior](https://github.com/raulbarreiroz/devops-sre-roles/tree/senior) | SRE — error budget, Chaos Mesh and KEDA configurations | [Run instructions](https://github.com/raulbarreiroz/devops-sre-roles/blob/senior/SETUP.md) |

## Portable reference implementation

Request-based SLO error-budget calculation with explicit exhaustion.

Run from the repository root:

```sh
python3 -m unittest discover -s lab -p "test_*.py"
```

- [Implementation](lab/budget.py)
- [Tests](lab/test_budget.py)

Request count SLI, not downtime in seconds. No monitoring backend, time-window rollup or alert integration.

## Engineering considerations

- **junior:** Example repository/domain; deployment script modifies system services and needs an isolated VM.
- **semi-senior:** Cluster, images and controllers are external; no observed rollout.
- **senior:** Error-budget script maps request ratio to time as a simplification; chaos/KEDA need an isolated cluster and installed controllers.

[Engineering review and next improvements](docs/ENGINEERING_REVIEW.md).
