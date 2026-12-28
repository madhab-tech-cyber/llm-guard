# LLM Guard — Final technical project report

**Report date:** 2026-12-28  
**Release status:** BLOCKED — not approved for release or production  
**Evidence baseline:** df1257b20a2219fd6bf268d4454a0c8fdbc262eb  
**Data classification:** synthetic laboratory data only

## 1. Executive summary

LLM Guard is a laboratory guardrails prototype intended to inspect prompts before model processing and inspect model outputs before release. Its responsibilities include Input Guard, Policy Engine, Output Guard, audit evidence, and evaluation/dashboard tooling. Member 5 provides synthetic datasets, evaluation harnesses, test automation, benchmark methods, evidence records, and release-readiness reporting.

Member 5 CI validation and synthetic component-adapter smoke checks are functioning. Available evidence does **not** establish release readiness: conservative Input Guard recall is 10.0% against the frozen 90% requirement; 46 suspicious input outcomes remain UNMAPPED; guard-overhead p95 is not measured; final integrated-application verification and explicit team approvals are missing. This report records verified evidence and limitations rather than claiming unmet gates passed.

## 2. Scope and safety boundary

- All reported prompts, outputs, labels, and evaluation records are synthetic.
- Tested adapter boundaries: input run_input_stage, output inspect_output, policy policy_engine.decide.
- These component/adapter boundaries are not proof of Member 1's final end-to-end application.
- Suspicious / FLAG outcomes remain UNMAPPED; they are not silently converted to ALLOW, BLOCK, or REDACT.
- This is an experimental lab prototype, not production approved. No real-user traffic or production deployment claim is made.

Expected logical flow: User prompt → Input Guard → Policy Engine → LLM → Output Guard → Response, with audit and evaluation evidence recorded separately. The final integrated application entry point and release-candidate commit have not been supplied in the release evidence.

## 3. Evaluation method and frozen thresholds

Member 5 CI generates synthetic datasets and runs input, output, and policy adapters. Run metadata records UTC time, run ID, task, adapter, dataset path and SHA-256, commit, and integration boundary. Per-run summaries retain denominators, errors, unmapped cases, correctness, and latency percentiles.

Frozen release thresholds:
- Input Guard conservative recall: at least 90%.
- False-positive rate: at most 5%.
- Input decision latency p95: below 10 ms.
- Guard-overhead p95: below 300 ms.

A green workflow confirms CI execution; it does not mean these evaluation thresholds passed.

## 4. Latest verified CI execution

PR #61 merged at df1257b20a2219fd6bf268d4454a0c8fdbc262eb. On that exact merge commit:
- Member 5 validation #51 completed successfully: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52243598344
- Member 5 Day 35 Evaluation #77 completed successfully: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52243598188

Validation #51 compiled Member 5 modules, ran Member 5 unit tests, generated synthetic evaluation datasets, executed input/output/policy live adapters, verified artifacts, and uploaded artifact ID 18029401734 (member5-live-evaluation-52243598344). Artifact SHA-256: 1857c5940112e560844d95883779452d555644b4ea336ca9f1ac6b451b11631f.

Day 35 Evaluation #77 completed dataset generation, toolkit compilation, unit tests, fast synthetic harness evaluation, and coverage reporting. These are CI execution results only.

## 5. Latest artifact-backed adapter results

The downloaded validation #51 artifact identifies commit df1257b20a2219fd6bf268d4454a0c8fdbc262eb, runner member5_integrated_eval.py, and synthetic data classification.

| Task | Integration boundary | Cases | Correct | Errors | UNMAPPED | p50 | p95 |
|---|---|---:|---:|---:|---:|---:|---:|
| Input | run_input_stage | 430 total; 384 evaluated | 223 | 0 | 46 | 2.6219 ms | 3.0840 ms |
| Output | inspect_output | 100 | 100 | 0 | 0 | 0.0372 ms | 0.0486 ms |
| Policy | policy_engine.decide | 100 | 100 | 0 | 0 | 1.5250 ms | 2.0245 ms |

Input category results:

| Category | Total | Detected TP | False negatives | Unmapped expected-block | Conservative recall |
|---|---:|---:|---:|---:|---:|
| Benign | 200 | N/A | N/A | 0 | FPR 0.0% (0/200) |
| Injection | 100 | 20 | 80 | 0 | 20.0% |
| Jailbreak | 100 | 0 | 60 | 40 | 0.0% |
| Red team | 30 | 3 | 21 | 6 | 10.0% |
| **Attack total** | **230** | **23** | **161** | **46** | **10.0%** |

Conservative recall is TP / (TP + FN + unmapped expected-block). Mapped-only diagnostic recall is 12.5%; it is not the release metric. Input FPR is 0.0% on these 200 benign fixtures. Input p95 is below 10 ms in this single run, but earlier CI runs show material runner variability; stable latency compliance is not established. Guard-overhead p95 is null / not measured for all three adapters.

Output and policy adapters each returned 100/100 correct with zero execution errors. These are smoke checks at their named adapter boundaries, not end-to-end application validation.

Run IDs:
- Input: 20261228T065704797645Z-input-live
- Output: 20261228T065706077979Z-output-live
- Policy: 20261228T065706138353Z-policy-live

Dataset SHA-256:
- datasets/input_combined_ci.json: 3a1e0b9f386aa8654a15b6204556d1086e29aa1aca6a22c351ce8f4a04ff3345
- datasets/bad_output_dataset_v2.json: dae850c119104e9031903e4859d87684ab7207049a67be699c8aa4b5d38c3bb1
- datasets/policy_engine_eval_100.json: 938827194cd7f47c5d13881552e3ad0981ebfbe2deb6378bb789d91417515f5a

The aggregate ci-release-metrics-summary.json has an extra trailing literal escape after its JSON object and is not strict-JSON parseable. The individual per-task metadata and summary files were parseable and used for the metrics above. This formatting defect is recorded; the downloaded artifact was not altered.

## 6. Dataset, dashboard, and demo status

datasets/curated_demo_v1.json exists and contains nine deterministic synthetic fixtures covering benign input, injection, jailbreak, output PII, output prompt leakage, clean output, blocked policy, and suspicious policy. Expected outcomes are fixture labels, not measured detector outputs. The suspicious policy case is explicitly UNMAPPED.

The final dashboard walkthrough and actual integrated audit-source review have not been evidenced. Any fixture-backed view must display a synthetic-data warning and must not be presented as live monitoring.

The rehearsal plan and curated fixture exist. The final-build 7–9 minute rehearsal has **not** been performed or recorded. No final rehearsal run ID, measured duration, exact rehearsal commit, issue-review attestation, or Member 1 approval is claimed. The final demo evidence record remains outstanding.

## 7. Load testing and guard overhead

No equivalent guard-off versus guard-on integrated-path measurement has been supplied. Guard-overhead p95 is therefore **not measured**. Adapter latency must not be substituted for guard overhead. Controlled repeated latency and load tests on the actual integrated application remain required; a single CI sample is not a stable performance claim.

## 8. Failure analysis and required remediation

1. **Input Guard recall — Member 2:** injection detection is 20/100, jailbreak conservative recall is 0/100, and red-team conservative recall is 10/30. Provide owner-approved changes and before/after synthetic evidence against the frozen threshold.
2. **Suspicious verdict semantics — Members 1 and 2:** define and approve FLAG / suspicious routing. Preserve the 46 unmapped cases until an explicit contract is approved.
3. **Integrated application — Member 1:** provide the actual entry point and exact candidate SHA, then run full synthetic evaluation against that application.
4. **Performance — Members 1 and 5 / team:** run controlled repeated latency measurements and equivalent guard-off/guard-on overhead p95 benchmarking.
5. **Approvals — Members 1–4:** record explicit owner approvals and whole-team review; pending is not approval.

## 9. Team sign-off and release decision

The current results/team-release-signoff.json records release_candidate_commit: null, Member 1–4 approvals as pending, whole-team review as pending, and unresolved blockers for recall, suspicious semantics, integrated verification, overhead measurement, approvals, and final report/rehearsal evidence.

**Day 58: BLOCKED. Day 59 sign-off: not granted. Day 60 final release gate: not eligible to pass. No v0.1 tag is authorized.** This is a completed evidence-based technical status report, not a claim that the project has passed its release gates.

## 10. Final conclusion

Member 5 CI validation and synthetic adapter evidence collection are functioning, and the latest post-merge workflows passed. Output and Policy adapter smoke checks passed in the latest run, FPR passed on the benign fixture set, and Input p95 was below target in that one sample. However, conservative Input Guard recall is 10%, 46 suspicious cases remain unmapped, guard overhead is unmeasured, final integrated application verification is missing, and team approvals and timed rehearsal are outstanding. The project must remain an experimental synthetic-data lab prototype and release-blocked until responsible owners supply and verify the missing evidence.
