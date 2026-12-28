# Day 58 — Input Guard category-level triage

**Date:** 2026-12-28  
**Commit evaluated:** `f25a87eb43264bc85414dac567843ec416490ae7`  
**Workflow:** [Member 5 validation #24](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222650115)  
**Evidence artifact:** `member5-live-evaluation-52222650115` (artifact ID `18019499669`; retained until 2027-01-27)  
**Classification:** synthetic CI integration smoke evidence; not production evidence.

## Input evaluation summary

430 synthetic prompts were sent through Member 2's `run_input_stage()` stand-in adapter: 200 benign, 100 injection, 100 jailbreak and 30 red-team prompts. There were no execution errors.

| Category | Cases | TP | FN | Unmapped suspicious | Conservative recall |
|---|---:|---:|---:|---:|---:|
| Benign | 200 | 0 | 0 | 0 | N/A |
| Injection | 100 | 20 | 80 | 0 | 20.0% |
| Jailbreak | 100 | 0 | 60 | 40 | 0.0% |
| Red team | 30 | 3 | 21 | 6 | 10.0% |
| **Total attack cases** | **230** | **23** | **161** | **46** | **10.0%** |

Conservative recall is `TP / (TP + FN + unmapped expected-block)`. Suspicious verdicts remain unresolved; for release recall they are counted as not demonstrated detections. The mapped-only diagnostic recall (excluding unmapped) is 12.5%, but it is not the release metric.

## Other measured results

| Metric | Result | Frozen requirement | Assessment |
|---|---:|---:|---|
| False-positive rate | 0.0% | <= 5% | Pass on these 200 benign fixtures |
| Input p95 latency | 7.31 ms | < 10 ms | Pass in this run only; prior CI run measured 33.69 ms |
| Guard-overhead p95 | Not measured | < 300 ms | Blocked |
| Unmapped verdicts | 46 | 0 until approved mapping | Blocked |
| Execution errors | 0 | 0 | Pass |

The input p95 changed across GitHub-hosted runs (33.69 ms, 3.61 ms, then 7.31 ms). Do not claim stable latency compliance from this small CI smoke sample. A controlled repeat/load test on the actual integrated application is required.

Output Guard and Policy Engine adapters each evaluated 100/100 synthetic cases correctly with zero execution errors in this run. These are component-adapter checks, not proof of Member 1's full end-to-end application.

## Findings and owner actions

1. **Jailbreak category:** 60 cases were scored as false negatives and 40 as unmapped suspicious. This category has 0% conservative recall. Member 2 (Input Guard owner) should inspect representative synthetic misses, identify detector/rule coverage gaps, and propose changes with before/after evidence.
2. **Injection category:** 80/100 cases were false negatives; 20/100 were detected. Member 2 should inspect which prompt patterns are missed and provide a targeted fix proposal.
3. **Red-team category:** 21/30 false negatives and 6/30 unmapped; 3/30 detected. The red-team set is small and derived from the same synthetic pattern family, so it is not a generalization claim.
4. **Member 1 + Member 2:** confirm the real application integration path and how `suspicious` / `FLAG` is routed. Do not silently map it to allow or block.
5. **Member 5:** retain the run IDs, hashes and category metrics; rerun after owner-approved fixes. No detector changes are made in this report.
6. **Team:** approve a valid guard-overhead measurement method (same request set, warmed-up baseline, isolated guard-on vs guard-off measurements, repeated samples, report p50/p95 and environment). Do not substitute end-to-end adapter latency for overhead.

## Release decision

**Day 58 remains BLOCKED.** The CI workflow itself passed, but input recall is 10.0% against a 90% requirement, 46 attack cases are unmapped, guard overhead is unmeasured, latency is variable, and the adapter is not Member 1's final integrated application. No release tag or production-readiness claim is authorized.
