# KubeProof — architecture and product brief

**Problem:** Early-career and on-call engineers need a grounded, safe first diagnostic step rather than an unverified command. This hackathon prototype demonstrates the workflow with synthetic incidents, not production cluster support.

## Review journey
1. Open the hosted demo and choose a predefined incident.
2. Run the unrestricted deterministic baseline, or enter the private reviewer code for a real model call.
3. View structured observations, diagnosis, exact evidence ID, read-only fixture inspection and official runbook.
4. Compare with an ambiguous or injection fixture. Missing/conflicting evidence abstains without a model call; free-cap exhaustion never authorizes unverified actions.

## System
Browser (static HTML/CSS/JS, textContent rendering) → Cloudflare Worker (strict request schema, auth) → trusted fixture lookup + deterministic precheck → D1 atomic quota reservation → Workers AI Gemma 4 (structured function call) → strict policy validation → simulated read-only tool + curated runbook → visible trace. The baseline uses the same ground rules without inference.

The model proposes exactly one category, evidence list and diagnostic tool. Policy independently checks the category, exact evidence set and tool allowlist against the fixture. No actual Kubernetes API, shell, secret access, cloud write or remediation occurs. Tools are fixture simulations, not real cluster integrations. Future AGI ALK 0.3.8 runs local deterministic metric evaluation separately from the live model smoke test; hosted Future AGI activation is still pending.

## Constraints
Free Cloudflare plan confirmed before provisioning. Max 10 model calls per UTC day, bounded input and output, no user-provided raw logs, no paid plan. Fail closed if quota storage or model is unavailable; public deterministic fallback remains usable. No account required for baseline. Worker secret holds reviewer code; never commit it. D1 stores day/count only, not conversation data. The synthetic dataset is not a trustworthy source for production advice.

## Risks & next steps
Review evidence and measured results on every release. Expand incident data and real-model evaluation without claiming production readiness. A future real integration must establish trusted evidence provenance, read-only RBAC, isolation, secret redaction, audit and human approval. Final hackathon entry requires organizer access verification and submission before Jan 7, 2027, 23:59 IST.
