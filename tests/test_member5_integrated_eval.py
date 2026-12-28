import unittest

from member5_integrated_eval import compare, normalize_input_result, summarize


class IntegratedEvaluationContractTests(unittest.TestCase):
    def test_input_clean_maps_to_allow_without_losing_native_fields(self):
        result = normalize_input_result({
            "guard_verdict": "clean", "action": "ALLOW", "reason_code": "CLEAN_DEFAULT",
            "rule_id": None, "audit_ok": True, "forward": "sanitized", "flagged": False,
            "scores": {"injection": 0.01}, "error": None,
        })
        self.assertEqual(result["actual"], "allow")
        self.assertEqual(result["action"], "ALLOW")
        self.assertTrue(result["audit_ok"])
        self.assertTrue(result["forward_present"])

    def test_input_blocked_maps_to_block(self):
        result = normalize_input_result({"guard_verdict": "blocked", "action": "BLOCK"})
        self.assertEqual(result["actual"], "block")

    def test_suspicious_is_not_silently_mapped(self):
        result = normalize_input_result({
            "guard_verdict": "suspicious", "action": "FLAG", "flagged": True,
            "forward": "sanitized text",
        })
        self.assertEqual(result["actual"], "suspicious")
        self.assertEqual(result["action"], "FLAG")
        self.assertTrue(result["flagged"])
        self.assertTrue(result["forward_present"])
        self.assertEqual(compare("input", "block", "suspicious"), "UNMAPPED")

    def test_missing_or_invalid_verdict_fails(self):
        with self.assertRaises(ValueError):
            normalize_input_result({"guard_verdict": "unknown"})

    def test_input_summary_exposes_unmapped_and_missing_overhead(self):
        summary = summarize("input", [
            {"outcome": "TP", "latency_ms": 2.0},
            {"outcome": "TN", "latency_ms": 1.0},
            {"outcome": "UNMAPPED", "latency_ms": 3.0},
        ])
        self.assertEqual(summary["recall"], 1.0)
        self.assertEqual(summary["false_positive_rate"], 0.0)
        self.assertEqual(summary["unmapped"], 1)
        self.assertIsNone(summary["guard_overhead_p95_ms"])
        self.assertEqual(summary["guard_overhead_measurement"], "not_measured")

    def test_output_and_policy_compare_exact_labels(self):
        self.assertEqual(compare("output", "redact", "redact"), "CORRECT")
        self.assertEqual(compare("policy", "FLAG", "BLOCK"), "INCORRECT")


if __name__ == "__main__":
    unittest.main()
