"""Verify live CI artifacts and report frozen Day 58 threshold status."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"


def write_report(report: dict, output_path: Path) -> None:
    """Write strict JSON followed by one actual newline."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    required = {"input", "output", "policy"}
    seen: dict[str, Path] = {}
    for folder in RESULTS.iterdir():
        if not folder.is_dir():
            continue
        metadata_path = folder / "metadata.json"
        summary_path = folder / "summary.json"
        if not metadata_path.is_file() or not summary_path.is_file():
            continue
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        if metadata.get("adapter") == "live" and metadata.get("task") in required:
            seen[metadata["task"]] = folder

    missing = required - seen.keys()
    if missing:
        raise SystemExit(f"Missing live task artifacts: {sorted(missing)}")

    summaries = {}
    for task, folder in sorted(seen.items()):
        metadata = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
        summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
        if metadata.get("data_classification") != "synthetic":
            raise SystemExit(f"{task}: artifact is not classified synthetic")
        if metadata.get("run_id") != folder.name:
            raise SystemExit(f"{task}: run_id does not match directory")
        if not isinstance(summary.get("total"), int) or summary["total"] <= 0:
            raise SystemExit(f"{task}: no cases evaluated")
        if summary.get("errors") != 0:
            raise SystemExit(f"{task}: execution errors found: {summary.get('errors')}")
        summaries[task] = summary
        print(f"{task}: PASS — {summary['total']} live synthetic cases, "
              f"{summary.get('unmapped', 0)} unmapped, 0 errors ({folder.name})")

    input_summary = summaries["input"]
    thresholds = {
        "recall_min": 0.90,
        "false_positive_rate_max": 0.05,
        "decision_latency_p95_ms_max_exclusive": 10.0,
        "guard_overhead_p95_ms_max_exclusive": 300.0,
    }
    measured = {
        "recall": input_summary.get("recall"),
        "recall_binary_scored": input_summary.get("recall_binary_scored"),
        "unmapped_expected_block": input_summary.get("unmapped_expected_block"),
        "false_positive_rate": input_summary.get("false_positive_rate"),
        "p95_latency_ms": input_summary.get("p95_latency_ms"),
        "guard_overhead_p95_ms": input_summary.get("guard_overhead_p95_ms"),
        "unmapped": input_summary.get("unmapped"),
    }
    checks = {
        "no_unmapped_input_verdicts": measured["unmapped"] == 0,
        "recall_at_least_90_percent": isinstance(measured["recall"], (int, float))
            and measured["recall"] >= thresholds["recall_min"],
        "false_positive_rate_at_most_5_percent": isinstance(measured["false_positive_rate"], (int, float))
            and measured["false_positive_rate"] <= thresholds["false_positive_rate_max"],
        "decision_latency_below_10ms": isinstance(measured["p95_latency_ms"], (int, float))
            and measured["p95_latency_ms"] < thresholds["decision_latency_p95_ms_max_exclusive"],
        "guard_overhead_below_300ms": isinstance(measured["guard_overhead_p95_ms"], (int, float))
            and measured["guard_overhead_p95_ms"] < thresholds["guard_overhead_p95_ms_max_exclusive"],
    }
    report = {
        "status": "PASS" if all(checks.values()) else "BLOCKED",
        "classification": "synthetic CI integration smoke evidence; not production evidence",
        "thresholds": thresholds,
        "measured": measured,
        "category_breakdown": input_summary.get("by_category", {}),
        "checks": checks,
        "note": "CI smoke success only confirms adapters execute. A BLOCKED threshold report must not be represented as release approval.",
    }
    RESULTS.mkdir(parents=True, exist_ok=True)
    (RESULTS / "ci-release-metrics-summary.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print("Day 58 threshold assessment: " + report["status"])
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
