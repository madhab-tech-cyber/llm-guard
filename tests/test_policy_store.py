import tempfile
import unittest
from pathlib import Path

from policy_engine.loader import PolicyError
from policy_engine.store import PolicyStore


POLICY = '''policy_version: "0.1"
policy_id: lab_v1
rules:
  - name: block_injection
    condition: {stage: input, signal: injection, operator: gte, value: 0.9}
    action: BLOCK
    severity: high
    reason: Static reason
'''


class StoreTests(unittest.TestCase):
    def test_invalid_reload_keeps_last_valid_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "policy.yaml"
            path.write_text(POLICY)
            store = PolicyStore(path)
            path.write_text("invalid: policy\n")
            with self.assertRaises(PolicyError):
                store.reload()
            self.assertEqual(store.snapshot()["policy_id"], "lab_v1")

    def test_valid_reload_swaps_and_snapshot_is_isolated(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "policy.yaml"
            path.write_text(POLICY)
            store = PolicyStore(path)
            first = store.snapshot()
            first["rules"][0]["action"] = "ALLOW"
            self.assertEqual(store.snapshot()["rules"][0]["action"], "BLOCK")
            path.write_text(POLICY.replace("lab_v1", "lab_v2"))
            store.reload()
            self.assertEqual(store.snapshot()["policy_id"], "lab_v2")
