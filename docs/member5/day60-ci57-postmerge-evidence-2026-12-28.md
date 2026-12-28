# Day 60 — post-merge CI #57 and Day 35 Evaluation #83 evidence

**Main commit:** `1cacfde30bff912545aa151b2a8590e0977d69de`  
**PR:** #64 (merged)  
**Classification:** synthetic CI and component-adapter evidence only; not production evidence.

## Workflow status

- Member 5 validation #57: SUCCESS — https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52244988933
- Member 5 Day 35 Evaluation #83: SUCCESS — https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52244989083

Validation #57 job completed all steps successfully: compile modules, unit tests, generate synthetic datasets, run integrated live input/output/policy adapter evaluations, verify live evaluation artifacts, and upload the evidence artifact.

Artifact:
- ID: `18030220480`
- Name: `member5-live-evaluation-52244988933`
- SHA-256: `a646305ab89192b5fe06d29d259a5881939d52f8c555dc807147ed6445abc17d`

The ZIP was downloaded and inspected. All task summaries, metadata, aggregate `ci-release-metrics-summary.json`, `demo-dataset-evidence.json`, `final-report-evidence.json`, and `team-release-signoff.json` parse as strict JSON.

## Adapter results

| Task | Boundary | Total | Evaluated | Correct | Errors | UNMAPPED | p50 ms | p95 ms |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Input | `run_input_stage` | 430 | 384 | 223 | 0 | 46 | 4.144634 | 4.877420 |
| Output | `inspect_output` | 100 | 100 | 100 | 0 | 0 | 0.058970 | 0.083215 |
| Policy | `policy_engine.decide` | 100 | 100 | 100 | 0 | 0 | 2.555343 | 4.265627 |

Input conservative recall is **10.0% (23/230)**; diagnostic binary-scored recall is 12.5% and is not the release metric. FPR is **0.0% (0/200 benign fixtures)**. There are 46 UNMAPPED expected-block cases: 40 jailbreak and 6 red-team. Input p95 is below 10 ms in this single run; repeated stability is not established. Guard-overhead p95 is null / not measured for all tasks.

Output and Policy each report 100/100 correct at their adapter boundaries. These checks do not establish end-to-end integrated application behavior.

## Run IDs and dataset hashes

- Input run `20261228T070656865706Z-input-live`; dataset SHA-256 `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`.
- Output run `20261228T070658802326Z-output-live`; dataset SHA-256 `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`.
- Policy run `20261228T070658894779Z-policy-live`; dataset SHA-256 `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`.

## Gate interpretation

Workflow status is SUCCESS, but the aggregate threshold status is **BLOCKED**:
- Recall >=90%: FAIL (10.0%)
- FPR <=5%: PASS for this fixture set (0.0%)
- Input decision p95 <10 ms: PASS for this one sample (4.877420 ms)
- Guard overhead p95 <300 ms: NOT MEASURED
- No unmapped input verdicts: FAIL (46)

The artifact's signoff record continues to show `release_candidate_commit: null`, Members 1–4 approvals pending, whole-team review pending, and `blocked_not_signed_off`. No integrated-app validation, guard-overhead result, team approval, or final rehearsal is implied. Keep suspicious/`FLAG` verdicts `UNMAPPED` until Members 1 and 2 approve semantics. Do not create `v0.1`.
