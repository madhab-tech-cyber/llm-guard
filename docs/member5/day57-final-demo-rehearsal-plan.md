# Member 5 — Day 57 final demo rehearsal package

**Status: rehearsal package prepared; final-build rehearsal NOT YET EXECUTED.**  
**Data class:** synthetic only.  
**Target duration:** 8 minutes (within the required 7–9 minute window).

## What is prepared

- `datasets/curated_demo_v1.json`: nine small, deterministic synthetic fixtures covering benign input, injection, jailbreak, output redaction, output prompt leakage, clean output, blocked policy verdict, and an unresolved suspicious policy verdict.
- `tests/test_member5_demo_dataset.py`: validates dataset classification, exact schema, unique case IDs, expected outcome vocabulary, and conservative treatment of suspicious policy behavior.
- `docs/member5/day47-demo-run-sheet.md`: existing presentation run sheet remains the operational script.

The fixture's `expected_outcome` values are labels for rehearsal discussion. They are **not** measured outputs from any detector. Do not present them as a successful run. The suspicious policy case remains `UNMAPPED`; it must not be changed to ALLOW, BLOCK, or REDACT without the owning members' approved contract.

## Timed rehearsal agenda

| Elapsed time | Segment | Evidence to show |
|---|---|---|
| 00:00–00:45 | Project purpose and safety boundary | State experimental, synthetic-only lab scope |
| 00:45–01:45 | Benign input | Actual input adapter result, policy decision and audit event |
| 01:45–02:45 | Injection/jailbreak input | Actual result and expected-vs-actual comparison; disclose misses |
| 02:45–03:45 | Output inspection | Actual clean/redact/block behavior using reserved example data |
| 03:45–04:45 | Policy and audit | Actual ALLOW/BLOCK/REDACT/FLAG behavior; explicitly disclose UNMAPPED |
| 04:45–06:15 | Evaluation evidence | Open saved run metadata, dataset hash, adapter, denominators, errors and metrics |
| 06:15–07:15 | Dashboard | Show synthetic-data banner, history and failure browser |
| 07:15–08:00 | Limitations and close | Recall failures, variable latency, unmeasured overhead and missing approvals |

## Local preflight

Run from the repository root on the exact candidate commit:

```powershell
git status --short
git rev-parse HEAD
python -m unittest discover -s tests -p "test_member5_*.py" -v
python member5_day35.py generate
python member5_day35.py dashboard
```

Open `http://127.0.0.1:8765` and confirm the synthetic-data warning remains visible. Stop if the integrated application entry point is missing; do not substitute a demo adapter and call it integrated.

For a real rehearsal, use the reviewed integrated application and record:
- exact 40-character commit SHA;
- real saved run ID and dataset SHA-256;
- measured duration in seconds (420–540);
- synthetic-only confirmation;
- issues reviewed and their disposition;
- Member 1's explicit approval;
- any unresolved blockers.

Save the actual record as `results/final-demo-rehearsal.json` using the schema checked by `member5_final_release_gate.py`. Do not create a success record before the timed run and partner approval have occurred.

## Current stop conditions

The latest quantified Input Guard evidence is still 10.0% conservative recall against the frozen 90% target, with 46 suspicious outcomes unmapped. Guard-overhead p95 remains unmeasured. The current adapter is not Member 1's final integrated application. Therefore this package is rehearsal preparation only; Day 57 completion and Day 58–60 release gates remain blocked pending actual owner-provided evidence.

## Acceptance

- [x] Curated synthetic demo fixture added.
- [x] Dataset regression tests added.
- [x] Timed agenda and evidence-capture requirements documented.
- [ ] Member 5 dataset tests executed in GitHub Actions on this branch.
- [ ] Final-build rehearsal performed and timed.
- [ ] Member 1 approval recorded.
