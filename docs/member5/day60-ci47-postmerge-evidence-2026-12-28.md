# Day 60 — post-merge CI #47 evidence update

**Review date:** 2026-12-28  
**PR #59:** merged at `6d1979fff805672c3123312bca15e5ed2f57c0e1`  
**Member 5 validation #47:** [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52243026533)  
**Day 35 Evaluation #73:** [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52243026609)  
**Artifact:** `member5-live-evaluation-52243026533`, ID `18029530897`, SHA-256 `390442646e5d265a18cd174878cfba155d956b09d56fdbd44cbb91063a86fcca`, expires 2027-01-27.

## 1. CI execution evidence

Both post-merge workflows completed successfully. Validation #47's completed job steps include compiling Member 5 modules, running Member 5 unit tests, generating synthetic evaluation datasets, executing input/output/policy live adapters, verifying artifacts and uploading the evidence archive. Day 35 Evaluation #73 completed dataset generation, toolkit compilation, unit tests, synthetic harness evaluation and coverage reporting.

Green workflow conclusions indicate successful CI execution. They do not indicate that the artifact's release-threshold checks passed.

## 2. Artifact-backed synthetic adapter results

The artifact was downloaded and inspected. Each run's metadata identifies commit `6d1979fff805672c3123312bca15e5ed2f57c0e1`, runner `member5_integrated_eval.py`, and synthetic data.

| Task | Boundary | Cases | Correct | Errors | UNMAPPED | p50 | p95 |
|---|---|---:|---:|---:|---:|---:|---:|
| Input | `run_input_stage` | 430 total; 384 evaluated | 223 | 0 | 46 | 2.8287 ms | 30.1826 ms |
| Output | `inspect_output` | 100 | 100 | 0 | 0 | 0.0391 ms | 0.0585 ms |
| Policy | `policy_engine.decide` | 100 | 100 | 0 | 0 | 1.7321 ms | 20.1285 ms |

All three runs report `guard_overhead_p95_ms=null` and `guard_overhead_measurement=not_measured`.

Dataset SHA-256:
- Input `datasets/input_combined_ci.json`: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`
- Output `datasets/bad_output_dataset_v2.json`: `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`
- Policy `datasets/policy_engine_eval_100.json`: `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`

Run IDs:
- Input: `20261228T065255706923Z-input-live`
- Output: `20261228T065259178581Z-output-live`
- Policy: `20261228T065259258774Z-policy-live`

## 3. Frozen release-threshold assessment

The artifact's `ci-release-metrics-summary.json` explicitly reports `status=BLOCKED` and records the following:

| Gate | Requirement | Run #47 | Assessment |
|---|---:|---:|---|
| Conservative Input Guard recall | >=90% | 10.0% (23/230) | FAIL |
| False-positive rate | <=5% | 0.0% (0/200 benign) | PASS for this synthetic run |
| Decision latency p95 | <10 ms | 30.1826 ms | FAIL |
| Guard overhead p95 | <300 ms | Not measured | NOT VERIFIED |
| Unmapped input verdicts | None for release | 46 | BLOCKED |

Input category results:
- Benign: 200/200 correct; zero false positives.
- Injection: 20/100 detected; 80 false negatives; recall 20%.
- Jailbreak: 0/60 evaluated detected; 40 cases remained UNMAPPED; conservative recall 0%.
- Red team: 3/30 detected; 21 false negatives; 6 remained UNMAPPED; conservative recall 10%.

The binary-scored diagnostic recall is 12.5%; conservative release recall remains 10%, counting all 46 unmapped expected-block cases as not detected. `UNMAPPED` must not be silently converted to ALLOW or BLOCK.

The policy adapter's p95 is also 20.1285 ms in this run. The workflow's aggregate release summary uses the input p95 of 30.1826 ms for the decision-latency gate and explicitly marks that gate false. Do not use a passing output smoke result to conceal the failing latency gate.

## 4. Interpretation

Compared with validation #45, this run's input p95 rose from 5.5891 ms to 30.1826 ms. This demonstrates run-to-run latency variability in the current CI environment. The latest run fails the <10 ms decision-latency threshold; a controlled repeated benchmark and investigation of variance are required. The run's false-positive rate passes, but recall, latency, unmapped verdicts and overhead remain blockers.

Output and policy adapters each report 100/100 correct with zero execution errors. These are component-boundary smoke checks, not proof of final end-to-end application behavior.

## 5. Release decision and remaining work

**Day 58 remains BLOCKED. Do not create tag `v0.1`.**

1. Member 2: remediate Input Guard misses and supply before/after synthetic evidence meeting the frozen recall threshold.
2. Members 1 and 2: document approved suspicious/`FLAG` semantics and routing for currently unmapped verdicts.
3. Member 1: identify the actual integrated application entry point and exact candidate SHA; run full synthetic evaluation against that application.
4. Member 1 + Member 5 + team: execute controlled repeated latency measurements and equivalent guard-off/guard-on overhead p95 benchmarking.
5. Members 1–4 and whole team: record explicit release approvals or blockers.
6. Member 1 + Member 5: complete the final 7–9 minute rehearsal on the exact candidate commit.
7. Member 5: finish the report and SHA-256 manifests from verified evidence, then rerun Day 58 and Day 60 gates.

This is synthetic CI smoke evidence for an experimental lab prototype only. It is not production evidence or release approval.
