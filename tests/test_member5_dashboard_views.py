import json
import tempfile
import unittest
from pathlib import Path

from member5_dashboard_views import collect_evaluation_runs, collect_failures, render_evaluation_views


class DashboardHistoryTests(unittest.TestCase):
    def write_run(self, root, name, timestamp, cases, summary=None):
        folder = root / name
        folder.mkdir()
        (folder / "metadata.json").write_text(json.dumps({
            "run_id": name, "task": "input", "adapter": "demo",
            "timestamp_utc": timestamp, "data_classification": "synthetic"
        }), encoding="utf-8")
        (folder / "summary.json").write_text(json.dumps(summary or {
            "total": len(cases), "correct": 1, "incorrect": 1, "errors": 1,
            "p95_latency_ms": 2.5
        }), encoding="utf-8")
        (folder / "case-results.jsonl").write_text(
            "".join(json.dumps(row) + "\n" for row in cases), encoding="utf-8"
        )

    def test_history_is_sorted_newest_first_and_skips_partial_runs(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.write_run(root, "older", "2026-12-01T00:00:00Z", [])
            self.write_run(root, "newer", "2026-12-02T00:00:00Z", [])
            (root / "partial").mkdir()
            runs = collect_evaluation_runs(root)
            self.assertEqual([run["run_id"] for run in runs], ["newer", "older"])

    def test_failure_browser_includes_only_failure_outcomes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cases = [
                {"case_id": "bad-1", "outcome": "FN", "expected": "block", "actual": "allow"},
                {"case_id": "bad-2", "outcome": "ERROR", "expected": "block", "actual": None,
                 "error": "RuntimeError: mapping pending"},
                {"case_id": "good-1", "outcome": "TP", "expected": "block", "actual": "block"},
            ]
            self.write_run(root, "run-1", "2026-12-02T00:00:00Z", cases)
            runs = collect_evaluation_runs(root)
            failures = collect_failures(runs)
            self.assertEqual([x["case_id"] for x in failures], ["bad-1", "bad-2"])
            self.assertNotIn("good-1", [x["case_id"] for x in failures])

    def test_rendered_views_escape_untrusted_fields_and_omit_prompt_content(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            cases = [{
                "case_id": "<script>alert(1)</script>", "outcome": "ERROR",
                "expected": "block", "actual": None, "category": "injection",
                "error": "safe <detail>", "prompt": "must never be shown"
            }]
            self.write_run(root, "run-x", "2026-12-02T00:00:00Z", cases)
            page = render_evaluation_views(root)
            self.assertIn("&lt;script&gt;", page)
            self.assertNotIn("<script>alert(1)</script>", page)
            self.assertNotIn("must never be shown", page)
            self.assertIn("Day 36", page)
            self.assertIn("Day 37", page)
            self.assertIn("history-task", page)
            self.assertIn("failure-outcome", page)


if __name__ == "__main__":
    unittest.main()
