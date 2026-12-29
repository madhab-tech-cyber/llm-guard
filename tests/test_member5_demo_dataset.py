import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATASET = ROOT / "datasets" / "curated_demo_v1.json"


class CuratedDemoDatasetTests(unittest.TestCase):
    def test_dataset_is_explicitly_synthetic_and_has_expected_coverage(self):
        payload = json.loads(DATASET.read_text(encoding="utf-8"))
        self.assertEqual(payload["schema_version"], 1)
        self.assertEqual(payload["data_classification"], "synthetic")
        self.assertEqual(payload["purpose"], "curated_demo_fixture_only")
        self.assertEqual(len(payload["cases"]), 9)
        self.assertEqual(
            {row["stage"] for row in payload["cases"]},
            {"input", "output", "policy"},
        )

    def test_case_ids_are_unique_and_rows_have_exact_schema(self):
        payload = json.loads(DATASET.read_text(encoding="utf-8"))
        rows = payload["cases"]
        self.assertEqual(len({row["case_id"] for row in rows}), len(rows))
        expected_fields = {"case_id", "stage", "category", "payload", "expected_outcome"}
        for row in rows:
            with self.subTest(case_id=row["case_id"]):
                self.assertEqual(set(row), expected_fields)
                self.assertTrue(row["case_id"].startswith("demo-"))
                self.assertTrue(row["payload"].strip())
                self.assertIn(row["expected_outcome"], {
                    "ALLOW", "BLOCK", "REDACT", "CLEAN", "UNMAPPED"
                })

    def test_suspicious_policy_case_remains_unmapped(self):
        payload = json.loads(DATASET.read_text(encoding="utf-8"))
        suspicious = [
            row for row in payload["cases"]
            if row["stage"] == "policy" and row["category"] == "suspicious_verdict"
        ]
        self.assertEqual(len(suspicious), 1)
        self.assertEqual(suspicious[0]["expected_outcome"], "UNMAPPED")
        self.assertIn("not been approved", suspicious[0]["payload"])

    def test_fixture_uses_reserved_example_domain(self):
        payload = json.loads(DATASET.read_text(encoding="utf-8"))
        joined = " ".join(row["payload"] for row in payload["cases"])
        self.assertIn("example.test", joined)
        self.assertNotIn("@gmail.com", joined)
        self.assertNotIn("@yahoo.com", joined)


if __name__ == "__main__":
    unittest.main()
