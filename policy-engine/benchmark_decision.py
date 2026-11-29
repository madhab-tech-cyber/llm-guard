"""Standalone lab decision plus fsync audit timing; excludes scanners and proxy."""

import json
import platform
import statistics
import tempfile
import time
from pathlib import Path

from policy_engine import AuditWriter, decide, load_policy


def main():
    policy = load_policy("policy-engine/examples/lab-policy.yaml")
    scores = {name: 0.0 for name in ("injection", "jailbreak_encoding", "pii", "secrets", "limits", "sanitizer")}
    durations = []
    with tempfile.TemporaryDirectory() as directory:
        audit = AuditWriter(Path(directory) / "audit.jsonl")
        for index in range(200):
            start = time.perf_counter_ns()
            result = decide(policy=policy, request_id=f"bench_{index}", stage="input",
                            verdict="clean", scores=scores, masked_available=False,
                            audit=audit)
            durations.append((time.perf_counter_ns() - start) / 1_000_000)
            if result.action != "ALLOW" or not result.audit_ok:
                raise RuntimeError("Unexpected decision")
    ordered = sorted(durations)
    print(json.dumps({"platform": platform.system(), "iterations": len(ordered),
                      "mean_ms": round(statistics.mean(ordered), 3),
                      "p95_ms": round(ordered[189], 3),
                      "max_ms": round(ordered[-1], 3)}, sort_keys=True))


if __name__ == "__main__":
    main()
