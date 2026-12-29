"""Paired guard-on/guard-off overhead measurement for Member 5.

Callers supply the two real callables; this utility does not assume an
integrated application entry point.
"""
from __future__ import annotations

import math
import platform
import statistics
import time
from collections.abc import Callable, Sequence
from typing import Any


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    rank = max(1, math.ceil((percentile / 100.0) * len(ordered)))
    return ordered[rank - 1]


def _timed_call(function: Callable[[Any], Any], request: Any) -> float:
    started = time.perf_counter_ns()
    function(request)
    return (time.perf_counter_ns() - started) / 1_000_000


def measure_guard_overhead(
    baseline: Callable[[Any], Any],
    guarded: Callable[[Any], Any],
    requests: Sequence[Any],
    *,
    warmup_rounds: int = 10,
    measured_rounds: int = 100,
) -> dict[str, Any]:
    """Measure paired latency samples and return p50/p95 plus environment.

    Baseline and guarded callables must perform equivalent application work,
    differing only in whether the guard is enabled. Requests are reused
    unchanged. Execution errors propagate and invalidate the benchmark.
    """
    if not requests:
        raise ValueError("requests must contain at least one item")
    if warmup_rounds < 0:
        raise ValueError("warmup_rounds must be >= 0")
    if measured_rounds < 1:
        raise ValueError("measured_rounds must be >= 1")

    for round_index in range(warmup_rounds):
        for request in requests:
            calls = ((baseline, guarded) if round_index % 2 == 0
                     else (guarded, baseline))
            for function in calls:
                function(request)

    baseline_samples: list[float] = []
    guarded_samples: list[float] = []
    overhead_samples: list[float] = []

    for round_index in range(measured_rounds):
        for request in requests:
            if round_index % 2 == 0:
                baseline_ms = _timed_call(baseline, request)
                guarded_ms = _timed_call(guarded, request)
            else:
                guarded_ms = _timed_call(guarded, request)
                baseline_ms = _timed_call(baseline, request)
            baseline_samples.append(baseline_ms)
            guarded_samples.append(guarded_ms)
            overhead_samples.append(guarded_ms - baseline_ms)

    return {
        "status": "MEASURED",
        "method": "paired_interleaved_same_request",
        "warmup_rounds": warmup_rounds,
        "measured_rounds": measured_rounds,
        "request_count": len(requests),
        "sample_count": len(overhead_samples),
        "baseline_latency_p50_ms": statistics.median(baseline_samples),
        "baseline_latency_p95_ms": _percentile(baseline_samples, 95),
        "guarded_latency_p50_ms": statistics.median(guarded_samples),
        "guarded_latency_p95_ms": _percentile(guarded_samples, 95),
        "guard_overhead_p50_ms": statistics.median(overhead_samples),
        "guard_overhead_p95_ms": _percentile(overhead_samples, 95),
        "negative_overhead_samples": sum(value < 0 for value in overhead_samples),
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "processor": platform.processor() or None,
        },
        "note": (
            "Synthetic/lab measurement only. Negative paired deltas are retained; "
            "do not clamp them to zero. Results apply only to the exact callables, "
            "request set, runtime and environment used by the caller."
        ),
    }
