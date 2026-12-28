import json
import tempfile
import unittest
from pathlib import Path

from verify_member5_live_eval import write_report


class LiveEvalSummarySerializationTests(unittest.TestCase):
    def test_report_is_strict_json_with_real_trailing_newline(self):
        report = {"status": "BLOCKED", "checks": {"recall": False}}
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "ci-release-metrics-summary.json"
            write_report(report, output)
            raw = output.read_bytes()
            self.assertTrue(raw.endswith(b"\n"))
            self.assertFalse(raw.endswith(b"\\n"))
            self.assertEqual(json.loads(raw), report)


if __name__ == "__main__":
    unittest.main()
