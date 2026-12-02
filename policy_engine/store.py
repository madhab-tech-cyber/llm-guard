"""Atomic in-process policy replacement after strict validation."""

from __future__ import annotations

from copy import deepcopy
from pathlib import Path
from threading import Lock
from typing import Any

from .loader import load_policy


class PolicyStore:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        self._lock = Lock()
        self._policy = deepcopy(load_policy(self.path))

    def snapshot(self) -> dict[str, Any]:
        """Return an isolated copy, so callers cannot mutate the active policy."""
        with self._lock:
            return deepcopy(self._policy)

    def reload(self) -> dict[str, Any]:
        """Validate before swap; a failed reload preserves the last good policy."""
        candidate = deepcopy(load_policy(self.path))
        with self._lock:
            self._policy = candidate
            return deepcopy(candidate)
