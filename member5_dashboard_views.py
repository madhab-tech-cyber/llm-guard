"""Safe, read-only evaluation history and failure browser for the local demo dashboard.

Only aggregate metadata and per-case result fields are rendered. Prompt/output text is
never read from case-results.jsonl by this module.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

FAILURE_OUTCOMES = {"ERROR", "INCORRECT", "FP", "FN"}


def _read_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None


def collect_evaluation_runs(results_dir: Path) -> list[dict]:
    """Load valid saved run metadata/summaries, newest first; ignore partial folders."""
    runs = []
    if not results_dir.exists():
        return runs
    for summary_path in results_dir.glob("*/summary.json"):
        folder = summary_path.parent
        metadata = _read_json(folder / "metadata.json")
        summary = _read_json(summary_path)
        if not isinstance(metadata, dict) or not isinstance(summary, dict):
            continue
        run_id = metadata.get("run_id")
        task = metadata.get("task")
        adapter = metadata.get("adapter")
        if not all(isinstance(value, str) and value for value in (run_id, task, adapter)):
            continue
        runs.append({
            "run_id": run_id,
            "task": task,
            "adapter": adapter,
            "timestamp_utc": str(metadata.get("timestamp_utc") or ""),
            "classification": str(metadata.get("data_classification") or "unspecified"),
            "total": summary.get("total", 0),
            "errors": summary.get("errors", 0),
            "correct": summary.get("correct", 0),
            "incorrect": summary.get("incorrect", 0),
            "p95_latency_ms": summary.get("p95_latency_ms"),
            "case_file": folder / "case-results.jsonl",
        })
    return sorted(runs, key=lambda item: item["timestamp_utc"], reverse=True)


def collect_failures(runs: list[dict]) -> list[dict]:
    """Collect error/mismatch rows without reading or exposing prompt/output fields."""
    failures = []
    for run in runs:
        case_file = run["case_file"]
        if not case_file.is_file():
            continue
        try:
            lines = case_file.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeError):
            continue
        for line_number, line in enumerate(lines, 1):
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not isinstance(row, dict) or row.get("outcome") not in FAILURE_OUTCOMES:
                continue
            failures.append({
                "run_id": run["run_id"],
                "task": run["task"],
                "adapter": run["adapter"],
                "case_id": str(row.get("case_id") or f"line-{line_number}"),
                "category": str(row.get("category") or "uncategorized"),
                "expected": str(row.get("expected") if row.get("expected") is not None else "—"),
                "actual": str(row.get("actual") if row.get("actual") is not None else "—"),
                "outcome": str(row.get("outcome")),
                "latency_ms": row.get("latency_ms"),
                "error": str(row.get("error") or ""),
            })
    return failures


def _cell(value) -> str:
    return html.escape(str(value if value is not None else "—"))


def render_evaluation_views(results_dir: Path) -> str:
    """Render Day 36 history and Day 37 failure browser as safe local HTML."""
    runs = collect_evaluation_runs(results_dir)
    failures = collect_failures(runs)
    history_rows = []
    for run in runs:
        history_rows.append(
            "<tr class='eval-run' "
            f"data-task='{_cell(run['task'])}' data-adapter='{_cell(run['adapter'])}'>"
            f"<td>{_cell(run['timestamp_utc'])}</td><td>{_cell(run['run_id'])}</td>"
            f"<td>{_cell(run['task'])}</td><td>{_cell(run['adapter'])}</td>"
            f"<td>{_cell(run['total'])}</td><td>{_cell(run['correct'])}</td>"
            f"<td>{_cell(run['incorrect'])}</td><td>{_cell(run['errors'])}</td>"
            f"<td>{_cell(run['p95_latency_ms'])}</td>"
            f"<td>{_cell(run['classification'])}</td></tr>"
        )
    failure_rows = []
    for item in failures:
        failure_rows.append(
            "<tr class='eval-failure' "
            f"data-outcome='{_cell(item['outcome'])}' "
            f"data-search='{_cell(' '.join(str(item[k]) for k in ('run_id','task','adapter','case_id','category','expected','actual','outcome'))).lower()}'>"
            f"<td>{_cell(item['run_id'])}</td><td>{_cell(item['case_id'])}</td>"
            f"<td>{_cell(item['task'])}</td><td>{_cell(item['adapter'])}</td>"
            f"<td>{_cell(item['category'])}</td><td>{_cell(item['expected'])}</td>"
            f"<td>{_cell(item['actual'])}</td><td><strong>{_cell(item['outcome'])}</strong></td>"
            f"<td>{_cell(item['latency_ms'])}</td><td>{_cell(item['error'][:240])}</td></tr>"
        )
    history_body = "".join(history_rows) or "<tr><td colspan='10'>No complete saved evaluation runs yet. Run an evaluation to populate history.</td></tr>"
    failure_body = "".join(failure_rows) or "<tr><td colspan='10'>No saved failures found. This is not a pass claim when no live runs exist.</td></tr>"
    return f"""
<section id="evaluation-history">
<h2>Day 36 — Evaluation history</h2>
<p>Saved runs only. Demo runs are synthetic harness checks, not live guard performance.</p>
<div class="eval-filters">
<label>Task <select id="history-task"><option value="">All</option><option>input</option><option>output</option><option>policy</option></select></label>
<label>Adapter <select id="history-adapter"><option value="">All</option><option>demo</option><option>live</option></select></label>
</div>
<p id="history-count">{len(runs)} saved run(s)</p>
<div style="overflow-x:auto"><table id="history-table" border="1">
<thead><tr><th>Timestamp (UTC)</th><th>Run ID</th><th>Task</th><th>Adapter</th><th>Cases</th><th>Correct</th><th>Incorrect</th><th>Errors</th><th>p95 ms</th><th>Data class</th></tr></thead>
<tbody>{history_body}</tbody></table></div>
</section>
<section id="failure-browser">
<h2>Day 37 — Failure browser</h2>
<p>Shows saved ERROR, INCORRECT, FP and FN records. Prompt and output contents are deliberately excluded.</p>
<label>Search <input id="failure-search" type="search" placeholder="Run, case, category, expected or actual"></label>
<label>Outcome <select id="failure-outcome"><option value="">All failures</option><option>ERROR</option><option>INCORRECT</option><option>FP</option><option>FN</option></select></label>
<p id="failure-count">{len(failures)} failure record(s)</p>
<div style="overflow-x:auto"><table id="failure-table" border="1">
<thead><tr><th>Run ID</th><th>Case</th><th>Task</th><th>Adapter</th><th>Category</th><th>Expected</th><th>Actual</th><th>Outcome</th><th>Latency ms</th><th>Error (truncated)</th></tr></thead>
<tbody>{failure_body}</tbody></table></div>
</section>
<script>
(function() {{
  const task = document.getElementById('history-task');
  const adapter = document.getElementById('history-adapter');
  const historyRows = Array.from(document.querySelectorAll('.eval-run'));
  function filterHistory() {{
    let visible = 0;
    historyRows.forEach(row => {{
      const show = (!task.value || row.dataset.task === task.value) &&
                   (!adapter.value || row.dataset.adapter === adapter.value);
      row.hidden = !show;
      if (show) visible++;
    }});
    document.getElementById('history-count').textContent = visible + ' visible run(s) / {len(runs)} saved';
  }}
  task.addEventListener('change', filterHistory);
  adapter.addEventListener('change', filterHistory);
  const search = document.getElementById('failure-search');
  const outcome = document.getElementById('failure-outcome');
  const failureRows = Array.from(document.querySelectorAll('.eval-failure'));
  function filterFailures() {{
    let visible = 0;
    const term = search.value.toLowerCase();
    failureRows.forEach(row => {{
      const show = (!outcome.value || row.dataset.outcome === outcome.value) &&
                   (!term || row.dataset.search.includes(term));
      row.hidden = !show;
      if (show) visible++;
    }});
    document.getElementById('failure-count').textContent = visible + ' visible failure(s) / {len(failures)} saved';
  }}
  search.addEventListener('input', filterFailures);
  outcome.addEventListener('change', filterFailures);
}})();
</script>
"""
