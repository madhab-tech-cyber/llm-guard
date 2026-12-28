# Day 60 — post-merge CI #49 evidence

**Review date:** 2026-12-28  
**Reviewed merge commit:** `e2118ed5e97faadf5f8d45762fcce41b4fc9786b`  
**Validation #49:** [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52243328169)  
**Day 35 Evaluation #75:** [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52243328272)  
**Artifact:** `member5-live-evaluation-52243328169`, ID `18029042243`, SHA-256 `4aa834f9637fc565d44af93ec82747553171a001ae52866462d509aa1a3bbb40`, expires 2027-01-27.

## 1. CI execution evidence

Both post-merge workflows completed successfully on `e2118ed5e97faadf5f8d45762fcce41b4fc9786b`. Validation #49 compiled Member 5 modules, ran Member 5 unit tests, generated synthetic datasets, ran input/output/policy live adapters, verified artifacts and uploaded the evidence archive. Day 35 Evaluation #75 completed dataset generation, compilation, unit tests, fast synthetic harness evaluation and coverage reporting.

The downloaded artifact was inspected. Run metadata identifies `member5_integrated_eval.py`, synthetic data classification, and the same merge commit.

## 2. Latest synthetic adapter results

| Task | Boundary | Cases | Correct | Errors | UNMAPPED | p50 | p95 |
|---|---|---:|---:|---:|---:|---:|---:|
| Input | `run_input_stage` | 430 total; 384 evaluated | 223 | 0 | 46 | 2.2409 ms | 3.3592 ms |
| Output | `inspect_output` | 100 | 100 | 0 | 0 | 0.0275 ms | 0.0406 ms |
| Policy | `policy_engine.decide` | 100 | 100 | 0 | 0 | 9.8238 ms | 99.6109 ms |

Input conservative recall is **10.0% (23/230)** against the frozen **>=90%** requirement. Mapped-only diagnostic recall is 12.5%; it is not the release metric. FPR is **0.0% (0/200 benign)** against **<=5%**. Input p95 is **3.3592 ms** against **<10 ms** in this run. Guard-overhead p95 is **not measured**. The 46 unmapped expected-block cases comprise 40 jailbreak and 6 red-team cases.

Output and Policy each report 100/100 correct and zero execution errors. Policy p95 is 99.6109 ms in this run; this is an adapter timing, not a substitute for the defined Input decision-latency metric. It is an additional performance observation that merits investigation and repeated controlled measurement.

Dataset hashes:
- Input `datasets/input_combined_ci.json`: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`
- Output `datasets/bad_output_dataset_v2.json`: `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`
- Policy `datasets/policy_engine_eval_100.json`: `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`

Run IDs:
- Input: `20261228T065507588086Z-input-live`
- Output: `20261228T065508760959Z-output-live`
- Policy: `20261228T065508829689Z-policy-live`

## 3. Threshold summary

The artifact's `ci-release-metrics-summary.json` reports `status=BLOCKED`:
- Recall 10.0%: FAIL.
- No unmapped input verdicts: FAIL (46 remain).
- FPR 0.0%: PASS for this synthetic run.
- Input decision p95 3.3592 ms: PASS for this run.
- Guard-overhead p95: null / not measured; FAIL to verify.

The summary file contains an extra trailing literal escape after its JSON object and is not parseable as a strict JSON document. The measurements above were independently read from the three valid per-task metadata and summary files; the displayed threshold outcomes are transcribed from the summary's visible fields. Preserve this artifact-format defect as a tooling note; do not silently rewrite the downloaded artifact or imply it is valid JSON.

## 4. Interpretation and release posture

This run's Input p95 is below 10 ms, unlike validation #47's 30.1826 ms. Earlier and later runs show material runner variability. This single passing sample does not establish stable latency performance; repeated controlled measurements are still required.

The primary blocker remains Input Guard recall at 10%, with 46 suspicious verdicts unmapped. Guard overhead is unmeasured, the final integrated application is not verified, and owner/team approvals remain pending. Day 58 remains **BLOCKED**. Do not create `v0.1`.

## 5. Required next actions

1. Member 2: remediate Input Guard misses and provide before/after synthetic evaluation meeting the frozen recall threshold.
2. Members 1 and 2: approve suspicious/`FLAG` semantics and routing; preserve `UNMAPPED` until semantics are explicitly agreed.
3. Member 1: provide integrated application entry point, candidate SHA and full integrated synthetic evaluation.
4. Member 1 + Member 5 + team: repeat controlled latency tests and measure equivalent guard-off/guard-on overhead p95.
5. Members 1–4 and whole team: record explicit approvals or blockers.
6. Member 1 + Member 5: perform the final 7–9 minute rehearsal on the exact candidate commit.
7. Member 5: complete report and hash manifests from verified evidence, then rerun Day 58 and Day 60 gates.

This is synthetic CI smoke evidence for an experimental lab prototype only, not production evidence or release approval.
