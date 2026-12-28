# KubeProof product requirements
**Audience:** early-career platform engineers and on-call reviewers who need an evidence-backed next step for an incident.
**Problem hypothesis:** vague troubleshooting advice can waste time or cause unsafe changes. Help a reviewer separate a supported diagnosis from an unsupported guess.

## User journey
1. Open demo. Choose one of eight fictional incident fixtures; see status and event IDs.
2. Run the unrestricted public deterministic baseline, or enter the private reviewer code and request live model reasoning.
3. Inspect the diagnosis, evidence IDs, policy decisions, simulated read-only tool and official runbook.
4. Change incident: immediately clear old diagnosis and trace.
5. If evidence conflicts, model is unavailable, user is unauthorized or quota is exhausted, abstain or explain the failure; baseline stays available.

## Functional acceptance requirements
| Requirement | Evidence |
|---|---|
| Eight fixed cases (including conflict, missing evidence, injection) | local tests and live public smoke |
| Actual Gemma tool-call inference for supported fixtures | six captured real responses, separate Future AGI ALK 42/42 local checks |
| Clear deterministic fallback | public baseline, no model call |
| Exact evidence, category and read-only tool guard | strict server validation and regression tests |
| Protected AI with bounded use | secret and atomic D1 reserve, ten attempts per UTC day |
| Usable even when inference fails | client deadline, health independence, recovery button |
| Reproducible validation | 19 Python and 29 JS tests; historical evals immutable |
| No unauthorized data or changes | fixed synthetic inputs only, no cluster access or writes; no external logs or storage of transcripts |
| Final deliverables | verified public source and protected demo; 2–3 minute narrated walkthrough; actual submission pending |

Out of scope: real cluster credentials, production alert traffic, write remediation, user-uploaded incident logs, public unrestricted live inference, paid providers or guarantees about upstream free-tier uptime.
