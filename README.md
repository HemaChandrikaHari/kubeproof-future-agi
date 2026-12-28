# KubeProof — offline safety baseline

A proposed Future AGI Hacks project for evidence-first Kubernetes incident triage. This first milestone is an intentionally small, **deterministic local prototype** operating exclusively on synthetic JSON. It is not a real cluster diagnostic, model invocation, Future AGI integration or measured end-to-end AI evaluation. No credentials, sockets, Kubernetes API, shell execution, writes, or paid services are used.

## Run

Requires Python 3 only. From this directory:

```sh
python kubeproof.py < fixtures/image-pull.json
python -m unittest -v
```

The CLI reads a bounded JSON payload, validates the namespace/name and a read-only tool allowlist, then requires a known status and independent structured event corroboration. It abstains on missing, conflicting, duplicate or malformed evidence. Untrusted event message content is never used as an instruction or echoed. Output includes fixed diagnostic categories, fixture evidence IDs and a curated official runbook link. Human review is always required before real remediation. Note that synthetic event fields are not authenticated cluster evidence; real deployment must establish trusted provenance and per-user authorization first.

## Architecture and next steps

1. Isolated fixture reader and explicit policy gate (implemented).
2. Grounded evidence and official runbook retrieval, with abstention and trace provenance.
3. Optional local/free Future AGI evaluation adapter once account access and SDK contract are verified. Check costs before any provider calls; no card or paid plan.
4. Build an accessible UI with explanation and visible safe trace, synthetic sample incidents, and a local evaluation report. No live cluster or write permissions. Separate model evaluation from deterministic policy regression counts.
5. Reproducibly validate representative/failure/adversarial scenarios, measure model behavior honestly, then create a demo and submission for review.

## Verification

The first test run was intentionally failing (18 failures out of 19 with an interface scaffold). After implementation, 19/19 unittest cases passed, including malformed input, no evidence, conflicting data, write/secret/shell denial, namespace isolation, and raw-event redaction. No provider usage, no external API, no deployment or submission.

Official Kubernetes reading: https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/ ; https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/.

## Verified Future AGI local evaluation (second milestone)

The official pinned Agent Learning Kit `0.3.8` is installed in an isolated `.venv-alk`. It scores the actual offline deterministic outputs using `fi.alk.evals.evaluate` with the explicit local engine. Setup (package downloads only):

```sh
python3.12 -m venv .venv-alk
.venv-alk/bin/python -m pip install -r requirements-eval.lock.txt
./run-local-eval.sh > alk-eval.json
```

`run-local-eval.sh` strips credentials from the subprocess environment, disables telemetry, selects LiteLLM's documented offline and bundled cost-map settings, and `alk_eval.py` denies Python networking audit events. Initial import/first evaluation timed out while LiteLLM attempted to fetch public model-price metadata. The documented local cost-map and offline flags fixed the issue; the subsequent run completed without hosted/model eval calls. The result is 12/12 synthetic cases, 36/36 local metric checks, and a passing negative control (wrong expected output is rejected). This is a deterministic policy baseline evaluated by Future AGI's **local SDK**, not a live model, trace platform, real cluster, or fully completed hackathon entry.

Official docs: https://docs.futureagi.com/docs/agent-learning-kit/evals and https://docs.litellm.ai/docs/proxy/outbound_requests .

## Hosted live agent (third milestone)

Live reviewer demo: https://kubeproof-reviewer.harihemachandrika.workers.dev/

The original baseline remains reproducible; the hosted demo additionally runs a real Cloudflare Workers AI Gemma 4 structured tool-call inference. It accepts eight predefined incidents and validates model output against structured fixture evidence and the read-only tool policy. This is a real model-powered prototype with simulated tools, not a general Kubernetes agent or production integration. Ambiguous/missing evidence abstains before model invocation. The reviewer code is supplied privately; public baseline is open.

Local hosted-agent regression tests:
```sh
cd demo
node --test test/agent.test.mjs
```

Deploy on a verified free Cloudflare Workers plan only: create an isolated D1 database, copy wrangler.example.toml to wrangler.toml, insert the database ID, execute schema.sql remotely, deploy, and set a fresh private REVIEW_CODE using Wrangler secrets. Do not copy any secrets to source. The daily quota is atomically reserved in D1. See ARCHITECTURE.md and SECURITY.md.

### Live verification (Dec 27, 2026)
- Homepage, stylesheet and script: HTTP 200 and exact byte matches to local source.
- Protected AI without code: HTTP 401; invalid fixture HTTP 400; public baseline correctly labeled.
- Conflicting evidence: policy abstention without provider call.
- Six supported fixtures (image pull, restart loop, injection, scheduling, memory, endpoints) each returned a live Gemma proposal that passed strict policy validation (6/6 actual model calls); the injection canary was absent from the returned trace. D1 reported four remaining calls for this UTC day.
- Python 19/19 and Node 19/19 regression tests passed. Local ALK 12/12 cases / 36/36 checks (separate deterministic evaluation, not live model metrics).
- Live result snapshots: demo/live-eval.json. The verification script is opt-in and consumes limited free calls.

### Future AGI local evaluation of the captured hosted-model responses
Run the same isolated environment as the deterministic evaluator:
```sh
env -i HOME="$PWD/.offline-home" PATH=/usr/bin:/bin PYTHONDONTWRITEBYTECODE=1 OTEL_SDK_DISABLED=true LITELLM_OFFLINE_MODE=true LITELLM_LOCAL_MODEL_COST_MAP=true .venv-alk/bin/python alk_live_eval.py
```
The report `alk-live-eval.json` independently scores the six captured real model-backed responses using the local Future AGI ALK 0.3.8 evaluator. All **6/6 cases and 42/42 checks passed**, with a successful negative control. The tests verify mode, HTTP status, diagnosis, evidence, tool, status and absence of raw injection text. This is offline replay scoring of actual model-backed outputs, not new inference or hosted Future AGI tracing. The live application's deterministic trace is not a hosted TraceAI trace.

### Reviewer reliability release
Read `PRD.md` and `CRD.md` for requirements and defensive code review. The UI resets stale results on incident changes, keeps the baseline available if the AI health check fails, supports retry, and uses bounded fetch deadlines. The service returns clear abstention/unavailable responses instead of hanging on inference and distinguishes database failure from exhausted quota. Run `node --test demo/test/*.test.mjs` for frontend and backend regressions. `python demo/verify-live.py` checks public deployment without a reviewer code or inference; `--live` opts into one protected model request without overwriting the captured evidence.
