# Member 4 Day 30 checkpoint — standalone lab policy engine

Completed 29 November 2026. Status: implementation checkpoint for review; no production or Member 1 pipeline integration claim.

## Correction and evidence

A matching `ALLOW` rule could previously downgrade a `suspicious` guard verdict. The engine now returns `FLAG` with `GUARD_SUSPICIOUS` in that conflict. The new regression passes. This does **not** resolve the 23 attack-labelled ALLOW cases in the 100-case Member 2 handoff; those cases arrive as clean with scores below the example policy thresholds and require detector/threshold triage with Member 2. The 100-case audit invariants pass after the correction.

Local verification: 30 policy unittest methods passed, including the 100-case Member 2 handoff, ten-prompt smoke run and Member 3 clean-output shape. Member 3's separate pipeline-contract suite passed 10 methods on 28 November. These are lab checks, not an accepted cross-member end-to-end pipeline.

## Standalone timing

`PYTHONPATH=. python3 policy-engine/benchmark_decision.py` on Darwin, 200 clean decisions including local JSONL append and `fsync`: mean 0.067 ms, p95 0.102 ms, max 0.445 ms. This single local sample excludes detector latency, HTTP proxy, model calls, concurrency, recovery and deployment overhead; do not cite it as end-to-end latency or Linux performance.

## Open gates

- Member 1's runnable proxy and call-point/sign-off are absent from the inspected branch.
- Member 2's 23 attack-labelled clean outcomes need triage; the policy cannot infer attack intent from an all-low score envelope.
- Member 3 output score names differ from the synthetic output-secret policy. Verified mask provenance and FLAG delivery are unagreed.
- No live forwarding, route-failure, rollback, distributed quota, audit retention or independent held-out accuracy evidence.
