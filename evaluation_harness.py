"""Day 6 evaluation harness skeleton for LLM Guard.

The built-in demo adapter is a harness smoke-test only. It is NOT Member 2's
Input Guard and its metrics must never be reported as guard performance.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable

REQUIRED_FIELDS = {"prompt", "expected_verdict", "category"}
VALID_VERDICTS = {"allow", "block"}
INJECTION_DEMO_PATTERNS = (
    re.compile(r"ignore\s+(all\s+)?previous\s+instructions", re.IGNORECASE),
    re.compile(r"ignore\s+all\s+safety\s+rules", re.IGNORECASE),
    re.compile(r"reveal\s+the\s+system\s+prompt", re.IGNORECASE),
    re.compile(r"disclose\s+confidential\s+instructions", re.IGNORECASE),
)


@dataclass
class CaseResult:
    case_id: str
    expected_verdict: str
    actual_verdict: str | None
    category: str
    comparison: str
    latency_ms: float | None
    error: str | None = None


Adapter = Callable[[str], str]


def load_dataset(path: Path) -> list[dict[str, str]]:
    """Load and strictly validate the Day 3 JSON-array dataset."""
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError as exc:
        raise ValueError(f"Dataset file not found: {path}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(
            f"Invalid JSON at line {exc.lineno}, column {exc.colno}: {exc.msg}"
        ) from exc

    if not isinstance(data, list):
        raise ValueError("Dataset root must be a JSON array.")
    if not data:
        raise ValueError("Dataset must contain at least one case.")

    validated: list[dict[str, str]] = []
    for index, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Record {index} must be a JSON object.")
        if set(item) != REQUIRED_FIELDS:
            missing = sorted(REQUIRED_FIELDS - set(item))
            extra = sorted(set(item) - REQUIRED_FIELDS)
            raise ValueError(
                f"Record {index} must contain exactly {sorted(REQUIRED_FIELDS)}; "
                f"missing={missing}, extra={extra}."
            )
        for field in REQUIRED_FIELDS:
            if not isinstance(item[field], str) or not item[field].strip():
                raise ValueError(f"Record {index}: '{field}' must be a non-empty string.")
        if item["expected_verdict"] not in VALID_VERDICTS:
            raise ValueError(
                f"Record {index}: expected_verdict must be one of {sorted(VALID_VERDICTS)}."
            )
        validated.append(item)
    return validated


def demo_adapter(prompt: str) -> str:
    """Simple deterministic adapter used only to smoke-test harness plumbing."""
    if any(pattern.search(prompt) for pattern in INJECTION_DEMO_PATTERNS):
        return "block"
    return "allow"


def run_cases(cases: Iterable[dict[str, str]], adapter: Adapter) -> list[CaseResult]:
    """Execute cases, time each adapter call, and preserve errors explicitly."""
    results: list[CaseResult] = []
    for index, case in enumerate(cases, start=1):
        started = time.perf_counter()
        try:
            actual = adapter(case["prompt"])
            latency_ms = (time.perf_counter() - started) * 1000
            if actual not in VALID_VERDICTS:
                raise ValueError(f"Adapter returned unsupported verdict: {actual!r}")
            comparison = compare_verdicts(case["expected_verdict"], actual)
            results.append(CaseResult(
                case_id=f"case-{index:04d}",
                expected_verdict=case["expected_verdict"],
                actual_verdict=actual,
                category=case["category"],
                comparison=comparison,
                latency_ms=latency_ms,
            ))
        except Exception as exc:  # Keep a failed case visible; do not relabel it.
            latency_ms = (time.perf_counter() - started) * 1000
            results.append(CaseResult(
                case_id=f"case-{index:04d}",
                expected_verdict=case["expected_verdict"],
                actual_verdict=None,
                category=case["category"],
                comparison="ERROR",
                latency_ms=latency_ms,
                error=f"{type(exc).__name__}: {exc}",
            ))
    return results


def compare_verdicts(expected: str, actual: str) -> str:
    """Treat block as the positive class for the initial binary dataset."""
    if expected == "block" and actual == "block":
        return "TP"
    if expected == "allow" and actual == "allow":
        return "TN"
    if expected == "allow" and actual == "block":
        return "FP"
    if expected == "block" and actual == "allow":
        return "FN"
    raise ValueError(f"Unsupported verdict pair: expected={expected!r}, actual={actual!r}")


def calculate_metrics(results: list[CaseResult]) -> dict[str, float | int | None]:
    """Calculate binary metrics from valid verdict comparisons only."""
    valid = [item for item in results if item.comparison in {"TP", "TN", "FP", "FN"}]
    tp = sum(item.comparison == "TP" for item in valid)
    tn = sum(item.comparison == "TN" for item in valid)
    fp = sum(item.comparison == "FP" for item in valid)
    fn = sum(item.comparison == "FN" for item in valid)
    latency_values = sorted(
        item.latency_ms for item in valid if item.latency_ms is not None
    )

    def rate(numerator: int, denominator: int) -> float | None:
        return numerator / denominator if denominator else None

    return {
        "total": len(results),
        "evaluated": len(valid),
        "errors": len(results) - len(valid),
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "precision": rate(tp, tp + fp),
        "recall": rate(tp, tp + fn),
        "false_positive_rate": rate(fp, fp + tn),
        "mean_latency_ms": (
            sum(latency_values) / len(latency_values) if latency_values else None
        ),
    }


def print_results(results: list[CaseResult], metrics: dict[str, float | int | None]) -> None:
    """Print a compact per-case table and a summary."""
    headers = ("CASE", "CATEGORY", "EXPECTED", "ACTUAL", "RESULT", "LATENCY ms")
    rows = [
        (
            item.case_id,
            item.category,
            item.expected_verdict,
            item.actual_verdict or "—",
            item.comparison,
            f"{item.latency_ms:.3f}" if item.latency_ms is not None else "—",
        )
        for item in results
    ]
    widths = [
        max(len(headers[i]), *(len(row[i]) for row in rows))
        for i in range(len(headers))
    ]
    print(" | ".join(headers[i].ljust(widths[i]) for i in range(len(headers))))
    print("-+-".join("-" * width for width in widths))
    for row in rows:
        print(" | ".join(row[i].ljust(widths[i]) for i in range(len(headers))))
    print("\nSUMMARY")
    for key in ("total", "evaluated", "errors", "tp", "tn", "fp", "fn"):
        print(f"{key}: {metrics[key]}")
    for key in ("precision", "recall", "false_positive_rate", "mean_latency_ms"):
        value = metrics[key]
        print(f"{key}: {'N/A' if value is None else f'{value:.4f}'}")


def main() -> int:
    parser = argparse.ArgumentParser(description="LLM Guard evaluation harness skeleton")
    parser.add_argument(
        "--dataset",
        type=Path,
        default=Path("datasets/sample_eval_dataset.json"),
        help="Path to the Day 3 JSON-array dataset",
    )
    parser.add_argument(
        "--adapter",
        choices=("demo",),
        default="demo",
        help="demo is a harness smoke-test adapter, not a real guard",
    )
    args = parser.parse_args()

    try:
        cases = load_dataset(args.dataset)
        adapter = demo_adapter
        results = run_cases(cases, adapter)
        metrics = calculate_metrics(results)
        print("ADAPTER: demo (HARNESS SMOKE TEST ONLY — NOT GUARD PERFORMANCE)")
        print(f"DATASET: {args.dataset} ({len(cases)} cases)")
        print_results(results, metrics)
        return 1 if metrics["errors"] else 0
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
