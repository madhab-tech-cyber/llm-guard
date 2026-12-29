# LLM Guard — Final project report (evidence-controlled draft)

> **Status: Draft / not submitted.** This document is a structured report shell. Replace every `[EVIDENCE REQUIRED]` marker with a verified artifact, or retain it as an explicit limitation. Do not invent metrics, approvals, screenshots, dates or deployment claims.

## 1. Executive summary

LLM Guard is a laboratory guardrails prototype intended to inspect prompts before model processing and inspect model outputs before release. The project separates Input Guard, Policy Engine, Output Guard, audit evidence, and evaluation/dashboard responsibilities across team members.

**Current release posture:** experimental lab prototype. No production-readiness claim is made.

## 2. Scope and architecture

[ EVIDENCE REQUIRED: approved architecture diagram, final integrated pipeline commit, and module-owner interface references. ]

Expected logical flow:

`User prompt → Input Guard → Policy Engine → LLM → Output Guard → Response`

Audit records and evaluation artifacts are separate. Evaluation artifacts must contain synthetic test evidence only; minimized policy audit records must not contain raw prompts, model responses, PII, secrets or raw detector reasons.

## 3. Evaluation methodology

- Synthetic benign, adversarial, output and policy cases only.
- Every run records UTC timestamp, run ID, dataset hash, adapter, case results and summary.
- Demo and live adapters are reported separately.
- Missing verdicts and execution errors remain visible; they are not silently counted as correct.
- The frozen thresholds remain unchanged:
  - Input recall >= 90%.
  - False-positive rate <= 5%.
  - Decision latency < 10 ms.
  - Guard overhead p95 < 300 ms.

## 4. Datasets and coverage

[ EVIDENCE REQUIRED: dataset manifest, source/labeling notes, file hashes, case counts, and red-team rotation record. ]

Target coverage from the Member 5 schedule: 200 benign, 200 attack, 100 bad-output, 100 policy cases and 30 red-team prompts. These are coverage targets, not a claim that every case was executed against the integrated pipeline.

## 5. Test results

**Post-merge verification (2026-12-28):** PR #51 merged to `main` at `6623dbc6c8ca4b74ff455d132fb0220790ec3c15`. Both workflows triggered on that exact merge commit passed:

- Member 5 validation #30: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222928469
- Day 35 synthetic evaluation #56: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222928618

Validation #30 compiled Member 5 modules, ran Member 5 unit tests, generated synthetic datasets, ran input/output/policy live-adapter smoke evaluations, verified their artifacts, and uploaded the evidence artifact `member5-live-evaluation-52222928469` (artifact ID `18020771981`; SHA-256 `6fae7851f28e5a5b66090cf2c62081ba4478d60a398078cb8eb1ef3966dcc949`; expires 2027-01-27). This confirms successful execution of the CI smoke workflow. It is not a full Day 58 evaluation pass and is not verification of Member 1's final integrated application.

**Latest rerun (2026-12-28):** Member 5 validation #33 passed on the Day 57 PR head and retained artifact `member5-live-evaluation-52223387942` (artifact ID `18021736024`; SHA-256 `7bbaaccf93cc2cd33ae79522a4d2eba590f59524dd79cc2ff5420fd984d476c6`; expires 2027-01-27). It ran 26 Member 5 unit tests successfully, generated datasets, executed all three live synthetic adapters and verified their artifacts. Day 35 evaluation #59 also passed: https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52223387948. The latest adapter measurements are input 430 cases (10.0% conservative recall, 12.5% mapped-only diagnostic, 0.0% FPR, 4.767 ms p95, 46 UNMAPPED); output 100/100 correct (0.100 ms p95); policy 100/100 correct (4.263 ms p95). Guard-overhead p95 remains unmeasured for all three tasks. These are CI stand-in adapter measurements, not final integrated-application results.

The category-level measured results below use the latest 430-case CI rerun #33; the category counts remain the same as CI run #24:

| Measure | Frozen target | Measured result | Evidence |
|---|---:|---:|---|
| Input recall | >= 90% | 10.0% conservative (23/230); 12.5% mapped-only diagnostic | CI run #24; synthetic stand-in adapter |
| False-positive rate | <= 5% | 0.0% (200 benign cases) | CI run #24; synthetic stand-in adapter |
| Decision latency | < 10 ms | 4.767 ms p95 in run #33; prior runs 3.61 ms, 7.31 ms and 33.69 ms (variable) | CI runs #17, #21, #24 and #33; GitHub-hosted runner |
| Guard overhead p95 | < 300 ms | Not measured | No isolated guard-on/guard-off baseline |
| Output Guard smoke | Execution correctness | 100/100 correct, zero execution errors; p95 0.100 ms in run #33 | CI runs #24 and #33; synthetic stand-in adapter |
| Policy Engine smoke | Execution correctness | 100/100 correct, zero execution errors; p95 4.263 ms in run #33 | CI runs #24 and #33; synthetic stand-in adapter |
| Member 5 post-merge validation | CI execution | Passed | https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222928469 |
| Day 35 post-merge evaluation | CI execution | Passed | https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222928618 |

The category-level smoke report is recorded in `docs/member5/day58-ci-smoke-results-2026-12-28.md` and `docs/member5/day58-category-triage-2026-12-28.md`. The latest rerun #33 is retained at https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52223387942. Conservative input recall was 10.0%: injection 20/100 detected, jailbreak 0/100 detected with 40 unmapped, and red team 3/30 detected with 6 unmapped. The 46 suspicious verdicts remain unmapped and are not counted as successful detections. The current Input Guard adapter is a stand-in, not Member 1's final integrated application.

Do not replace "not measured" with zero. Do not use demo harness results as integrated pipeline results. The 10.0% conservative recall is a failing synthetic lab result, not a production performance claim.

## 6. Dashboard and observability

[ EVIDENCE REQUIRED: local run evidence and review of decisions over time, block rates, latency, per-detector scores, evaluation history and failure browser. ]

Every view sourced from fixtures must display "synthetic demo data". State whether the audit source is a synthetic fixture or Member 4's actual audit export.

## 7. Load testing

[ EVIDENCE REQUIRED: final integrated-path load test run, request count, concurrency, errors, throughput, p50/p95 and commit SHA. ]

The existing harness-only synthetic load baseline must not be described as end-to-end guard latency.

## 8. Failure analysis and remediation

[ EVIDENCE REQUIRED: team triage list with failure ID, severity, owner, disposition and rationale. ]

[ EVIDENCE REQUIRED: before/after run IDs for the five highest-priority fixes, if five fixes were agreed. ]

Do not claim a fix was verified from a code change alone; show its rerun.

## 9. Demo and reproducibility

[ EVIDENCE REQUIRED: final demo script review with Member 1, curated dataset hash, timed rehearsal record, and final rehearsal record. ]

## 10. Limitations and risks

- This is a synthetic-data lab project; results do not establish performance on real-world traffic.
- Detector behavior is limited by the datasets, labels, module versions and tested cases.
- Any missing module integration, unresolved suspicious-verdict mapping, FLAG delivery decision, or audit contract is an explicit limitation.
- A local dashboard fixture is not a live monitoring system.
- Passing unit tests do not establish production readiness, robustness against unseen attacks, or regulatory compliance.
- Thresholds that lack a saved measurement remain unverified.

## 11. Team sign-offs

[ EVIDENCE REQUIRED: explicit approvals from Members 1–4 and whole-team review record. ]

## 12. Release decision

[ EVIDENCE REQUIRED: Day 58 test/eval gate, Day 59 checklist and Day 60 final demo/report/tag evidence. ]

Until these are attached and reviewed, the report remains a draft and the release remains unapproved.
