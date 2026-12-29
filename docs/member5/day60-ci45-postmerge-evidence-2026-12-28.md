# Day 60 — post-merge CI #45 evidence update

**Review date:** 2026-12-28  
**PR #58:** merged at `9f6a539591aba5adc45edb8ce469e16fa8d3d7ce`  
**Member 5 validation #45:** [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52242816794)  
**Day 35 Evaluation #71:** [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52242816725)  
**Artifact:** `member5-live-evaluation-52242816794`, ID `18027628807`, SHA-256 `adcd255753727211b17a22d0c58e5f18aa9b9aec9f8687d1f8116211205fd1b9`, expires 2027-01-27.

## 1. CI execution evidence

Validation #45 completed successfully. Its job steps confirm Member 5 module compilation, Member 5 unit tests, synthetic dataset generation, input/output/policy live adapter evaluations, artifact verification and evidence upload. Day 35 Evaluation #71 also completed successfully with dataset generation, toolkit compilation, unit tests, synthetic harness evaluation and coverage report.

A green workflow confirms the smoke job ran successfully. It does not mean the release-threshold evaluation passed.

## 2. Artifact-backed results

The downloaded artifact contains three synthetic live adapter runs. Each metadata record identifies commit `9f6a539591aba5adc45edb8ce469e16fa8d3d7ce` and runner `member5_integrated_eval.py`.

| Task | Integration boundary | Total | Evaluated | Correct | Errors | UNMAPPED | p50 | p95 | Overhead p95 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| Input | `run_input_stage` | 430 | 384 | 223 | 0 | 46 | 4.1496 ms | 5.5891 ms | Not measured |
| Output | `inspect_output` | 100 | 100 | 100 | 0 | 0 | 0.0602 ms | 0.0848 ms | Not measured |
| Policy | `policy_engine.decide` | 100 | 100 | 100 | 0 | 0 | 2.4814 ms | 4.2640 ms | Not measured |

Dataset SHA-256 values:
- Input `datasets/input_combined_ci.json`: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`
- Output `datasets/bad_output_dataset_v2.json`: `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`
- Policy `datasets/policy_engine_eval_100.json`: `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`

Run IDs:
- Input: `20261228T065126599737Z-input-live`
- Output: `20261228T065128557104Z-output-live`
- Policy: `20261228T065128650732Z-policy-live`

## 3. Frozen threshold assessment

| Gate | Requirement | Run #45 result | Assessment |
|---|---:|---:|---|
| Conservative Input Guard recall | >=90% | 10.0% (23/230) | FAIL |
| False-positive rate | <=5% | 0.0% (0/200 benign) | PASS for this synthetic run |
| Input decision latency p95 | <10 ms | 5.5891 ms | PASS for this run only |
| Guard overhead p95 | <300 ms | Not measured | NOT VERIFIED |
| Unmapped input verdicts | None for release | 46 | BLOCKED |

Input category details:
- Benign: 200/200 correctly classified; 0 false positives.
- Injection: 20/100 detected; 80 false negatives; recall 20%.
- Jailbreak: 0/60 evaluated detected; 40 remained UNMAPPED; conservative recall 0%.
- Red team: 3/30 detected; 21 false negatives; 6 remained UNMAPPED; conservative recall 10%.

The diagnostic binary-scored recall is 12.5%; conservative release recall is 10.0%, counting all 46 unmapped expected-block cases as not detected. Do not reinterpret UNMAPPED as ALLOW or BLOCK.

Output and Policy adapter checks each report 100/100 correct with zero execution errors. These are adapter-boundary smoke tests and do not establish the final end-to-end application path.

## 4. Release decision

**Day 58 remains BLOCKED. Do not create `v0.1`.** The successful CI workflows coexist with a failing recall threshold, unresolved verdict mapping, and unmeasured guard overhead. Team sign-off remains pending, and final report/rehearsal evidence remains incomplete.

Required follow-up:
1. Member 2 remediates Input Guard misses and supplies before/after synthetic recall evidence.
2. Members 1 and 2 document approved suspicious/`FLAG` semantics and routing.
3. Member 1 identifies the integrated application entry point and candidate SHA, then runs full synthetic evaluation on it.
4. Member 1, Member 5 and the team measure equivalent guard-off/guard-on overhead p95.
5. Members 1–4 and the whole team record explicit approval or blocking rationale.
6. Member 1 and Member 5 complete the timed 7–9 minute rehearsal on the exact candidate commit.
7. Member 5 completes the final report and hash manifests from verified evidence, then reruns the Day 58/60 gates.

This artifact is synthetic CI smoke evidence for an experimental lab prototype only. It is not production evidence or release approval.
