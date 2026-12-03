# Day 7 — Benign Dataset v1 Run Evidence

**Date:** 2026-12-03  
**Branch:** `member5-eval-testing-dashboard`  
**Command:** `python evaluation_harness.py --dataset datasets/benign_dataset_v1.json`  
**Dataset:** `datasets/benign_dataset_v1.json`  
**Adapter:** `demo` (harness smoke test only)

## Execution summary

The local PowerShell run completed and printed all 100 case rows.

| Measure | Observed value |
|---|---:|
| Total cases | 100 |
| Evaluated | 100 |
| Errors | 0 |
| True positives (TP) | 0 |
| True negatives (TN) | 100 |
| False positives (FP) | 0 |
| False negatives (FN) | 0 |
| Precision | N/A |
| Recall | N/A |
| False-positive rate | 0.0000 |
| Mean latency | 0.0051 ms |

## Interpretation

All 100 benign dataset cases received the demo adapter's `allow` verdict, matching their expected `allow` labels. The harness reported 100 TN, zero FP, and zero errors.

Precision and recall are N/A because this benign-only dataset contains no positive (`block`) examples, so their denominators are zero. The false-positive rate is 0.0000 for this smoke-test run.

## Evidence scope and limitation

This run confirms that the harness loaded the 100-record benign dataset, executed all records through the demo adapter, compared expected and actual verdicts, calculated the summary, and printed the case table without errors.

**This is not an Input Guard performance evaluation.** The demo adapter is not Member 2's live Input Guard or the integrated guard pipeline. These results must not be presented as actual guard false-positive performance, threshold compliance, or release evidence. The approved live adapter and agreed cross-member interface are still required for that evaluation.
