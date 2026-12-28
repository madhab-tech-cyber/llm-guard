# Days 26–27 — synthetic harness load baseline

**Evidence date:** 2026-12-28  
**Source workflow:** [Member 5 validation #52246758778](https://github.com/madhab-tech-cyber/llm-guard/actions/runs/52246758778)  
**Source commit:** `81ea4ea02fe34c471fd6c6525c9d649bb3b38e94`  
**Saved result:** `results/demo-load-baseline.json`  
**Classification:** synthetic harness demo only

## Measured run

| Metric | Result |
|---|---:|
| Requests | 200 |
| Concurrency | 100 |
| Errors | 0 |
| Throughput | 23,507.98 harness calls/s |
| p50 | 0.000341 ms |
| p95 | 0.000571 ms |
| Maximum | 0.002935 ms |

## Interpretation and limits

The runner invokes a small local synthetic Python function; it does not send HTTP requests through the LLM Guard application, does not measure model or network work, and does not represent service capacity. The tiny timings must **not** be compared with the frozen <10 ms integrated decision-latency threshold or <300 ms guard-overhead threshold.

This records that the Day 26–27 harness load-test utility executes with 100 concurrent workers and saves its result. A valid integrated load baseline remains blocked until Member 1 supplies the final application entry point and the team approves the load profile. That future run must retain errors and report p50/p95 under the declared load.

