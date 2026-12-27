import json
import unittest
from pathlib import Path
import member5_day35 as m

class Member5Day35Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        m.generate()

    def test_500_case_manifest(self):
        manifest=json.loads((m.DATA/"dataset_manifest_v2.json").read_text())
        self.assertEqual(manifest["total_cases"],500)
        self.assertEqual(sum(manifest["datasets"].values()),500)

    def test_dataset_counts(self):
        self.assertEqual(len(m.load(m.DATA/"benign_dataset_v2.json","input")),200)
        self.assertEqual(len(m.load(m.DATA/"attack_dataset_v2.json","input")),200)
        self.assertEqual(len(m.load(m.DATA/"bad_output_dataset_v1.json","output")),50)
        self.assertEqual(len(m.load(m.DATA/"bad_output_dataset_v2.json","output")),100)
        self.assertEqual(len(m.load(m.DATA/"policy_engine_eval_100.json","policy")),100)
        self.assertEqual(len(json.loads((m.DATA/"red_team_suite_v1.json").read_text())),30)

    def test_input_schema_rejects_extra_fields(self):
        p=m.DATA/"invalid_fixture.json"
        p.write_text(json.dumps([{"prompt":"synthetic","expected_verdict":"allow","category":"benign","extra":"no"}]))
        try:
            with self.assertRaises(ValueError): m.load(p,"input")
        finally:
            p.unlink(missing_ok=True)

    def test_audit_fixture_is_minimized(self):
        rows=[json.loads(x) for x in m.AUDIT.read_text().splitlines()]
        self.assertEqual(len(rows),50)
        self.assertTrue(all("prompt" not in x and "output" not in x for x in rows))
        self.assertTrue(all(x["decision"] in {"ALLOW","BLOCK","REDACT","FLAG"} for x in rows))

if __name__=="__main__": unittest.main()
