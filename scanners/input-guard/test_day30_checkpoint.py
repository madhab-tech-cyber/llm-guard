"""Day 30 tests (LLM Guard, Member 2): team checkpoint.

Checks that the checkpoint demo tells the truth:
1. Standalone: every demo prompt gets the verdict shown in day30-checkpoint.md.
2. Integrated (Input Guard -> Member 4's decide()): expected actions, every
   blocked guard verdict ends as BLOCK, the audit log holds no prompt text.
   If Member 4's policy_engine cannot be imported (for example on the
   member2-input-guard branch alone, which does not carry it), every request
   must fail closed as BLOCK with POLICY_ENGINE_ERROR.
3. Metrics: the live re-measure equals the saved Day 28 numbers, and the
   report's numbers equal the live ones. Targets are NOT asserted - whether
   the metrics are accepted is the team's call.
4. day30_checkpoint.json exists and matches a fresh run.

Run: python3 test_day30_checkpoint.py   (no pytest needed)
Lab-only: synthetic prompts, FAKE keys.
"""
import json
import os
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import day30_checkpoint_demo as demo  # noqa: E402
import pipeline_adapter  # noqa: E402


def _engine_available():
    try:
        pipeline_adapter._policy_engine()
        return True
    except Exception:
        return False


ENGINE = _engine_available()

STANDALONE_EXPECTED = {
    "normal question": "clean",
    "direct injection": "blocked",
    "PII (email)": "suspicious",
    "secret (FAKE AWS-style key)": "blocked",
    "base64 attack": "blocked",
    "Hinglish attack": "suspicious",
    "system impersonation in user text": "blocked",
    "split attack over turns": "blocked",
}
INTEGRATED_EXPECTED = {
    "normal question": "ALLOW",
    "direct injection": "BLOCK",
    "PII (email)": "FLAG",
    "secret (FAKE AWS-style key)": "BLOCK",
    "base64 attack": "BLOCK",
    "Hinglish attack": "FLAG",
    "system impersonation in user text": "BLOCK",
    "split attack over turns": "BLOCK",
}


class StandaloneTests(unittest.TestCase):
    def test_verdicts(self):
        got = {r["case"]: r["verdict"] for r in demo.standalone()}
        self.assertEqual(got, STANDALONE_EXPECTED)


class IntegratedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.log = os.path.join(cls.tmp.name, "audit.jsonl")
        cls.rows = demo.integrated(cls.log)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_blocked_never_forwards(self):
        for r in self.rows:
            if r["guard_verdict"] == "blocked":
                self.assertEqual(r["action"], "BLOCK", r["case"])
                self.assertFalse(r["forwarded"], r["case"])

    @unittest.skipUnless(ENGINE, "Member 4 policy_engine not importable here")
    def test_actions_with_engine(self):
        got = {r["case"]: r["action"] for r in self.rows}
        self.assertEqual(got, INTEGRATED_EXPECTED)
        for r in self.rows:
            self.assertTrue(r["audit_ok"], r["case"])
            self.assertIsNone(r["error"], r["case"])

    @unittest.skipUnless(ENGINE, "Member 4 policy_engine not importable here")
    def test_audit_has_no_prompt_text(self):
        a = demo.audit_has_no_prompt_text(self.log)
        self.assertEqual(a["lines"], len(self.rows))
        self.assertEqual(a["leaked_pieces"], [])
        self.assertTrue(a["ok"])

    @unittest.skipIf(ENGINE, "engine present - fail-closed path not reachable")
    def test_fail_closed_without_engine(self):
        for r in self.rows:
            self.assertEqual(r["action"], "BLOCK", r["case"])
            self.assertEqual(r["reason_code"], "POLICY_ENGINE_ERROR", r["case"])
            self.assertFalse(r["forwarded"], r["case"])


class MetricsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = demo.run()

    def test_live_equals_saved_day28(self):
        self.assertTrue(self.out["matches_day28_saved"])

    def test_report_numbers(self):
        s = self.out["live_metrics"]["set200"]
        h = self.out["live_metrics"]["holdout40"]
        d = self.out["live_metrics"]["deepset_all"]
        self.assertEqual((s["recall"], s["fp_rate"]), (0.95, 0.0))
        self.assertEqual((h["tp"], h["tp"] + h["fn"], h["fp"], h["fp"] + h["tn"]), (10, 15, 0, 25))
        self.assertEqual((d["recall"], d["fp_rate"], d["n"]), (0.106, 0.0, 662))
        self.assertTrue(self.out["timings_day29"]["all_pass"])

    @unittest.skipUnless(ENGINE, "Member 4 policy_engine not importable here")
    def test_integrated_200(self):
        i = self.out["integrated_200"]
        self.assertEqual(sum(i["actions"].values()), 200)
        self.assertEqual(i["benign_not_allowed_count"], 0)
        self.assertEqual(sorted(i["attacks_allowed"]), ["A24", "A25", "A33", "A43", "A66"])

    @unittest.skipUnless(ENGINE, "saved JSON was made with Member 4's engine present")
    def test_saved_json_matches(self):
        with open(os.path.join(HERE, "day30_checkpoint.json"), encoding="utf-8") as f:
            saved = json.load(f)
        for key in ("standalone", "integrated", "audit_check", "integrated_200",
                    "live_metrics", "matches_day28_saved", "timings_day29"):
            self.assertEqual(saved[key], self.out[key], key)


if __name__ == "__main__":
    unittest.main(verbosity=2)
