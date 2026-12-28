"""Verify that CI produced genuine live-adapter synthetic evaluation artifacts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"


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
        print(f"{task}: PASS — {summary['total']} live synthetic cases, "
              f"{summary.get('unmapped', 0)} unmapped, 0 errors ({folder.name})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
