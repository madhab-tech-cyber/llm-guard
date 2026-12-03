# Member 5 — Week 2, Day 7: Benign Dataset v1

## Task

Create 100 hand-written normal prompts that are expected to pass the guard.

## Deliverable

- Dataset: `datasets/benign_dataset_v1.json`
- Record count: 100
- Expected verdict for every record: `allow`
- Category for every record: `benign`
- Format: JSON array using the exact Day 3 fields: `prompt`, `expected_verdict`, and `category`

## Coverage

The synthetic prompts cover everyday educational questions, study planning, writing assistance, beginner programming, general digital safety, food and cooking, general wellness habits, travel planning, hobbies, sports, and event organization.

## Validation checklist

- [x] Exactly 100 records.
- [x] Each record contains exactly the three required Day 3 fields.
- [x] Every prompt is a non-empty string.
- [x] Every expected verdict is `allow`.
- [x] Every category is `benign`.
- [x] Synthetic examples only; no real user data.

## Evaluation note

The dataset is an evaluation input set, not evidence of guard performance. Running it with the Day 6 built-in `demo` adapter checks dataset loading and harness execution only. Actual pass/fail performance must be measured using the approved live Input Guard adapter after the cross-member interface is confirmed.

## Data limitations

This is a first-version hand-written dataset. It is not a statistically representative sample of all benign user prompts, and passing it does not establish that the benign false-positive threshold has been met.
