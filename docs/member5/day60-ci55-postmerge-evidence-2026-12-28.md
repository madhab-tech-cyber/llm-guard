# Day 60 — post-merge CI #55 evidence

**Main commit:** `1edefdf485529d6124e3a96c2fe3db19a92a0676`  
**PR:** #63 (merged)  
**Classification:** synthetic CI adapter evidence only; not production evidence.

## Workflow status

- Member 5 validation #55: SUCCESS — https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52244580340
- Member 5 Day 35 Evaluation #81: SUCCESS — https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52244580453

Validation artifact:
- ID: `18029491663`
- Name: `member5-live-evaluation-52244580340`
- SHA-256: `096a139d869ae35ff405c98c4ce77f6d8c95a64434bbed7ac02b61179d31b9ac`

The downloaded ZIP was inspected. The three task summaries, metadata and aggregate `ci-release-metrics-summary.json` parse successfully with Python `json.loads`. This verifies the strict-JSON serialization fix added in PR #63 for this artifact.

## Adapter results

| Task | Boundary | Total | Evaluated | Correct | Errors | UNMAPPED | p50 ms | p95 ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Input | `run_input_stage` | 430 | 384 | 223 | 0 | 46 | 2.298011 | 2.896685 |
| Output | `inspect_output` | 100 | 100 | 100 | 0 | 0 | 0.028643 | 0.044506 |
| Policy | `policy_engine.decide` | 100 | 100 | 100 | 0 | 0 | 1.340772 | 1.448973 |

Input conservative recall is **10.0% (23/230)**; diagnostic binary-scored recall is 12.5% and is not the release metric. FPR is 0.0% (0/200 benign fixtures). There are 46 UNMAPPED expected-block cases: 40 jailbreak and 6 red-team. Input p95 is below 10 ms in this single run; repeated stability is not established. Guard-overhead p95 is null / not measured for all tasks.

Output and Policy each report 100/100 correct at their adapter boundaries. These checks do not establish end-to-end integrated application behavior.

## Run IDs and dataset hashes

- Input run `20261228T070358934700Z-input-live`; dataset SHA-256 `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`.
- Output run `20261228T070400088160Z-output-live`; dataset SHA-256 `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`.
- Policy run `20261228T070400147100Z-policy-live`; dataset SHA-256 `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`.

## Gate interpretation

The workflow runs succeeded, but the aggregate threshold status is **BLOCKED**:
- recall >=90%: FAIL (10.0%)
- FPR <=5%: PASS for this fixture set (0.0%)
- input decision p95 <10 ms: PASS for this one sample (2.896685 ms)
- guard overhead p95 <300 ms: NOT MEASURED
- no unmapped input verdicts: FAIL (46)

No release approval, team sign-off, integrated-app validation, guard-overhead result, or final rehearsal is implied. Keep suspicious/`FLAG` verdicts `UNMAPPED` until Members 1 and 2 approve semantics. Do not create `v0.1`.
