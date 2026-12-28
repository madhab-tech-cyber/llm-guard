"""Day 59–60 final release gate for the synthetic LLM Guard lab demo.

This gate prepares a v0.1 tag decision; it never creates a tag or claims
production approval. All referenced evidence must be real, saved artifacts.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

SHA_RE = re.compile(r"^[0-9a-f]{40}$")
REQUIRED_OWNERS = ("member1", "member2", "member3", "member4")


def _json(path: Path) -> dict[str, Any] | None:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError):
        return None
    return value if isinstance(value, dict) else None


def _sha256(path: Path) -> str | None:
    try:
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        return digest.hexdigest()
    except OSError:
        return None


def _artifact(root: Path, relative: Any) -> Path | None:
    if not isinstance(relative, str) or not relative.strip():
        return None
    candidate = (root / relative).resolve()
    try:
        candidate.relative_to(root.resolve())
    except ValueError:
        return None
    return candidate if candidate.is_file() else None


def _check(checks: list[dict[str, str]], name: str, passed: bool, detail: str) -> None:
    checks.append({"name": name, "status": "PASS" if passed else "BLOCKED", "detail": detail})


def assess_final_release(root: Path) -> dict[str, Any]:
    """Return READY_TO_TAG only when Day 58, rehearsal, report and sign-offs pass."""
    checks: list[dict[str, str]] = []
    results = root / "results"
    day58 = _json(results / "day58-release-readiness.json")
    _check(
        checks, "day58_gate",
        bool(day58 and day58.get("status") == "PASS"),
        "Day 58 readiness artifact must explicitly have status PASS.",
    )

    rehearsal = _json(results / "final-demo-rehearsal.json")
    rehearsal_valid = bool(
        rehearsal
        and rehearsal.get("completed") is True
        and rehearsal.get("synthetic_only") is True
        and rehearsal.get("issues_reviewed") is True
        and rehearsal.get("member1_approval") == "approved"
        and isinstance(rehearsal.get("run_id"), str)
        and rehearsal.get("run_id", "").strip()
        and isinstance(rehearsal.get("duration_seconds"), int)
        and 420 <= rehearsal.get("duration_seconds", 0) <= 540
        and isinstance(rehearsal.get("commit_sha"), str)
        and SHA_RE.fullmatch(rehearsal.get("commit_sha", "")) is not None
    )
    _check(
        checks, "final_demo_rehearsal", rehearsal_valid,
        "Requires a completed synthetic-only 7–9 minute rehearsal, reviewed issues, "
        "Member 1 approval, run ID and exact 40-character commit SHA.",
    )

    report_meta = _json(results / "final-report-evidence.json")
    report_path = _artifact(root, report_meta.get("path") if report_meta else None)
    report_hash = _sha256(report_path) if report_path else None
    report_text = ""
    if report_path:
        try:
            report_text = report_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            report_text = ""
    report_valid = bool(
        report_meta and report_path and report_hash
        and report_meta.get("sha256") == report_hash
        and "[EVIDENCE REQUIRED]" not in report_text
        and "Draft / not submitted" not in report_text
    )
    _check(
        checks, "final_report",
        report_valid,
        "Requires a final report file, matching SHA-256 and no unresolved evidence placeholders.",
    )

    dataset_meta = _json(results / "demo-dataset-evidence.json")
    dataset_path = _artifact(root, dataset_meta.get("path") if dataset_meta else None)
    dataset_hash = _sha256(dataset_path) if dataset_path else None
    dataset_valid = bool(
        dataset_meta and dataset_path and dataset_hash
        and dataset_meta.get("sha256") == dataset_hash
        and dataset_meta.get("data_classification") == "synthetic"
    )
    _check(
        checks, "curated_demo_dataset",
        dataset_valid,
        "Requires an existing curated dataset, matching SHA-256 and synthetic classification.",
    )

    signoff = _json(results / "team-release-signoff.json")
    owners = signoff.get("owner_signoffs") if signoff and isinstance(signoff.get("owner_signoffs"), dict) else {}
    owners_ok = all(owners.get(owner) == "approved" for owner in REQUIRED_OWNERS)
    team_ok = bool(
        signoff
        and signoff.get("whole_team_review") == "approved"
        and signoff.get("unresolved_blockers") == []
    )
    _check(
        checks, "team_release_signoff",
        owners_ok and team_ok,
        "Requires explicit approval from Members 1–4, whole-team review approval, "
        "and an empty unresolved-blockers list.",
    )

    same_commit = bool(
        rehearsal_valid and signoff
        and signoff.get("release_candidate_commit") == rehearsal.get("commit_sha")
    )
    _check(
        checks, "release_candidate_commit_consistency",
        same_commit,
        "Team sign-off must name the exact commit used in the final demo rehearsal.",
    )

    blocked = sum(item["status"] != "PASS" for item in checks)
    return {
        "status": "READY_TO_TAG" if blocked == 0 else "BLOCKED",
        "release_tag": "v0.1",
        "release_classification": "experimental synthetic-data lab release; not production approved",
        "passed_checks": len(checks) - blocked,
        "blocked_checks": blocked,
        "checks": checks,
        "note": "READY_TO_TAG is a review gate only. Create the tag manually after team approval.",
    }


def main() -> int:
    root = Path(__file__).resolve().parent
    report = assess_final_release(root)
    output = root / "results" / "day60-release-readiness.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0 if report["status"] == "READY_TO_TAG" else 1


if __name__ == "__main__":
    raise SystemExit(main())
