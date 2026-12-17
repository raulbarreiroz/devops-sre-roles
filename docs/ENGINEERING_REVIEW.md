# Engineering review — baseline

Static inventory of the default branch and the three level branches on 2026-12-17. The baseline default branch contained only README.md; the existing labs remain intact. This is a preliminary engineering assessment, not a security certification or execution result.

| Branch | Tracked files | Implementation evidence | Gap |
| --- | ---: | --- | --- |
| junior | 8 | VPS deployment — Bash, systemd, Nginx and TLS notes | Example repository/domain; deployment script modifies system services and needs an isolated VM. |
| semi-senior | 13 | Kubernetes/GitOps — manifests, ArgoCD and monitoring examples | Cluster, images and controllers are external; no observed rollout. |
| senior | 9 | SRE — error budget, Chaos Mesh and KEDA configurations | Error-budget script maps request ratio to time as a simplification; chaos/KEDA need an isolated cluster and installed controllers. |

## Baseline rubric (provisional, not a candidate score)

| Criterion | Earned | Maximum |
| --- | ---: | ---: |
| Technical accuracy | 15 | 25 |
| Depth and complexity | 13 | 20 |
| Runnable implementations (static evidence only) | 8 | 20 |
| Code quality | 6 | 10 |
| Documentation | 7 | 10 |
| Automated checks present | 0 | 10 |
| Presentation | 2 | 5 |
| Total | 51 | 100 |

Credit is limited to repository artifacts; no integration, external service, scale or deployment execution was verified. Zero automated-check credit means no meaningful executable test suite found in the baseline branch inventory. Scores are a subjective prioritization aid, not measured proficiency.

## Proposed iteration

Introduce immutable image builds, manifest validation, isolated rollout and rollback evidence; distinguish request and time-based SLIs.

Acceptance: documented fixtures, deterministic positive and negative assertions, failure semantics, explicit environmental limitations, and independently inspectable test results. The new portable lab is an initial bounded improvement; earlier branches still require individual integration and security validation.
