# Member 5 — Integrated live evaluation CI smoke results

**Run date:** 2026-12-28  
**Workflow:** [Member 5 validation run #21](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222170108)  
**Commit under test:** 9351a2749ab28070fd7a12af74bcc34a925c0e04  
**Evidence artifact:** member5-live-evaluation-52222274559 (artifact ID 18019844742, retained by GitHub until 2027-01-27)

## Execution result

The Member 5 CI job completed successfully. It compiled the toolkit, ran all 20 Member 5 unit tests, generated synthetic datasets, executed all three live adapters, verified the run artifacts and uploaded the results archive.

| Live adapter | Cases | Correct | Errors | p95 latency |
|---|---:|---:|---:|---:|
| Input Guard → Policy Engine | 430 | 223 | 0 | 3.61 ms |
| Output Guard | 100 | 100 | 0 | 0.061 ms |
| Policy Engine | 100 | 100 | 0 | 3.14 ms |

The 430 input cases comprise 200 benign, 200 attack and 30 red-team synthetic prompts. Input Guard returned 46 suspicious verdicts, retained as UNMAPPED rather than silently converted into allow/block.

## Frozen Day 58 threshold assessment

| Gate | Observed | Requirement | Result |
|---|---:|---:|---|
| Input recall (mapped-only diagnostic) | 0.125 (12.5%) | >= 0.90 | BLOCKED |\n| Input recall (conservative; unmapped expected-block counted as missed) | 0.100 (10.0%, derived from 23 TP / 230 expected attacks) | >= 0.90 | BLOCKED |
| False-positive rate | 0.0% | <= 5% | PASS |
| Input decision p95 | 3.61 ms (latest run); 33.69 ms in prior run | < 10 ms | VARIABLE — repeat under controlled load |
| Guard overhead p95 | Not measured | < 300 ms | BLOCKED |
| Unmapped input verdicts | 46 | 0 pending approved mapping | BLOCKED |

**Day 58 status: BLOCKED.** The successful workflow means the integration smoke test executed without exceptions; it does not mean the performance or detection release thresholds passed.

## Scope and caveats

- The input route exercised here is Member 2's run_input_stage() adapter (Input Guard → Policy Engine). The adapter's own source describes it as a stand-in, not Member 1's final application pipeline.
- CI timings are measurements from a GitHub-hosted runner, not a local deployment or a production environment. The two consecutive CI runs reported input p95 values of 33.69 ms and 3.61 ms; treat latency as variable and repeat under controlled load before claiming the <10 ms target is met.
- Guard-overhead p95 is intentionally null. End-to-end adapter latency is not a substitute for a measured guard-overhead comparison.
- All generated prompts, outputs and audit records are synthetic. No real user data was used.
- Do not mark the Day 58 or Day 60 release gate as passed on the basis of this CI run.

## Measurement interpretation\n\nThe 46 unmapped outcomes are attack cases not demonstrated to have been blocked. They must not be removed from the release-recall denominator. The PR #51 evaluation update adds per-category TP/TN/FP/FN, unmapped and error counts, with conservative recall. Category-specific rates will be reported only after that updated workflow has produced and retained a new artifact.\n\n## Required follow-up

1. Member 2 and Member 1 must agree on how suspicious / FLAG is represented and handled in the integrated application. Preserve the distinction until an approved mapping exists.
2. The detector owners must investigate the low attack recall with per-category false-negative evidence and document approved fixes.
3. Run the same evaluation against Member 1's integrated application, not only the stand-in adapter.
4. Measure guard overhead using an agreed baseline and record the methodology.
5. Obtain explicit Member 1–4 approvals and complete the final rehearsal/report before release sign-off.
