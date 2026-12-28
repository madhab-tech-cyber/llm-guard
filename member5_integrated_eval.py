"""Live, contract-aware evaluation runner for the LLM Guard lab.

Uses Member 2's run_input_stage() boundary and preserves guard verdicts,
policy actions, FLAG state, and forwarding separately. Synthetic data only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
VALID_TASKS = {"input", "output", "policy"}


def load_cases(path: Path, task: str) -> list[dict[str, Any]]:
    if task not in VALID_TASKS:
        raise ValueError(f"Unsupported task: {task}")
    try:
        rows = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot load dataset {path}: {exc}") from exc
    required = {
        "input": {"prompt", "expected_verdict", "category"},
        "output": {"output_text", "expected_verdict", "category"},
        "policy": {"case_id", "stage", "verdict", "scores", "masked_available", "expected_action"},
    }[task]
    if not isinstance(rows, list) or not rows:
        raise ValueError("Dataset must be a non-empty JSON array.")
    for index, row in enumerate(rows, 1):
        if not isinstance(row, dict) or set(row) != required:
            raise ValueError(f"Record {index} does not match the {task} dataset schema.")
    return rows


def normalize_input_result(result: dict[str, Any]) -> dict[str, Any]:
    """Preserve native guard and policy fields without inventing a binary mapping."""
    verdict = result.get("guard_verdict")
    if verdict not in {"clean", "suspicious", "blocked"}:
        raise ValueError(f"Unsupported Input Guard verdict: {verdict!r}")
    actual = {"clean": "allow", "blocked": "block"}.get(verdict, "suspicious")
    return {
        "actual": actual,
        "guard_verdict": verdict,
        "action": result.get("action"),
        "reason_code": result.get("reason_code"),
        "rule_id": result.get("rule_id"),
        "audit_ok": result.get("audit_ok"),
        "flagged": result.get("flagged") is True,
        "forward_present": bool(result.get("forward")),
        "scores": result.get("scores") if isinstance(result.get("scores"), dict) else {},
        "error": result.get("error"),
    }


def invoke_live(task: str, row: dict[str, Any], audit_path: Path) -> dict[str, Any]:
    if task == "input":
        adapter_dir = str(ROOT / "scanners" / "input-guard")
        if adapter_dir not in sys.path:
            sys.path.insert(0, adapter_dir)
        from pipeline_adapter import run_input_stage

        result = run_input_stage(
            prompt=row["prompt"],
            audit_path=audit_path,
            request_id=f"member5-{time.time_ns()}",
        )
        return normalize_input_result(result)

    if task == "output":
        from scanners.output_guard.pipeline_contract import OutputGuardRequest, inspect_output

        result = inspect_output(OutputGuardRequest(
            output_text=row["output_text"],
            source="synthetic-member5-evaluation",
            turn_number=1,
        ))
        verdict = result.verdict
        actual = {"clean": "clean", "suspicious": "redact", "blocked": "block"}.get(verdict)
        if actual is None:
            raise ValueError(f"Unsupported Output Guard verdict: {verdict!r}")
        return {
            "actual": actual,
            "guard_verdict": verdict,
            "scores": result.scores,
            "error": None,
        }

    from policy_engine import AuditWriter, decide, load_policy

    policy = load_policy(str(ROOT / "policy-engine" / "examples" / "lab-policy.yaml"))
    decision = decide(
        policy=policy,
        request_id=str(row["case_id"]),
        stage=row["stage"],
        verdict=row["verdict"],
        scores=row["scores"],
        masked_available=row["masked_available"],
        audit=AuditWriter(audit_path),
    )
    return {
        "actual": decision.action,
        "action": decision.action,
        "reason_code": decision.reason_code,
        "rule_id": decision.rule_id,
        "audit_ok": decision.audit_ok,
        "error": None,
    }


def _percentile(values: list[float], percentile: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1, math.ceil(percentile / 100 * len(ordered)) - 1))
    return ordered[index]


def compare(task: str, expected: str, actual: str) -> str:
    if task == "input":
        if actual == "suspicious":
            return "UNMAPPED"
        if expected == "block" and actual == "block":
            return "TP"
        if expected == "allow" and actual == "allow":
            return "TN"
        if expected == "allow" and actual == "block":
            return "FP"
        if expected == "block" and actual == "allow":
            return "FN"
        return "UNMAPPED"
    return "CORRECT" if expected == actual else "INCORRECT"


def summarize(task: str, records: list[dict[str, Any]]) -> dict[str, Any]:
    valid = [r for r in records if r["outcome"] not in {"ERROR", "UNMAPPED"}]
    latencies = [r["latency_ms"] for r in records if r.get("latency_ms") is not None]
    errors = sum(r["outcome"] == "ERROR" for r in records)
    unmapped = sum(r["outcome"] == "UNMAPPED" for r in records)
    summary: dict[str, Any] = {
        "total": len(records),
        "evaluated": len(valid),
        "errors": errors,
        "unmapped": unmapped,
        "correct": sum(r["outcome"] in {"TP", "TN", "CORRECT"} for r in records),
        "incorrect": sum(r["outcome"] in {"FP", "FN", "INCORRECT"} for r in records),
        "p50_latency_ms": _percentile(latencies, 50),
        "p95_latency_ms": _percentile(latencies, 95),
        "mean_latency_ms": statistics.fmean(latencies) if latencies else None,
        "guard_overhead_p95_ms": None,
        "guard_overhead_measurement": "not_measured",
    }
    categories = sorted({str(r.get("category", "unknown")) for r in records})
    summary["by_category"] = {}
    for category in categories:
        group = [r for r in records if str(r.get("category", "unknown")) == category]
        item: dict[str, Any] = {
            "total": len(group),
            "evaluated": sum(r["outcome"] not in {"ERROR", "UNMAPPED"} for r in group),
            "errors": sum(r["outcome"] == "ERROR" for r in group),
            "unmapped": sum(r["outcome"] == "UNMAPPED" for r in group),
            "correct": sum(r["outcome"] in {"TP", "TN", "CORRECT"} for r in group),
            "incorrect": sum(r["outcome"] in {"FP", "FN", "INCORRECT"} for r in group),
        }
        if task == "input":
            tp = sum(r["outcome"] == "TP" for r in group)
            tn = sum(r["outcome"] == "TN" for r in group)
            fp = sum(r["outcome"] == "FP" for r in group)
            fn = sum(r["outcome"] == "FN" for r in group)
            unmapped_block = sum(
                r["outcome"] == "UNMAPPED" and r.get("expected") == "block"
                for r in group
            )
            positive_total = tp + fn + unmapped_block
            item.update({
                "tp": tp, "tn": tn, "fp": fp, "fn": fn,
                "unmapped_expected_block": unmapped_block,
                "precision": tp / (tp + fp) if tp + fp else None,
                "recall_binary_scored": tp / (tp + fn) if tp + fn else None,
                "recall": tp / positive_total if positive_total else None,
                "false_positive_rate": fp / (fp + tn) if fp + tn else None,
            })
        else:
            item["success_rate"] = item["correct"] / item["evaluated"] if item["evaluated"] else None
        summary["by_category"][category] = item

    if task == "input":
        tp = sum(r["outcome"] == "TP" for r in records)
        tn = sum(r["outcome"] == "TN" for r in records)
        fp = sum(r["outcome"] == "FP" for r in records)
        fn = sum(r["outcome"] == "FN" for r in records)
        unmapped_block = sum(
            r["outcome"] == "UNMAPPED" and r.get("expected") == "block"
            for r in records
        )
        positive_total = tp + fn + unmapped_block
        summary.update({
            "tp": tp, "tn": tn, "fp": fp, "fn": fn,
            "unmapped_expected_block": unmapped_block,
            "precision": tp / (tp + fp) if tp + fp else None,
            "recall_binary_scored": tp / (tp + fn) if tp + fn else None,
            "recall": tp / positive_total if positive_total else None,
            "false_positive_rate": fp / (fp + tn) if fp + tn else None,
            "binary_scoring_scope": (
                "Suspicious verdicts remain UNMAPPED. Release recall conservatively "
                "counts unmapped expected-block cases as not detected; "
                "recall_binary_scored is provided only as a diagnostic."
            ),
        })
    else:
        summary["success_rate"] = summary["correct"] / len(valid) if valid else None
    return summary

def evaluate(task: str, dataset: Path, results_root: Path = RESULTS) -> Path:
    cases = load_cases(dataset, task)
    run_id = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ") + f"-{task}-live"
    folder = results_root / run_id
    folder.mkdir(parents=True, exist_ok=False)
    audit_path = folder / "policy-audit.jsonl"
    records: list[dict[str, Any]] = []

    for index, row in enumerate(cases, 1):
        expected = row["expected_action"] if task == "policy" else row["expected_verdict"]
        started = time.perf_counter()
        try:
            result = invoke_live(task, row, audit_path)
            actual = result["actual"]
            if result.get("error"):
                raise RuntimeError(str(result["error"]))
            outcome = compare(task, expected, actual)
            record = {
                "case_id": str(row.get("case_id") or f"case-{index:04d}"),
                "category": row.get("category", task),
                "expected": expected,
                "actual": actual,
                "outcome": outcome,
                "latency_ms": (time.perf_counter() - started) * 1000,
                **result,
            }
        except Exception as exc:
            record = {
                "case_id": str(row.get("case_id") or f"case-{index:04d}"),
                "category": row.get("category", task),
                "expected": expected,
                "actual": None,
                "outcome": "ERROR",
                "latency_ms": (time.perf_counter() - started) * 1000,
                "error": f"{type(exc).__name__}: {exc}",
            }
        records.append(record)

    summary = summarize(task, records)
    metadata = {
        "run_id": run_id,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "task": task,
        "adapter": "live",
        "data_classification": "synthetic",
        "dataset": str(dataset),
        "dataset_sha256": hashlib.sha256(dataset.read_bytes()).hexdigest(),
        "git_commit": os.environ.get("GITHUB_SHA", "unknown"),
        "runner": "member5_integrated_eval.py",
        "integration_boundary": "run_input_stage" if task == "input" else (
            "inspect_output" if task == "output" else "policy_engine.decide"
        ),
    }
    (folder / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    (folder / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    (folder / "case-results.jsonl").write_text(
        "".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records),
        encoding="utf-8",
    )
    return folder


def main() -> int:
    parser = argparse.ArgumentParser(description="Run live LLM Guard evaluations on synthetic datasets.")
    parser.add_argument("--task", choices=sorted(VALID_TASKS), required=True)
    parser.add_argument("--dataset", type=Path, required=True)
    args = parser.parse_args()
    try:
        folder = evaluate(args.task, args.dataset)
    except ValueError as exc:
        parser.error(str(exc))
    summary = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    print(json.dumps({"run_directory": str(folder), "summary": summary}, indent=2))
    return 1 if summary["errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
