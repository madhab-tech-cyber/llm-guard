# Day 41 — Full available-module evaluation suite

**Evidence date:** 2026-12-30  
**Evaluation data:** Synthetic only  
**Execution source:** GitHub Actions, Member 5 validation #75  
**Source commit:** `7a41e917335d4988980c4f0dd2db366dfdb530fc`

## Workflow execution

[Member 5 validation #75](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52272358598) completed with **SUCCESS**. The inspected job had successful steps for:

1. Python 3.12 setup and compilation.
2. Member 5 unit tests.
3. Live evaluation dependency installation.
4. Synthetic dataset generation and combined input dataset construction.
5. Live Input Guard adapter evaluation.
6. Live Output Guard adapter evaluation.
7. Live Policy Engine adapter evaluation.
8. Live evaluation artifact verification.
9. Synthetic harness load baseline.
10. Day 58 and Day 60 readiness assessments.
11. Evaluation artifact upload.

The workflow uploaded artifact `member5-live-evaluation-52272358598` (ID `18040905904`, SHA-256 `3c5542e3d3042eb241a1cc6cb6d8af1b838ba42bd409f973b9d08723b425a308`). This artifact is the run-specific evidence package. It is retained by GitHub Actions; the linked workflow is the authoritative access point.

## Dataset and module coverage

| Adapter | Dataset coverage in workflow | Result evidence |
|---|---|---|
| Input Guard | Combined benign v2 + attack v2 + red-team suite | Live adapter step and artifact verification succeeded |
| Output Guard | Bad-output dataset v2 | Live adapter step and artifact verification succeeded |
| Policy Engine | 100-case policy evaluation dataset | Live adapter step and artifact verification succeeded |

The committed detailed result summaries available for metric analysis are from the prior verified live run on 2026-12-28, workflow #59:

- Input run: `20261228T070838079903Z-input-live` — 430 total, 384 evaluated, 46 unmapped, 223 correct, 161 incorrect, p50 4.1591 ms, p95 5.5524 ms, conservative recall 10.0%, FPR 0.0%.
- Output run: `20261228T070840033926Z-output-live` — 100/100 correct, p50 0.0592 ms, p95 0.0848 ms.
- Policy run: `20261228T070840129121Z-policy-live` — 100/100 correct, p50 2.4427 ms, p95 2.6826 ms.

These numbers are explicitly tied to the saved #59 summaries; they are not presented as newly extracted #75 metrics. The #75 artifact is available for run-specific inspection.

## What this full run does and does not establish

**Established:** the available standalone Member 5 live adapters for Input Guard, Output Guard and Policy Engine execute under the CI workflow, the evaluation artifacts pass the workflow's structural verifier, and the run artifact is uploaded.

**Not established:** a single integrated Member 1 end-to-end pipeline evaluation, production readiness, full team sign-off, or threshold compliance. The workflow executes separate module adapters; it does not demonstrate the integrated request path. Guard-overhead p95 remains unmeasured. The input recall result in the latest committed detailed metric evidence is below the frozen 90% target, and 46 input outcomes remain unmapped.

The Day 58/Day 60 gate assessments are designed to complete the workflow while recording a BLOCKED readiness status when evidence or thresholds are missing. Workflow SUCCESS means the CI job and evidence checks executed successfully; it does not mean the release gates passed.

## Disposition

**Day 41 available-module suite: execution complete, release evaluation blocked.** Preserve the failing and unmapped cases for Day 42 triage. No frozen threshold or suspicious mapping was changed.
