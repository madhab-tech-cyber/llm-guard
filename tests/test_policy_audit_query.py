import tempfile
import unittest
from pathlib import Path

from policy_engine import AuditWriter, decide, load_policy
from policy_engine.audit_query import AuditQueryError, query_audit


class AuditQueryTests(unittest.TestCase):
    def test_query_is_scoped_and_minimized(self):
        policy = load_policy("policy-engine/examples/lab-policy.yaml")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "audit.jsonl"
            for request_id in ("req_one", "req_two", "req_one"):
                decide(policy=policy, request_id=request_id, stage="input",
                       verdict="clean", scores={"injection": 0.0},
                       masked_available=False, audit=AuditWriter(path))
            rows = query_audit(path, "req_one")
            self.assertEqual(len(rows), 2)
            self.assertEqual({row["policy_id"] for row in rows}, {"lab_example"})
            self.assertEqual(query_audit(path, "absent"), [])
            with self.assertRaises(AuditQueryError):
                query_audit(path, "req_one", max_rows=2)

    def test_corrupt_or_unsafe_file_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "audit.jsonl"
            path.write_text('{"raw_prompt":"secret"}\n')
            with self.assertRaises(AuditQueryError):
                query_audit(path, "req_one")
            with self.assertRaises(AuditQueryError):
                query_audit(path, "req_one", max_bytes=5)
            link = Path(tmp) / "link.jsonl"
            link.symlink_to(path)
            with self.assertRaises(AuditQueryError):
                query_audit(link, "req_one")
