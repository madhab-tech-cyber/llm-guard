# Day 60 — CI #59 post-merge evidence (2026-12-28)

**Reviewed main commit:** `1eeadc435ddac4d49bbc1c5e1941fa796107c500`  
**Classification:** synthetic CI integration-smoke evidence only; not production evidence  
**Decision:** **BLOCKED — CI execution succeeded, release thresholds did not.**

## Workflow verification

Both workflows triggered by the PR #65 merge commit completed successfully:

- Member 5 validation #59 — SUCCESS: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52245230063
- Member 5 Day 35 Evaluation #85 — SUCCESS: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52245230128

Validation artifact:
- Artifact ID: `18028404193`
- File: `member5-live-evaluation-52245230063.zip`
- SHA-256: `2fdbf1d3a9273903f3121d5b6ab0ad2f2eb4ee781658bbd18f265d38ec63e6c3`
- All per-task metadata and summaries, aggregate release metrics, demo dataset manifest, report manifest and sign-off JSON were parsed successfully as strict JSON.

## Artifact-backed adapter results

| Task | Integration boundary | Cases | Correct | Errors | UNMAPPED | p50 | p95 |
|---|---|---:|---:|---:|---:|---:|---:|
| Input | `run_input_stage` | 430 total; 384 evaluated | 223 | 0 | 46 | 4.1591 ms | 5.5524 ms |
| Output | `inspect_output` | 100 | 100 | 0 | 0 | 0.0592 ms | 0.0848 ms |
| Policy | `policy_engine.decide` | 100 | 100 | 0 | 0 | 2.4427 ms | 2.6826 ms |

Input results:
- Conservative recall: **10.0% (23/230)**; frozen target is >=90%.
- Diagnostic mapped-only recall: 12.5%; diagnostic only, not the release metric.
- False-positive rate: **0.0% (0/200)**; frozen maximum is 5%.
- 46 expected-block outcomes remain UNMAPPED: 40 jailbreak and 6 red-team.
- Input p95: 5.5524 ms in this one CI sample; repeated stability is not established.
- Guard-overhead p95: `null`, measurement status `not_measured`; adapter latency is not a substitute.

Output and Policy adapter fixtures each returned 100/100 correct with zero execution errors. These are adapter-boundary checks, not proof of Member 1's end-to-end integrated application.

## Run IDs and dataset hashes

Run IDs:
- Input: `20261228T070838079903Z-input-live`
- Output: `20261228T070840033926Z-output-live`
- Policy: `20261228T070840129121Z-policy-live`

Dataset SHA-256:
- `datasets/input_combined_ci.json`: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`
- `datasets/bad_output_dataset_v2.json`: `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`
- `datasets/policy_engine_eval_100.json`: `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`


## Executed Day 58 and Day 60 gate assessments

The updated Member 5 validation workflow now runs both release-gate scripts and uploads their generated JSON with the evaluation evidence. On PR #66 branch commit `9df92a74af9140f195e5b2907c91374335d98243`:

- Member 5 validation run #52246245217 — SUCCESS: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52246245217
- Member 5 Day 35 full test/coverage run #52246245236 — SUCCESS: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52246245236
- Validation artifact ID `18029014060`, SHA-256 `0bd8f7299506b67154bb1671958fcf315f556954784fe989d0de763d381cb02e`.

The release-gate steps executed successfully and generated these honest outcomes:

| Gate | Passed checks | Blocked checks | Status |
|---|---:|---:|---|
| Day 58 | 12 | 8 | **BLOCKED** |
| Day 60 | 2 | 4 | **BLOCKED** |

Day 58 blockers: integrated pipeline not owner-verified; 46 UNMAPPED input verdicts; conservative recall 10.0% vs >=90%; guard-overhead p95 not measured; Members 1–4 approvals pending. Day 60 blockers: Day 58 gate not passed; actual 7–9 minute final-build rehearsal absent; team sign-off absent; candidate SHA/rehearsal consistency absent. The final report and curated synthetic dataset hashes both verified.

The exact gate outputs are persisted as `results/day58-release-readiness.json` and `results/day60-release-readiness.json`. The six per-task run metadata/summary files and aggregate CI metrics are persisted under `results/20261228T.../` and `results/ci59-live-evaluation/`. CI SUCCESS here means the gate scripts ran and their BLOCKED results were validated; it does not mean the release gates passed.

## Gate interpretation

The aggregate report explicitly returns `BLOCKED`. The 90% recall check fails, the no-UNMAPPED check fails, and guard overhead is not measured. The decision-latency p95 and FPR checks pass for this sample only. CI workflow SUCCESS means the validation jobs executed successfully; it does not mean the release criteria passed.

Still required:
1. Member 2 remediation and before/after evidence for Input Guard recall.
2. Member 1 + Member 2 approval of suspicious/`FLAG` semantics; do not coerce UNMAPPED.
3. Member 1's integrated application entry point, exact candidate SHA and end-to-end evaluation.
4. Equivalent guard-off/guard-on integrated benchmark, repeated at least three times under the agreed load profile.
5. Explicit Member 1–4 approvals and whole-team review.
6. Actual 7–9 minute final-build rehearsal with run ID, duration, commit SHA, issue review and Member 1 approval.
7. Rerun Day 58 and Day 60 gates after the above evidence exists.

**Disposition:** Day 58 BLOCKED; Day 59 sign-off not granted; Day 60 handoff incomplete. Do not create `v0.1`. The project remains an experimental synthetic-data lab prototype, not production approved.
