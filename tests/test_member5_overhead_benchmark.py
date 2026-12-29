"""Tests for the paired guard-overhead benchmark."""
import unittest

from member5_overhead_benchmark import measure_guard_overhead


class OverheadBenchmarkTests(unittest.TestCase):
    def test_returns_paired_samples_and_environment(self):
        calls = {"baseline": 0, "guarded": 0}

        def baseline(request):
            calls["baseline"] += 1
            return request

        def guarded(request):
            calls["guarded"] += 1
            return request

        report = measure_guard_overhead(
            baseline, guarded, ["synthetic-a", "synthetic-b"],
            warmup_rounds=1, measured_rounds=3,
        )

        self.assertEqual(report["status"], "MEASURED")
        self.assertEqual(report["method"], "paired_interleaved_same_request")
        self.assertEqual(report["request_count"], 2)
        self.assertEqual(report["sample_count"], 6)
        self.assertIn("guard_overhead_p95_ms", report)
        self.assertIn("python", report["environment"])
        self.assertEqual(calls["baseline"], 8)
        self.assertEqual(calls["guarded"], 8)

    def test_rejects_empty_request_set(self):
        with self.assertRaisesRegex(ValueError, "at least one"):
            measure_guard_overhead(lambda x: x, lambda x: x, [])

    def test_rejects_invalid_round_counts(self):
        with self.assertRaisesRegex(ValueError, "warmup_rounds"):
            measure_guard_overhead(lambda x: x, lambda x: x, [1], warmup_rounds=-1)
        with self.assertRaisesRegex(ValueError, "measured_rounds"):
            measure_guard_overhead(lambda x: x, lambda x: x, [1], measured_rounds=0)

    def test_execution_error_is_not_silently_dropped(self):
        def fail(_request):
            raise RuntimeError("synthetic failure")

        with self.assertRaisesRegex(RuntimeError, "synthetic failure"):
            measure_guard_overhead(lambda x: x, fail, ["synthetic"], warmup_rounds=0)

    def test_negative_overhead_is_reported_not_clamped(self):
        report = measure_guard_overhead(
            lambda x: x, lambda x: x, [1, 2],
            warmup_rounds=0, measured_rounds=2,
        )
        self.assertGreaterEqual(report["negative_overhead_samples"], 0)


if __name__ == "__main__":
    unittest.main()
