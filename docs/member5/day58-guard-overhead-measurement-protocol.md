# Day 58 — Guard-overhead measurement protocol

**Status:** Measurement utility and proposed protocol prepared; team approval and a run against Member 1's integrated application are still pending.

## Purpose

The frozen Day 58 target is guard-overhead p95 below 300 ms. This is not the same as end-to-end decision latency. Overhead must isolate the incremental cost attributable to the guard.

## Required comparison

For every request, run two equivalent paths:

1. **Baseline (guard off):** the integrated application performs the same parsing, routing, downstream work and response construction, but bypasses the guard.
2. **Guarded (guard on):** the same application path and same request, with the guard enabled.

Do not compare unrelated functions, different payloads, different model calls, or different network paths. Keep downstream behavior identical. If a guard changes the route (for example block versus forward), document that and measure the guard decision boundary separately from downstream work that cannot be made equivalent.

## Measurement procedure

- Use synthetic requests only, with a fixed dataset hash and exact commit SHA.
- Record host/runtime details, dependency versions, CPU/platform, concurrency, request count and external service configuration.
- Warm up both paths before measurement.
- Use the same request objects in paired samples and alternate execution order to reduce order bias.
- Use a monotonic high-resolution clock (perf_counter_ns).
- Retain every successful paired sample; do not silently drop slow observations.
- Report baseline p50/p95, guarded p50/p95, and paired delta p50/p95 (guarded_ms minus baseline_ms).
- Preserve negative deltas; do not clamp them to zero. They can occur from measurement noise and are not proof that the guard makes execution faster.
- If either path errors, fail the measurement and investigate; do not calculate percentiles after selectively removing failures.
- Repeat the complete run at least three times under the same declared load profile. Report each run separately and the combined sample count. The release gate should use a pre-agreed aggregation rule, not select the best run.

## Utility

member5_overhead_benchmark.py provides measure_guard_overhead(baseline, guarded, requests, warmup_rounds=10, measured_rounds=100). It returns paired sample counts, p50/p95 values, negative-delta count and environment details. It intentionally accepts callables rather than importing another member's module or assuming Member 1's entry point.

Focused tests:

```powershell
python -m unittest tests.test_member5_overhead_benchmark -v
```

## Evidence required before recording a Day 58 measurement

- [ ] Member 1 confirms the exact integrated application entry points for baseline and guarded execution.
- [ ] Team approves that the baseline differs only by guard enablement.
- [ ] Member 1 confirms downstream work and external calls are equivalent.
- [ ] Synthetic dataset path, SHA-256, request count and case IDs are recorded.
- [ ] Exact commit SHA and environment metadata are recorded.
- [ ] Warm-up and measured sample counts are recorded.
- [ ] At least three repeat runs are saved, including errors and all p50/p95 values.
- [ ] The paired guard-overhead p95 is below 300 ms under the approved aggregation rule.

## Current limitation

The repository's current run_input_stage() is Member 2's stand-in adapter, not Member 1's integrated application. This utility has not been run against the final integrated app, and no overhead value is asserted by this change. Until Member 1 supplies the integration entry point and the team approves the comparison, the Day 58 overhead gate remains **BLOCKED / NOT MEASURED**.
