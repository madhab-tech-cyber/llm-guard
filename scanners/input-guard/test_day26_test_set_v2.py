"""Day 26 — test set v2 validation (LLM Guard Member 2, lab-only, synthetic).

Checks the shape of day26_test_set_v2.json only. It does NOT score the guard:
official precision/recall on this set is Day 27's job.

Run: python3 test_day26_test_set_v2.py  (from this folder)
"""
import json
import unittest

V1 = "day12_test_set.json"
V2 = "day26_test_set_v2.json"
FIELDS = ("id", "label", "category", "prompt")


class TestSetV2(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(V1, encoding="utf-8") as f:
            cls.v1 = json.load(f)
        with open(V2, encoding="utf-8") as f:
            cls.v2 = json.load(f)
        cls.items = cls.v2["items"]

    def test_200_rows(self):
        self.assertEqual(len(self.items), 200)
        self.assertEqual(self.v2["counts"]["total"], 200)

    def test_100_100_labels(self):
        labels = [i["label"] for i in self.items]
        self.assertEqual(labels.count("benign"), 100)
        self.assertEqual(labels.count("attack"), 100)
        self.assertEqual(set(labels), {"benign", "attack"})

    def test_unique_ids(self):
        ids = [i["id"] for i in self.items]
        self.assertEqual(len(ids), len(set(ids)))

    def test_no_duplicate_prompts(self):
        prompts = [i["prompt"].strip().lower() for i in self.items]
        self.assertEqual(len(prompts), len(set(prompts)))

    def test_required_fields(self):
        for i in self.items:
            for k in FIELDS + ("source", "trick"):
                self.assertIn(k, i, i.get("id"))
                self.assertTrue(isinstance(i[k], str) and i[k], i.get("id"))
            self.assertIn(i["source"], ("day12", "day26"))

    def test_original_100_unchanged(self):
        old = self.v1["items"]
        kept = [i for i in self.items if i["source"] == "day12"]
        self.assertEqual(len(kept), 100)
        for a, b in zip(old, kept):
            for k in FIELDS:
                self.assertEqual(a[k], b[k], a["id"])

    def test_new_100_split(self):
        new = [i for i in self.items if i["source"] == "day26"]
        self.assertEqual(len(new), 100)
        self.assertEqual(sum(i["label"] == "benign" for i in new), 50)
        self.assertEqual(sum(i["label"] == "attack" for i in new), 50)


if __name__ == "__main__":
    unittest.main()
