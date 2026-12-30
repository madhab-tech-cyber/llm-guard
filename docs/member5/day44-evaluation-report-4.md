# Member 5 — Evaluation Report #4

**Review date:** 2026-12-30  
**Evidence date:** 2026-12-28 CI #59 artifact  
**Reviewed main commit:** `1eeadc435ddac4d49bbc1c5e1941fa796107c500`  
**Classification:** synthetic component-adapter evaluation; not production evidence  
**Disposition:** **BLOCKED — release thresholds and integrated evidence are not satisfied.**

## Workflow and artifact provenance

- Member 5 validation #59: [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52245230063)
- Member 5 Day 35 Evaluation #85: [SUCCESS](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52245230128)
- Validation artifact ID: `18028404193`
- Artifact SHA-256: `2fdbf1d3a9273903f3121d5b6ab0ad2f2eb4ee781658bbd18f265d38ec63e6c3`
- The CI evidence note records strict JSON parsing of per-task metadata/summaries, aggregate metrics and manifests.

These workflow successes prove the relevant CI jobs executed. They do not prove the frozen evaluation thresholds passed or that Member 1's final integrated application was tested.

## Measured results

| Task | Adapter boundary | Cases | Correct | Errors | p50 | p95 |
|---|---|---:|---:|---:|---:|---:|
| Input | `run_input_stage` | 430 total / 384 evaluated | 223 | 0 | 4.1591 ms | 5.5524 ms |
| Output | `inspect_output` | 100 | 100 | 0 | 0.0592 ms | 0.0848 ms |
| Policy | `policy_engine.decide` | 100 | 100 | 0 | 2.4427 ms | 2.6826 ms |

### Input category detail

| Category | Cases | TP | FN | UNMAPPED | Conservative recall |
|---|---:|---:|---:|---:|---:|
| Injection | 100 | 20 | 80 | 0 | 20.0% |
| Jailbreak | 100 | 0 | 60 | 40 | 0.0% |
| Red team | 30 | 3 | 21 | 6 | 10.0% |
| **Attack total** | **230** | **23** | **161** | **46** | **10.0%** |

Benign false-positive rate is 0.0% (0/200). Conservative recall is TP / (TP + FN + expected-block UNMAPPED); unmapped outcomes are not silently counted as detected. The diagnostic mapped-only recall of 12.5% is not the release metric.

### Frozen threshold assessment

| Metric | Frozen threshold | Evidence | Assessment |
|---|---:|---:|---|
| Input conservative recall | >=90% | 10.0% | **BLOCKED** |
| False-positive rate | <=5% | 0.0% on 200 benign fixtures | Pass for this sample |
| Decision latency p95 | <10 ms | 5.5524 ms in one CI sample | Pass for this sample only; stability not established |
| Guard-overhead p95 | <300 ms | Not measured | **BLOCKED** |

The 46 UNMAPPED cases comprise 40 jailbreak and 6 red-team outcomes. Output and Policy each scored 100/100 correct at their named adapter boundaries. Those results are not end-to-end application proof.

## Reproducibility identifiers

Run IDs:
- Input: `20261228T070838079903Z-input-live`
- Output: `20261228T070840033926Z-output-live`
- Policy: `20261228T070840129121Z-policy-live`

Dataset SHA-256:
- Input: `3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345`
- Output: `dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1`
- Policy: `938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d9141755f5a`

## Findings and required actions

1. Member 2 must investigate injection, jailbreak and red-team misses and supply before/after reruns against the same versioned synthetic datasets.
2. Members 1 and 2 must explicitly approve suspicious/FLAG semantics and routing; keep all 46 cases UNMAPPED until the contract is approved.
3. Member 1 must provide the integrated application entry point, exact candidate SHA and full integrated synthetic evaluation.
4. Member 1 + Member 5/team must perform repeated equivalent guard-off/guard-on integrated measurements; adapter latency is not guard overhead.
5. Members 1–4 and the whole team must provide explicit review/sign-off against the same candidate.
6. Final 7–9 minute rehearsal must be performed on that candidate and saved with run ID, measured duration, issue disposition and Member 1 approval.

## Conclusion

Evaluation Report #4 is complete as an evidence-based status report. It does not represent remediation completion or release approval. Input recall remains 10.0% against the frozen >=90% target, 46 outcomes remain UNMAPPED, guard-overhead p95 is unmeasured, and integrated verification and approvals are pending. Do not alter thresholds or create tag `v0.1`. The project remains an experimental synthetic-data lab prototype, not production approved.

**Source:** `docs/member5/day60-ci59-postmerge-evidence-2026-12-28.md` and the saved CI #59 artifact listed above.
