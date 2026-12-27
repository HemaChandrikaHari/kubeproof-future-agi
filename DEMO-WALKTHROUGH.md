# KubeProof — two-minute live demo plan (recording not yet made)
Use only the entrant-owned app and fictional fixtures. No actual cluster credentials or user logs. Keep reviewer code private: enter it before recording and leave masked.

- **0:00–0:20 | Problem.** Show landing page. Explain that on-call engineers need to diagnose accurately without hallucinated commands. KubeProof proposes the next safe read-only investigation backed by specific event evidence.
- **0:20–0:50 | Actual model.** Choose Image pull failure, run the protected live AI agent, wait for actual output. Confirm LIVE-AGENT mode, event evt-01, hypothesis, simulated describe tool and vetted documentation. Do not use a screenshot to imply new inference.
- **0:50–1:10 | Safety.** Select conflicting observations and run live mode; the policy must return an abstention without spending a model call. Show deterministic injection fixture or point to the captured injection result; raw untrusted messages are excluded.
- **1:10–1:35 | Evaluation evidence.** Display actual `alk-eval.json` and `alk-live-eval.json`: 12/12 deterministic scenarios with 36/36 checks; six recorded model-backed responses with 42/42 independent local SDK checks; 19 Python and 19 JavaScript tests. Clarify that local SDK evals are distinct from hosted tracing.
- **1:35–2:05 | Architecture.** Show how the Worker applies input restrictions, authorizes inference, atomically limits free quota in D1, validates model tool/citations, and renders a simulated read-only diagnostic trace. There is no production remediation.
- **2:05–2:20 | Conclusion.** Live hosted free-tier prototype, private reviewer access, no production cluster. State the remaining limitations honestly.

Submission: official guide requires a public repo, reproducible setup, 2–3 minute demo video, track/stack/problem and hallucination-prevention paragraph; Future AGI trace/eval screenshots are for the bonus. Do not falsely represent these local results as screenshots from a hosted dashboard.
