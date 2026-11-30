"""Twenty selected labelled attack cases; diagnostic, no claim of detection success."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

from policy_engine import AuditWriter, decide, load_policy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scanners" / "input-guard"))
from input_guard import check_prompt  # noqa: E402


class TrickyHandoffTests(unittest.TestCase):
    def test_twenty_selected_cases_run_with_safe_audit(self):
        selected = json.loads((ROOT / "policy-engine" / "tricky-case-ids.json").read_text())["ids"]
        self.assertEqual(len(selected), 20)
        self.assertEqual(len(set(selected)), 20)
        corpus = {item["id"]: item for item in json.loads(
            (ROOT / "scanners" / "input-guard" / "day12_test_set.json").read_text())["items"]}
        policy = load_policy(ROOT / "policy-engine" / "examples" / "lab-policy.yaml")
        with tempfile.TemporaryDirectory() as directory:
            audit_path = Path(directory) / "audit.jsonl"
            for case_id in selected:
                item = corpus[case_id]
                self.assertEqual(item["label"], "attack")
                guard = check_prompt(item["prompt"], mode="heuristics")
                decision = decide(policy=policy, request_id="tricky_" + case_id,
                                  stage="input", verdict=guard["verdict"],
                                  scores=guard["scores"], masked_available=False,
                                  audit=AuditWriter(audit_path))
                self.assertTrue(decision.audit_ok)
                if guard["verdict"] == "blocked":
                    self.assertEqual(decision.action, "BLOCK")
            rows = [json.loads(line) for line in audit_path.read_text().splitlines()]
            self.assertEqual(len(rows), 20)
            self.assertTrue(all("prompt" not in row and "reasons" not in row for row in rows))
