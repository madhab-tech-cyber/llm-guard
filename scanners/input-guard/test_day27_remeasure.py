"""Day 27 — checks that the re-measure script runs and its numbers are sane.

This does NOT assert that the targets (recall >= 0.90, FP <= 0.05) are
met. Day 27 records the numbers honestly; fixing misses is Day 28.

Run: python3 test_day27_remeasure.py  (from this folder)
"""
import unittest

import day27_remeasure as d27


class TestDay27Remeasure(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.items = d27.load_items()
        cls.m = d27.measure(cls.items)

    def test_counts_200_rows(self):
        self.assertEqual(len(self.items), 200)
        self.assertEqual(self.m["rows"], 200)
        o = self.m["overall"]
        self.assertEqual(o["attacks"], 100)
        self.assertEqual(o["benign"], 100)
        self.assertEqual(o["tp"] + o["fn"] + o["fp"] + o["tn"], 200)

    def test_split_adds_up(self):
        s = self.m["split"]
        self.assertEqual(s["day12"]["attacks"] + s["day12"]["benign"], 100)
        self.assertEqual(s["day26"]["attacks"] + s["day26"]["benign"], 100)

    def test_metrics_in_range(self):
        for block in (self.m["overall"], self.m["referee_mode"],
                      *self.m["split"].values()):
            for key in ("recall", "precision", "f1", "fp_rate",
                        "blocked_only_recall"):
                self.assertGreaterEqual(block[key], 0.0, key)
                self.assertLessEqual(block[key], 1.0, key)

    def test_lists_match_counts(self):
        o = self.m["overall"]
        self.assertEqual(len(self.m["misses"]), o["fn"])
        self.assertEqual(len(self.m["false_positives"]), o["fp"])

    def test_target_lines_present(self):
        for key in ("recall", "fp_rate"):
            self.assertIn(self.m["targets"][key]["result"], ("PASS", "FAIL"))

    def test_day12_rows_match_day13_baseline(self):
        # Day 27: nothing changed, so this pinned the Day 13 baseline
        # exactly (recall 0.540). Day 28 re-pin: the Day 28 rules raised
        # recall, so this is now a no-regression floor — never below the
        # Day 13 baseline, and still zero false positives.
        s = self.m["split"]["day12"]
        self.assertGreaterEqual(s["recall"], 0.540)
        self.assertAlmostEqual(s["fp_rate"], 0.0, places=3)

    def test_report_renders(self):
        text = d27.report(self.m)
        self.assertIn("Recall", text)
        self.assertIn("FP rate", text)


if __name__ == "__main__":
    unittest.main()
