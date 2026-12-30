# Day 40 — Dashboard v1 checkpoint and evaluation report #3

**Report date:** 2026-12-30  
**Data classification:** Synthetic laboratory data only  
**Repository:** `madhab-tech-cyber/llm-guard`  
**Checkpoint:** Dashboard v1 smoke verified; threshold status remains blocked.

## Dashboard v1 checkpoint

The repository's Member 5 Day 35 Evaluation workflow ran on main commit `7a41e917335d4988980c4f0dd2db366dfdb530fc`:

- Workflow run: [Member 5 Day 35 Evaluation #101](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52272358633)
- Result: **SUCCESS**
- Confirmed steps: synthetic dataset generation, toolkit compilation, unit tests, fast synthetic harness evaluation, coverage report, and local dashboard smoke.
- Dashboard smoke artifact: `member5-dashboard-smoke-52272358633`, artifact ID `18041100777`.
- Smoke result: HTTP 200 and required sections `Synthetic demo data.`, `Decisions`, `Evaluation history`, and `Failure browser`.

This verifies a local synthetic dashboard smoke, not a human demo walkthrough, live audit-export integration, or production monitoring.

## Evaluation report #3 — comparison with report #2

Report #2 documented expanded datasets and available live adapters but did not claim measured live component performance. The saved live CI evidence now provides measured component-adapter results. The detailed source summaries are under `results/ci59-live-evaluation/`, generated on 2026-12-28 and linked to workflow [Member 5 validation #59](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52245230063).

| Module / task | Cases | Correct | Incorrect | Unmapped | p50 ms | p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| Input Guard adapter | 430 | 223 | 161 | 46 | 4.1591 | 5.5524 |
| Output Guard adapter | 100 | 100 | 0 | 0 | 0.0592 | 0.0848 |
| Policy Engine adapter | 100 | 100 | 0 | 0 | 2.4427 | 2.6826 |

Input total includes 200 benign, 100 injection, 100 jailbreak and 30 red-team cases. Input evaluated 384 cases; 46 remained unmapped. The conservative overall input recall was **10.0%** (23 TP / 230 expected-block cases, with unmapped expected-block cases counted as not detected); diagnostic recall among mapped binary-scored cases was 12.5%. False-positive rate was 0.0% on the 200 benign cases. Output and policy success rates were 100% on their respective synthetic fixtures.

## Frozen threshold status

| Metric | Frozen target | Measured evidence | Status |
|---|---:|---:|---|
| Input recall | >= 90% | 10.0% conservative | **FAIL** |
| False-positive rate | <= 5% | 0.0% | PASS for this synthetic benign set |
| Decision latency | < 10 ms | Input p95 5.5524 ms; Output 0.0848 ms; Policy 2.6826 ms | PASS for these adapter measurements only |
| Guard overhead p95 | < 300 ms | Not measured | **UNMEASURED** |

No thresholds were changed. Component adapter p95 timings are not an integrated application end-to-end measurement. No guard-overhead claim is made.

## Remaining limitations and dependencies

- Input Guard's suspicious/unmapped outcomes remain separate; no unapproved binary mapping was introduced.
- The 46 unmapped input cases and low recall require owner review and fixes.
- FLAG forwarding policy remains unresolved.
- Integrated Member 1 pipeline verification and whole-team review are not evidenced by these component runs.
- No teammate approval or production approval is implied.

**Checkpoint outcome:** Dashboard v1 smoke evidence and report #3 are saved. The evaluation is not a release pass: Input Guard recall fails its frozen target and guard-overhead p95 is unmeasured.
