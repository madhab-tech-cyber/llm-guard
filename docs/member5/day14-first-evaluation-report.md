# Day 14 — First evaluation report

**Date:** 2026-12-27 · **Data:** synthetic only

## Frozen thresholds
- Input Guard recall ≥ 90%
- False-positive rate ≤ 5%
- Decision latency < 10 ms
- Guard overhead, p95 < 300 ms

These thresholds are unchanged. The exact statistic intended by “decision latency” still needs team clarification; this report does not redefine it.

## Evidence
The existing Day 6–8 records are demo-adapter smoke tests only. They are not Member 2 or Member 3 performance results. The new live adapters are available in `member5_day35.py`, but live baseline runs must be executed in the full repository checkout with module dependencies.

## Status
| Component | Status |
|---|---|
| Harness and persistence | Implemented |
| Benign and attack input sets | Existing v1 plus generated v2 |
| Bad-output set | 50-case v1 generated |
| Input Guard live baseline | Not measured here |
| Output Guard live baseline | Not measured here |
| Threshold compliance | Not established |

The Input Guard adapter does not coerce `suspicious` into allow/block. It records an ERROR until the team approves a mapping.

## Reproduction
```powershell
python member5_day35.py generate
python member5_day35.py eval --task input --adapter live --dataset datasets/attack_dataset_v2.json
python member5_day35.py eval --task output --adapter live --dataset datasets/bad_output_dataset_v2.json
```
A result counts only when the timestamped result folder is saved under `results/`.
