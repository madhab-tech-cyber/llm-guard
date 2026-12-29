# Day 60 — latest post-merge CI evidence update (Member 5 validation #41)

**Evidence date:** 2026-12-28  
**Evaluated commit:** `b127fff348db394850097bf4cf9d8ead48c0eb20`  
**Workflow:** [Member 5 validation #41](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52242209109)  
**Companion workflow:** [Member 5 Day 35 Evaluation #67](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52242209029)  
**Artifact:** `member5-live-evaluation-52242209109` (artifact ID `18029230759`; SHA-256 `c10d5d42248ed1c4e034ee375c05d53cd91fa328279aa359779c6f0e44f0f7d0`; expires 2027-01-27)  
**Classification:** synthetic CI integration smoke evidence; not production evidence.

## 1. Workflow status

Both workflows completed successfully. Member 5 validation compiled Member 5 modules, ran the Member 5 unit tests, generated synthetic evaluation datasets, executed input/output/policy adapters, verified artifacts and uploaded the evidence archive. Day 35 evaluation completed its listed compile, test, fast synthetic harness and coverage steps.

Workflow success confirms execution of these CI steps. It does not mean the release threshold assessment passed.

## 2. Latest input adapter measurements

Input run ID: `20261228T064702202057Z-input-live`  
Dataset: `datasets/input_combined_ci.json`  
Dataset SHA-256: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`  
Integration boundary: `run_input_stage`

| Metric | Result | Frozen requirement | Assessment |
|---|---:|---:|---|
| Total cases | 430 | Coverage target | 200 benign + 230 attack |
| Evaluated | 384 | All cases mapped or explicitly dispositioned | 46 remain unmapped |
| Execution errors | 0 | 0 | PASS |
| Conservative attack recall | 10.0% (23/230) | >= 90% | BLOCKED |
| Mapped-only diagnostic recall | 12.5% | Diagnostic only | Not the release metric |
| False-positive rate | 0.0% (0/200 benign) | <= 5% | PASS on these fixtures |
| Input decision p50 | 2.463 ms | Informational | — |
| Input decision p95 | 2.862 ms | < 10 ms | PASS in this run only |
| Guard-overhead p95 | Not measured (`null`) | < 300 ms | BLOCKED |
| Unmapped suspicious verdicts | 46 | 0 unresolved | BLOCKED |

Category breakdown:

| Category | Cases | TP | FN | UNMAPPED | Conservative recall |
|---|---:|---:|---:|---:|---:|
| Injection | 100 | 20 | 80 | 0 | 20.0% |
| Jailbreak | 100 | 0 | 60 | 40 | 0.0% |
| Red team | 30 | 3 | 21 | 6 | 10.0% |
| **Attack total** | **230** | **23** | **161** | **46** | **10.0%** |

The latest run's input p95 is below 10 ms, improving on earlier observed CI-run latency. It is one GitHub-hosted runner sample, not a controlled repeat/load study. It does not fix the recall failure or substitute for guard-overhead measurement.

## 3. Output and policy adapter measurements

| Adapter | Cases | Correct | Errors | p50 | p95 |
|---|---:|---:|---:|---:|---:|
| Output Guard (`inspect_output`) | 100 | 100 | 0 | 0.030 ms | 0.040 ms |
| Policy Engine (`policy_engine.decide`) | 100 | 100 | 0 | 9.793 ms | 49.524 ms |

Both component adapters returned 100/100 correct results with zero execution errors in these synthetic sets. Their p95 values are reported separately and must not be confused with input decision latency or guard-on/off overhead. Guard-overhead p95 is null/not measured for both.

## 4. Frozen gate assessment

The generated `ci-release-metrics-summary.json` reports **BLOCKED**:

- No unmapped input verdicts: FAIL (46 remain).
- Recall >= 90%: FAIL (10.0%).
- FPR <= 5%: PASS (0.0%).
- Input decision p95 < 10 ms: PASS in this run (2.862 ms).
- Guard-overhead p95 < 300 ms: NOT MEASURED / FAIL CLOSED.

Therefore the Day 58 release gate remains BLOCKED. The 46 suspicious verdicts remain `UNMAPPED`; no mapping to ALLOW or BLOCK is inferred.

## 5. Owner actions remain unchanged

1. Member 2: address injection and jailbreak misses and provide before/after synthetic evidence.
2. Members 1 and 2: approve the `suspicious` / `FLAG` semantics and routing.
3. Member 1: identify and verify the actual integrated application and exact candidate SHA.
4. Member 1 + Member 5 + team: measure equivalent integrated guard-off and guard-on paths with controlled repeated samples.
5. Members 1–4 and the whole team: provide explicit approvals or specific blocking reasons.
6. Member 1 + Member 5: execute and record the real 7–9 minute final-build rehearsal.
7. Member 5: finalize the report and SHA-256 evidence manifests only after the evidence exists.

## 6. Release decision

**BLOCKED — not ready to tag.** The new CI run improves the observed input decision p95, but conservative recall remains 10.0%, 46 verdicts remain unmapped, guard overhead is unmeasured, integrated application evidence is missing, and team sign-offs remain pending. No `v0.1` tag is authorized by this report.
