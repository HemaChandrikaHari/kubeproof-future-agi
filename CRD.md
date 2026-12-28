# Code review and defensive release checklist
Scope: authorized KubeProof app source, changed frontend/backend, tests and deployment config. Review performed with the saved defensive-release-review, workflow-fit, and zero-cost-app-toolkit principles; no external target scans or new permissions.

| Finding | Evidence | Mitigation |
|---|---|---|
| Verified: stale prior diagnosis on scenario change | reproduced independently in mock DOM | clear response/trace, label selected result; new DOM test |
| Verified: health error hid public baseline | Promise.all startup failure test | independent settled requests, retry AI availability |
| Verified: hanging model request and malformed provider response | red timeout test | bounded provider wait 20s, structured abstention |
| Verified: DB outage misreported as quota exhausted | DB throw fixture | 503 unavailable vs 429 exhaustion; ensure model not called, D1 deadline |
| Verified: verification script would overwrite historical six-case data | script review | default credential-free public smoke; optional one actual live call; immutable report |
| Verified: credentials excluded | source and history scan, ignored real Wrangler config | protected Worker secret; no reviewer code embedded in client, source, reports |
| Verified: request authority & validation | fixed fixture allowlist, 1 KiB max, strict output policy | no real cluster roles or writes; D1 only stores day/count; no user data |
| Verified: spending limit | existing free plan, 10/day D1 reservation | no new providers, no increase to quotas or billing |
| Not checked: universal uptime, all devices, production data | free providers and synthetic-only design | disclose constraints; public deterministic flow and recovery available |

Changes reviewed against actual tests before deployment, not a certification or guarantee of security or uptime. Any new real cluster integration requires a separate privacy, authorization and provenance review.

## Bounded local performance check
On Dec 28, 2,000 direct artificial baseline calls in one local Node process measured p50 0.0024 ms and p95 0.0297 ms (max 3.97 ms). This measures only deterministic computation, not network, model or production request latency. The exact D1 quota SQL tested on local temporary SQLite with 40 parallel reservation attempts and an eight-thread pool accepted exactly 10 and denied 30. This is a synthetic concurrency check of the SQL constraint, not a deployed load test. Reproduce using `node demo/bench/local-baseline.mjs` and `python demo/bench/local-quota.py`. No external traffic or new inference consumed.
