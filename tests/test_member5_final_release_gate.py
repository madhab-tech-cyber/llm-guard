import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from member5_final_release_gate import assess_final_release


class FinalReleaseGateTests(unittest.TestCase):
    def test_missing_evidence_blocks_tag_readiness(self):
        with tempfile.TemporaryDirectory() as temp:
            report = assess_final_release(Path(temp))
            self.assertEqual(report["status"], "BLOCKED")
            self.assertEqual(report["release_tag"], "v0.1")
            self.assertGreater(report["blocked_checks"], 0)

    def test_complete_consistent_evidence_is_ready_for_manual_tag_review(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            results = root / "results"
            results.mkdir()
            report_path = root / "docs" / "final-report.md"
            report_path.parent.mkdir()
            report_path.write_text("# Final report\nAll evidence attached.\n", encoding="utf-8")
            dataset_path = root / "data" / "curated-demo.jsonl"
            dataset_path.parent.mkdir()
            dataset_path.write_text('{"case":"synthetic-example"}\n', encoding="utf-8")
            sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()
            commit = "a" * 40

            (results / "day58-release-readiness.json").write_text(
                json.dumps({"status": "PASS"}), encoding="utf-8"
            )
            (results / "final-demo-rehearsal.json").write_text(json.dumps({
                "completed": True, "synthetic_only": True, "issues_reviewed": True,
                "member1_approval": "approved", "run_id": "rehearsal-001",
                "duration_seconds": 480, "commit_sha": commit
            }), encoding="utf-8")
            (results / "final-report-evidence.json").write_text(json.dumps({
                "path": "docs/final-report.md", "sha256": sha(report_path)
            }), encoding="utf-8")
            (results / "demo-dataset-evidence.json").write_text(json.dumps({
                "path": "data/curated-demo.jsonl", "sha256": sha(dataset_path),
                "data_classification": "synthetic"
            }), encoding="utf-8")
            (results / "team-release-signoff.json").write_text(json.dumps({
                "release_candidate_commit": commit,
                "owner_signoffs": {f"member{i}": "approved" for i in range(1, 5)},
                "whole_team_review": "approved",
                "unresolved_blockers": []
            }), encoding="utf-8")

            report = assess_final_release(root)
            self.assertEqual(report["status"], "READY_TO_TAG")
            self.assertEqual(report["blocked_checks"], 0)

    def test_report_hash_mismatch_blocks_release(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            results = root / "results"
            results.mkdir()
            report_path = root / "final.md"
            report_path.write_text("# Final\n", encoding="utf-8")
            (results / "day58-release-readiness.json").write_text(
                json.dumps({"status": "PASS"}), encoding="utf-8"
            )
            (results / "final-report-evidence.json").write_text(json.dumps({
                "path": "final.md", "sha256": "0" * 64
            }), encoding="utf-8")
            report = assess_final_release(root)
            check = next(x for x in report["checks"] if x["name"] == "final_report")
            self.assertEqual(check["status"], "BLOCKED")
            self.assertEqual(report["status"], "BLOCKED")


if __name__ == "__main__":
    unittest.main()
