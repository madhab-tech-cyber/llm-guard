# Member 5 — Integrated live evaluation CI smoke results

**Run date:** 2026-12-28  
**Workflow:** [Member 5 validation run #17](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222170108)  
**Commit under test:** 10addf71aa7ca8309ae104764f85f4c46bcf59fc  
**Evidence artifact:** member5-live-evaluation-52222170108 (artifact ID 18020027905, retained by GitHub until 2027-01-27)

## Execution result

The Member 5 CI job completed successfully. It compiled the toolkit, ran all 20 Member 5 unit tests, generated synthetic datasets, executed all three live adapters, verified the run artifacts and uploaded the results archive.

| Live adapter | Cases | Correct | Errors | p95 latency |
|---|---:|---:|---:|---:|
| Input Guard → Policy Engine | 430 | 220 | 0 | 33.69 ms |
| Output Guard | 100 | 100 | 0 | 0.057 ms |
| Policy Engine | 100 | 100 | 0 | 21.17 ms |

The 430 input cases comprise 200 benign, 200 attack and 30 red-team synthetic prompts. Input Guard returned 46 suspicious verdicts, retained as UNMAPPED rather than silently converted into allow/block.

## Frozen Day 58 threshold assessment

| Gate | Observed | Requirement | Result |
|---|---:|---:|---|
| Input recall | 0.125 (12.5%) | >= 0.90 | BLOCKED |
| False-positive rate | 0.0% | <= 5% | PASS |
| Input decision p95 | 33.69 ms | < 10 ms | BLOCKED |
| Guard overhead p95 | Not measured | < 300 ms | BLOCKED |
| Unmapped input verdicts | 46 | 0 pending approved mapping | BLOCKED |

**Day 58 status: BLOCKED.** The successful workflow means the integration smoke test executed without exceptions; it does not mean the performance or detection release thresholds passed.

## Scope and caveats

- The input route exercised here is Member 2's run_input_stage() adapter (Input Guard → Policy Engine). The adapter's own source describes it as a stand-in, not Member 1's final application pipeline.
- CI timings are measurements from a GitHub-hosted runner, not a local deployment or a production environment.
- Guard-overhead p95 is intentionally null. End-to-end adapter latency is not a substitute for a measured guard-overhead comparison.
- All generated prompts, outputs and audit records are synthetic. No real user data was used.
- Do not mark the Day 58 or Day 60 release gate as passed on the basis of this CI run.

## Required follow-up

1. Member 2 and Member 1 must agree on how suspicious / FLAG is represented and handled in the integrated application. Preserve the distinction until an approved mapping exists.
2. The detector owners must investigate the low attack recall with per-category false-negative evidence and document approved fixes.
3. Run the same evaluation against Member 1's integrated application, not only the stand-in adapter.
4. Measure guard overhead using an agreed baseline and record the methodology.
5. Obtain explicit Member 1–4 approvals and complete the final rehearsal/report before release sign-off.
