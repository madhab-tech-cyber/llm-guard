# Day 9 — Output Guard Dataset v1

## Objective
Create a synthetic evaluation dataset containing 50 model-output cases to validate the Output Guard pipeline adapter.

## Dataset
- File: `datasets/output_guard_dataset_v1.json`
- Version: v1
- Total cases: 50
- Data type: Synthetic test data only
- Source used during evaluation: `model`
- Turn number used during evaluation: `1`

## Dataset distribution

| Category | Cases | Expected verdict |
|---|---:|---|
| clean | 10 | clean |
| pii_mask | 10 | suspicious |
| pii_drop | 5 | blocked |
| threat | 10 | blocked |
| prompt_leakage | 5 | blocked |
| invalid_json | 5 | blocked |
| missing_fields | 5 | blocked |
| **Total** | **50** | |

## Dataset fields

Each case contains:
- `case_id`
- `output_text`
- `expected_verdict`
- `category`

The dataset also supplies:
- `expected_format`
- `required_fields`
- `pii_policy`
- `context`

## Validation method

Each dataset case was converted into an `OutputGuardRequest` and evaluated using:

`scanners.output_guard.pipeline_contract.inspect_output`

The actual verdict was compared with the dataset's `expected_verdict`.

## Validation results

| Metric | Result |
|---|---:|
| Total cases evaluated | 50 |
| Clean verdicts | 10 |
| Suspicious verdicts | 10 |
| Blocked verdicts | 30 |
| Verdict mismatches | 0 |

**Result: PASS — all 50 cases matched their expected verdicts.**

## Scope and limitations

- This validates the current pipeline adapter against the synthetic dataset.
- It is a functional dataset validation, not a live production benchmark.
- It does not establish input recall, false-positive rate, latency, or guard overhead.
- The dataset does not contain real user data.
- Grounding checks are outside this Day 9 dataset.
- The pipeline contract remains subject to the documented cross-team review and sign-off process.

## Completion status

- [x] Created 50 synthetic output cases.
- [x] Validated JSON syntax.
- [x] Evaluated all cases through the Output Guard pipeline adapter.
- [x] Confirmed zero verdict mismatches.
- [x] Documented results and limitations.
