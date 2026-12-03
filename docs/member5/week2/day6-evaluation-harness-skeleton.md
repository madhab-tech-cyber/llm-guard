# Member 5 — Week 2, Day 6: Evaluation Harness Skeleton

- **Task:** Build the evaluation harness skeleton.
- **Deliverable:** The harness loads a dataset, runs it, scores it, and prints a table.
- **Implementation:** `evaluation_harness.py`
- **Dataset:** `datasets/sample_eval_dataset.json` (the Day 3 JSON-array format).
- **Data policy:** Synthetic evaluation data only.

## Run

From the repository root, using Python 3.12:

```powershell
python evaluation_harness.py
```

Choose another dataset path with:

```powershell
python evaluation_harness.py --dataset datasets/sample_eval_dataset.json
```

## What the skeleton does

1. Loads the Day 3 JSON array.
2. Validates that each record contains exactly `prompt`, `expected_verdict`, and `category`, with non-empty string values.
3. Rejects invalid JSON, invalid records and unsupported expected verdicts.
4. Invokes an adapter for each prompt and measures each call with `time.perf_counter()`.
5. Records adapter exceptions or unsupported verdicts as `ERROR`, not as allow/block outcomes.
6. Compares expected and actual verdicts using block as the positive class.
7. Calculates TP, TN, FP, FN, precision, recall, false-positive rate and mean latency.
8. Prints a per-case table and summary.

## Important adapter limitation

The only adapter currently included is `demo_adapter`. It is a deterministic harness smoke test with a few simple synthetic injection phrases. It is **not** Member 2's Input Guard, Member 3's Output Guard, or Member 4's Policy Engine.

Therefore:
- The printed demo scores prove only that the harness pipeline executes.
- They are not guard evaluation results and must not be used in project reports or threshold claims.
- Live adapters must be added only after the relevant interface and verdict mapping are confirmed.

## Current limitations / next work

- Day 5 cross-member interface approval remains pending.
- The skeleton currently uses the Day 3 binary `allow` / `block` vocabulary.
- Result persistence, category-wise scoring, latency percentiles, and live module adapters are future improvements; this Day 6 skeleton does not claim they are complete.
- Errors remain visible in the printed table and are excluded from valid TP/TN/FP/FN comparisons.

## Day 6 status

Implementation committed to the Member 5 branch. Run it locally and inspect the output before marking the task complete.
