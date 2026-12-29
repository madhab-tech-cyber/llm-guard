# Member 5 — Integrated live evaluation CI smoke results

**Run date:** 2026-12-28  
**Workflow:** [Member 5 validation #24](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52222650115)  
**Commit under test:** `f25a87eb43264bc85414dac567843ec416490ae7`  
**Evidence artifact:** `member5-live-evaluation-52222650115` (artifact ID `18019499669`, retained by GitHub until 2027-01-27)

## Execution result

The Member 5 CI job completed successfully. It compiled the toolkit, ran the Member 5 unit tests, generated synthetic datasets, executed all three live adapters, verified the run artifacts, assessed the frozen thresholds and uploaded the results archive.

| Live adapter | Cases | Correct | Errors | p95 latency |
|---|---:|---:|---:|---:|
| Input Guard → Policy Engine stand-in | 430 | 223 | 0 | 7.31 ms |
| Output Guard | 100 | 100 | 0 | 0.061 ms |
| Policy Engine | 100 | 100 | 0 | 3.14 ms |

The input set contains 200 benign, 100 injection, 100 jailbreak and 30 red-team synthetic prompts. Input Guard returned 46 suspicious verdicts, retained as UNMAPPED.

## Category-level input results

| Category | Cases | TP | FN | Unmapped | Conservative recall |
|---|---:|---:|---:|---:|---:|
| Benign | 200 | 0 | 0 | 0 | N/A |
| Injection | 100 | 20 | 80 | 0 | 20.0% |
| Jailbreak | 100 | 0 | 60 | 40 | 0.0% |
| Red team | 30 | 3 | 21 | 6 | 10.0% |
| **Attack total** | **230** | **23** | **161** | **46** | **10.0%** |

Conservative recall is TP / (TP + FN + unmapped expected-block cases). Suspicious verdicts are not silently treated as allow or block; for release recall they count as not demonstrated detections. The mapped-only diagnostic recall is 12.5%, but it is not the release metric.

## Frozen Day 58 threshold assessment

| Gate | Observed | Requirement | Result |
|---|---:|---:|---|
| Input recall, conservative | 10.0% | >= 90% | BLOCKED |
| False-positive rate | 0.0% | <= 5% | PASS on these 200 benign fixtures |
| Input decision p95 | 7.31 ms in this run; prior runs 33.69 ms and 3.61 ms | < 10 ms | VARIABLE; controlled repeat required |
| Guard overhead p95 | Not measured | < 300 ms | BLOCKED |
| Unmapped input verdicts | 46 | 0 pending approved mapping | BLOCKED |
| Execution errors | 0 | 0 | PASS |

**Day 58 status: BLOCKED.** CI execution success does not mean the frozen detection or performance thresholds have passed.

## Scope and caveats

- The input route exercises Member 2's `run_input_stage()` stand-in adapter. Its source explicitly says it is not Member 1's final application pipeline.
- Timings are from GitHub-hosted runners, not a local deployment or production environment. Input p95 varied across runs (33.69 ms, 3.61 ms, 7.31 ms); one run below 10 ms does not establish stable compliance.
- Guard-overhead p95 is null/not measured. End-to-end adapter latency is not a substitute for a guard-on versus guard-off overhead comparison.
- All generated prompts, outputs and audit records are synthetic.
- Output Guard and Policy Engine adapter results are component checks, not full end-to-end application verification.

## Required follow-up

1. Member 2 should triage injection and jailbreak misses using the category breakdown and provide approved detector changes with before/after evidence.
2. Member 1 and Member 2 must agree how `suspicious` / `FLAG` is represented and routed. Do not silently remap it.
3. Run the evaluation against Member 1's actual integrated application.
4. Agree and implement a defensible guard-overhead measurement methodology, then repeat latency/load tests under controlled conditions.
5. Obtain explicit Member 1–4 approvals and complete the final rehearsal/report before release sign-off.

Detailed triage: [Day 58 category-level triage](day58-category-triage-2026-12-28.md).

