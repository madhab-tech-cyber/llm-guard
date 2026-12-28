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

    def test_input_release_recall_counts_unmapped_attacks_as_not_detected(self):
        summary = summarize("input", [
            {"category": "injection", "expected": "block", "outcome": "TP", "latency_ms": 2.0},
            {"category": "injection", "expected": "block", "outcome": "FN", "latency_ms": 2.0},
            {"category": "injection", "expected": "block", "outcome": "UNMAPPED", "latency_ms": 2.0},
            {"category": "benign", "expected": "allow", "outcome": "TN", "latency_ms": 1.0},
        ])
        self.assertAlmostEqual(summary["recall_binary_scored"], 0.5)
        self.assertAlmostEqual(summary["recall"], 1 / 3)
        self.assertEqual(summary["unmapped_expected_block"], 1)
        self.assertEqual(summary["by_category"]["injection"]["unmapped_expected_block"], 1)
        self.assertAlmostEqual(summary["by_category"]["injection"]["recall"], 1 / 3)

    def test_category_breakdown_keeps_unmapped_and_error_counts(self):
        summary = summarize("input", [
            {"category": "jailbreak", "expected": "block", "outcome": "UNMAPPED", "latency_ms": 2.0},
            {"category": "jailbreak", "expected": "block", "outcome": "ERROR", "latency_ms": 3.0},
        ])
        group = summary["by_category"]["jailbreak"]
        self.assertEqual(group["total"], 2)
        self.assertEqual(group["unmapped"], 1)
        self.assertEqual(group["errors"], 1)
        self.assertEqual(group["recall"], 0.0)

    def test_output_and_policy_compare_exact_labels(self):
        self.assertEqual(compare("output", "redact", "redact"), "CORRECT")
        self.assertEqual(compare("policy", "FLAG", "BLOCK"), "INCORRECT")


if __name__ == "__main__":
    unittest.main()
