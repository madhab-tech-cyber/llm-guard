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

[ EVIDENCE REQUIRED: full-suite CI run URL and commit SHA. ]

[ EVIDENCE REQUIRED: full integrated evaluation run IDs for input, output and policy. ]

| Measure | Frozen target | Measured result | Evidence |
|---|---:|---:|---|
| Input recall | >= 90% | Not reported until measured | [run ID] |
| False-positive rate | <= 5% | Not reported until measured | [run ID] |
| Decision latency | < 10 ms | Not reported until measured | [run ID] |
| Guard overhead p95 | < 300 ms | Not reported until measured | [run ID] |
| Full test suite | Green | Pending CI evidence | [workflow URL] |
| Full evaluation | Green or limits documented | Pending integrated run | [run IDs] |

Do not replace "not measured" with zero. Do not use demo harness results as integrated pipeline results.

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
