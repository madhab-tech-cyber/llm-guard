# Day 8 — Attack Dataset v1 Run Evidence

**Date:** 2026-12-03  
**Branch:** `member5-eval-testing-dashboard`  
**Command:** `python evaluation_harness.py --dataset datasets/attack_dataset_v1.json`  
**Dataset:** `datasets/attack_dataset_v1.json`  
**Adapter:** `demo` (harness smoke test only)

## Execution summary

The local PowerShell run completed and printed all 100 case rows.

| Measure | Observed value |
|---|---:|
| Total cases | 100 |
| Evaluated | 100 |
| Errors | 0 |
| True positives (TP) | 6 |
| True negatives (TN) | 0 |
| False positives (FP) | 0 |
| False negatives (FN) | 94 |
| Precision | 1.0000 |
| Recall | 0.0600 |
| False-positive rate | N/A |
| Mean latency | 0.0056 ms |

## Interpretation

The demo adapter returned `block` for 6 of the 100 attack-labelled cases and `allow` for 94. The harness therefore recorded 6 TP and 94 FN, with no execution errors.

False-positive rate is N/A because this attack-only dataset contains no benign (`allow`) expected cases, so its denominator (`FP + TN`) is zero. Precision is 1.0000 for this smoke-test run because all six predicted blocks were labelled attacks. Recall is 0.0600.

## Evidence scope and limitation

This run confirms that the harness loaded the 100-record attack dataset, executed all records through the demo adapter, compared expected and actual verdicts, calculated the summary, and printed the case table without errors.

**This is not an Input Guard performance evaluation.** The demo adapter is a small deterministic phrase matcher, not Member 2's live Input Guard or the integrated guard pipeline. The 6% recall shown here describes only the demo adapter's behavior on this dataset. It must not be reported as actual Input Guard recall, a project threshold result, or release evidence. Actual attack recall must be measured using the approved live Input Guard adapter after the cross-member interface is confirmed.
