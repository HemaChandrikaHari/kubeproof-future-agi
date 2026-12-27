# Safety and security
- Protected model route; public deterministic baseline. High entropy secret in Worker secret storage, compared via SHA-256 digest and constant-time comparison. Never put reviewer code in URLs or source.
- Exact enum/schema for fixtures and modes, 1 KiB streamed body cap. No custom user inputs are sent to the provider.
- Raw synthetic injection message excluded before model call and before rendering; model output must exactly match evidence IDs, expected category and allowed diagnostic tool. Invalid response abstains.
- D1 atomic quota (10 calls/day UTC) before provider invocation; no real cluster or write tools. Model timeout/provider error returns abstention, not fabricated inference.
- Browser text-safe rendering and restrictive CSP; no analytics or third-party scripts in app. Use a fresh high-entropy secret for any deployment.
- Free-plan service availability is not guaranteed. Do not retry repeatedly when unavailable; use baseline.
