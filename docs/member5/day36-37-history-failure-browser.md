# Member 5 — Days 36–37: evaluation history and failure browser

## Day 36: evaluation history
The local dashboard now reads complete timestamped run folders under `results/<run-id>/`. It lists UTC timestamp, run ID, task, adapter, case count, correct/incorrect/error totals, p95 latency and data classification. Users can filter the view by task and adapter. Partial folders without both metadata and summary are ignored; runs are sorted newest first.

## Day 37: failure browser
The browser lists saved case rows whose outcome is `ERROR`, `INCORRECT`, `FP` or `FN`. Search supports run, case, task, adapter, category and expected/actual labels; an outcome filter narrows the list. The view deliberately does not read or display prompt/output text. Error strings are HTML-escaped and truncated to 240 characters.

## Validation
Run:
```powershell
python -m unittest discover -s tests -p "test_member5_dashboard_views.py" -v
python -m unittest discover -s tests -v
python -m compileall -q member5_day35.py member5_dashboard_views.py tests
python member5_day35.py dashboard
```

The connected GitHub environment used for this delivery can read and write repository contents but did not provide a checked-out Python runtime for executing these commands. Therefore the new tests are committed as verification coverage, but **local execution is not claimed**. The existing Day 35 hosted CI success does not validate these new commits until GitHub Actions runs on this branch.

## Boundaries
All generated demo fixtures remain synthetic. A failure listing is only as complete as saved `case-results.jsonl` files. No live detector result, metric target, production readiness, or teammate approval is inferred by these views.
