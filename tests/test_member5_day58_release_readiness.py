import json
import tempfile
import unittest
from pathlib import Path

from member5_release_readiness import assess_release


class Day58ReleaseGateTests(unittest.TestCase):
    def test_missing_evidence_blocks_instead_of_assuming_success(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            report = assess_release(root / "results", root / "missing.json")
            self.assertEqual(report["status"], "BLOCKED")
            self.assertEqual(report["checks"][0]["name"], "release_evidence")

    def test_demo_run_cannot_satisfy_live_evaluation_gate(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            results = root / "results"
            run = results / "demo-input"
            run.mkdir(parents=True)
            (run / "metadata.json").write_text(json.dumps({
                "run_id": "demo-input", "task": "input", "adapter": "demo",
                "data_classification": "synthetic"
            }), encoding="utf-8")
            (run / "summary.json").write_text(json.dumps({
                "total": 400, "errors": 0, "recall": 1.0,
                "false_positive_rate": 0.0, "p95_latency_ms": 1.0,
                "guard_overhead_p95_ms": 1.0
            }), encoding="utf-8")
            evidence = root / "evidence.json"
            evidence.write_text(json.dumps({
                "ci": {"full_test_suite": "success", "full_eval": "success"},
                "integrated_pipeline_verified": True,
                "full_eval_run_ids": {"input": "demo-input"},
                "dataset_coverage": {"benign": 200, "attack": 200,
                                     "bad_output": 100, "policy": 100, "red_team": 30},
                "owner_signoffs": {"member1": "approved", "member2": "approved",
                                   "member3": "approved", "member4": "approved"}
            }), encoding="utf-8")
            report = assess_release(results, evidence)
            input_check = next(x for x in report["checks"] if x["name"] == "input_live_eval_artifact")
            self.assertEqual(input_check["status"], "BLOCKED")
            self.assertEqual(report["status"], "BLOCKED")

    def test_missing_overhead_measurement_blocks_threshold(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            results = root / "results"
            run = results / "input-run"
            run.mkdir(parents=True)
            (run / "metadata.json").write_text(json.dumps({
                "run_id": "input-run", "task": "input", "adapter": "live",
                "data_classification": "synthetic"
            }), encoding="utf-8")
            (run / "summary.json").write_text(json.dumps({
                "total": 400, "errors": 0, "recall": 0.95,
                "false_positive_rate": 0.02, "p95_latency_ms": 5.0
            }), encoding="utf-8")
            evidence = root / "evidence.json"
            evidence.write_text(json.dumps({
                "ci": {"full_test_suite": "success", "full_eval": "success"},
                "integrated_pipeline_verified": True,
                "full_eval_run_ids": {"input": "input-run"},
                "dataset_coverage": {"benign": 200, "attack": 200,
                                     "bad_output": 100, "policy": 100, "red_team": 30},
                "owner_signoffs": {"member1": "approved", "member2": "approved",
                                   "member3": "approved", "member4": "approved"}
            }), encoding="utf-8")
            report = assess_release(results, evidence)
            check = next(x for x in report["checks"] if x["name"] == "guard_overhead_p95")
            self.assertEqual(check["status"], "BLOCKED")

    def test_unmapped_suspicious_cases_block_binary_release_scoring(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            results = root / "results"
            run = results / "input-run"
            run.mkdir(parents=True)
            (run / "metadata.json").write_text(json.dumps({
                "run_id": "input-run", "task": "input", "adapter": "live",
                "data_classification": "synthetic"
            }), encoding="utf-8")
            (run / "summary.json").write_text(json.dumps({
                "total": 400, "errors": 0, "unmapped": 3, "recall": 0.95,
                "false_positive_rate": 0.02, "p95_latency_ms": 5.0,
                "guard_overhead_p95_ms": 1.0
            }), encoding="utf-8")
            evidence = root / "evidence.json"
            evidence.write_text(json.dumps({
                "ci": {"full_test_suite": "success", "full_eval": "success"},
                "integrated_pipeline_verified": True,
                "full_eval_run_ids": {"input": "input-run"},
                "dataset_coverage": {"benign": 200, "attack": 200,
                                     "bad_output": 100, "policy": 100, "red_team": 30},
                "owner_signoffs": {"member1": "approved", "member2": "approved",
                                   "member3": "approved", "member4": "approved"}
            }), encoding="utf-8")
            report = assess_release(results, evidence)
            check = next(x for x in report["checks"] if x["name"] == "input_unmapped_cases")
            self.assertEqual(check["status"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
