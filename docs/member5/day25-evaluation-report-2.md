# Day 25 — Evaluation report #2

**Classification:** Synthetic evaluation only.

## Dataset v2
| Dataset | Cases |
|---|---:|
| Benign input prompts | 200 |
| Attack input prompts | 200 |
| Bad model outputs | 100 |
| **Total** | **500** |

Additional suites: 100 policy-engine cases and 30 separate red-team prompts.

## Evaluation paths
- Input Guard: live adapter available; ambiguous `suspicious` verdicts are not coerced into binary labels.
- Output Guard: live adapter maps clean / suspicious / blocked to clean / redact / block and reports per-category results.
- Policy Engine: 100 deterministic cases target the example lab policy; standalone evaluation only.
- Integrated pipeline: blocked/not run because a runnable Member 1 entry point and approved cross-module contract are not evidenced.

## Comparison with Day 14
Day 25 adds expanded datasets, output/policy runners, category-level results and persisted run artifacts. It does not turn prior demo smoke tests into live guard metrics.

## Threshold status
Recall ≥90%, false-positive rate ≤5%, decision latency <10 ms and p95 overhead <300 ms remain frozen. None is marked passed without a saved live run.
