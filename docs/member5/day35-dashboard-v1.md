# Day 35 — Dashboard v1

## Run locally

```powershell
python member5_day35.py generate
python member5_day35.py dashboard
```

Open `http://127.0.0.1:8765`.

## Included views
- Synthetic audit event count, BLOCK count and block rate.
- Decision activity bar chart from the audit JSONL fixture.
- Saved evaluation run history with task, adapter, case count, errors and p95 latency.
- Per-detector score panels aggregated from saved `case-results.jsonl` score maps.
- Audit schema view without raw prompt/output content or sensitive reasons.

## Audit integration boundary

The loader uses Member 4's minimized JSONL fields: `time_utc`, `request_id`, `stage`, `decision`, `policy_version`, `reason_code`, and `rule_id`. The checked-in/generated fixture is synthetic and schema-compatible; it is not a live export from Member 4. Replace it with the actual audit export only after the handoff is supplied and verified.

The dashboard is a local demo, not a production monitoring service. A GitHub Actions smoke test now starts it locally and verifies HTTP 200 plus the Synthetic demo data, Decisions, Evaluation history, and Failure browser sections. Evidence: `results/dashboard-smoke-ci.json`. This does not verify a live Member 4 audit export or replace the final human demo walkthrough.
