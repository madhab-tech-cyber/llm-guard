"""Bounded read-only lookup of minimized local audit rows."""

from __future__ import annotations

import json
import os
import stat
from pathlib import Path
from typing import Any

from .audit import DECISIONS, SAFE_ID, SAFE_VERSION

_FIELDS = {"time_utc", "request_id", "stage", "decision", "policy_version",
           "policy_id", "reason_code", "rule_id"}


class AuditQueryError(RuntimeError):
    """The audit file is unavailable or violates the expected local schema."""


def query_audit(path: str | Path, request_id: str, *, max_bytes: int = 1024 * 1024,
                max_rows: int = 1000) -> list[dict[str, Any]]:
    if not isinstance(request_id, str) or not SAFE_ID.fullmatch(request_id):
        raise AuditQueryError("Invalid request ID")
    if type(max_bytes) is not int or not 1 <= max_bytes <= 16 * 1024 * 1024:
        raise AuditQueryError("Invalid byte limit")
    if type(max_rows) is not int or not 1 <= max_rows <= 10000:
        raise AuditQueryError("Invalid row limit")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(Path(path), flags)
        try:
            info = os.fstat(fd)
            if not stat.S_ISREG(info.st_mode) or info.st_size > max_bytes:
                raise AuditQueryError("Audit file exceeds query bounds")
            with os.fdopen(fd, "rb", closefd=False) as stream:
                raw = stream.read(max_bytes + 1)
        finally:
            os.close(fd)
    except OSError as exc:
        raise AuditQueryError("Audit read unavailable") from exc
    if len(raw) > max_bytes:
        raise AuditQueryError("Audit file exceeds query bounds")
    lines = raw.splitlines()
    if len(lines) > max_rows:
        raise AuditQueryError("Audit row limit exceeded")
    found = []
    for line in lines:
        try:
            row = json.loads(line)
        except (json.JSONDecodeError, UnicodeError) as exc:
            raise AuditQueryError("Invalid audit row") from exc
        if (not isinstance(row, dict) or set(row) != _FIELDS
                or not isinstance(row["time_utc"], str) or len(row["time_utc"]) > 40
                or any(not isinstance(row[key], str) or not SAFE_ID.fullmatch(row[key])
                       for key in ("request_id", "policy_id", "reason_code"))
                or not isinstance(row["policy_version"], str)
                or not SAFE_VERSION.fullmatch(row["policy_version"])
                or not isinstance(row["stage"], str) or row["stage"] not in ("input", "output")
                or not isinstance(row["decision"], str) or row["decision"] not in DECISIONS
                or (row["rule_id"] is not None and
                    (not isinstance(row["rule_id"], str) or not SAFE_ID.fullmatch(row["rule_id"])))):
            raise AuditQueryError("Invalid audit row")
        if row["request_id"] == request_id:
            found.append(row)
    return found
