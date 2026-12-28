# Day 60 — post-merge CI #42 evidence update

**Review date:** 2026-12-28  
**PR:** [#57](https://github.com/madhab-tech-cyber/llm-guard/pull/57) — merged  
**Merge commit:** `07d3539d3c6a460ebe29f3bdd36394b87c125bae`  
**Validation workflow:** [Member 5 validation #42](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52242358129) — SUCCESS  
**Day 35 workflow:** [Member 5 Day 35 Evaluation #68](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52242358052) — SUCCESS  
**Artifact:** `member5-live-evaluation-52242358129`, ID `18027154327`, SHA-256 `62643f5e66d83a008b0eea927789c4f98c3ba4d2260f82f64f33217790543300`, expires 2027-01-27.

## 1. What passed

The post-merge validation #42 job completed successfully. Its recorded steps include compiling Member 5 modules, running Member 5 unit tests, generating synthetic evaluation datasets, executing the input, output and policy live-adapter evaluations, verifying evidence artifacts and uploading the artifact above. Day 35 Evaluation #68 also completed successfully.

These are CI workflow execution results. They do not mean the frozen release thresholds passed.

## 2. Artifact-backed measurements

All cases and datasets in this artifact are classified synthetic. The metadata records runner `member5_integrated_eval.py` and these integration boundaries:

| Task | Boundary | Cases | Correct | p50 | p95 | Overhead p95 |
|---|---|---:|---:|---:|---:|---|
| Input | `run_input_stage` | 430 total; 384 evaluated; 46 unmapped | 223 | 2.313 ms | 3.421 ms | Not measured |
| Output | `inspect_output` | 100 | 100 | 0.029 ms | 0.042 ms | Not measured |
| Policy | `policy_engine.decide` | 100 | 100 | 1.377 ms | 2.207 ms | Not measured |

Input dataset SHA-256: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`  
Output dataset SHA-256: `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`  
Policy dataset SHA-256: `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a`

The artifact metadata records `git_commit=1244cb19d50fb5062f2d88e6d5b3325d45db6be1` for each adapter run. This is recorded as artifact metadata and is not substituted for the PR merge commit above.

## 3. Frozen threshold assessment

| Gate | Requirement | Run #42 result | Assessment |
|---|---:|---:|---|
| Conservative Input Guard recall | >=90% | 10.0% (23/230) | FAIL |
| False-positive rate | <=5% | 0.0% (0/200 benign) | PASS for this synthetic run |
| Input decision latency p95 | <10 ms | 3.421 ms | PASS for this run only |
| Guard overhead p95 | <300 ms | Not measured | NOT VERIFIED |
| Unmapped input verdicts | None for release | 46 | BLOCKED |

The 46 unmapped cases comprise 40 jailbreak cases and 6 red-team cases. Category results:

- Injection: 20/100 detected; 80 false negatives; recall 20%.
- Jailbreak: 0/60 evaluated detected; 40 cases remained UNMAPPED; conservative recall 0%.
- Red team: 3/30 detected; 21 false negatives; 6 cases remained UNMAPPED; conservative recall 10%.

The binary-scored diagnostic recall is 12.5%, but release recall remains the conservative 10.0%. UNMAPPED is not silently converted to ALLOW or BLOCK.

Output and policy adapter smoke tests each report 100/100 correct with zero execution errors. They remain component-boundary checks, not proof of the final end-to-end application.

The artifact's `ci-release-metrics-summary.json` explicitly reports `status=BLOCKED`. The successful GitHub workflow status means the smoke evaluation ran and its evidence was uploaded; it does not mean the threshold gate passed.

## 4. Release decision and remaining work

**Day 58 remains BLOCKED. Do not create tag `v0.1`.**

Outstanding work remains:

1. Member 2: remediate Input Guard misses and provide before/after synthetic evidence meeting the frozen recall threshold.
2. Members 1 and 2: approve and document suspicious/FLAG semantics and routing for all currently unmapped cases.
3. Member 1: identify the exact integrated application entry point and candidate commit, then run full synthetic evaluation against that application.
4. Member 1 + Member 5 + team: run a controlled equivalent guard-off/guard-on benchmark and record guard-overhead p95.
5. Members 1–4 and the whole team: record explicit release approvals or blockers.
6. Member 1 + Member 5: complete the timed 7–9 minute final-build rehearsal and preserve real evidence.
7. Member 5: finish the report and SHA-256 manifests only from verified evidence; rerun the Day 58 and Day 60 gates.

The team sign-off artifact still has a null release candidate, all four owner approvals pending, whole-team review pending and unresolved blockers. Pending is not approval.

## 5. Safety and scope

This is synthetic CI smoke evidence for an experimental lab prototype. It is not production evidence, does not establish real-world detection effectiveness, and does not constitute release approval.
