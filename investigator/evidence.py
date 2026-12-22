"""In-memory record of every tool call, addressed by evidence ID."""
from __future__ import annotations

import copy
import threading
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True)
class Evidence:
    id: str
    tool: str
    input: dict
    ts: str
    result: Any
    error: str | None = None


class EvidenceStore:
    """IDs are E1, E2, ... and unique within one store. Lost on restart."""

    def __init__(self) -> None:
        self._records: dict[str, Evidence] = {}
        self._lock = threading.Lock()

    def add(self, tool: str, input: dict, result: Any, error: str | None = None) -> str:
        with self._lock:
            evidence_id = f"E{len(self._records) + 1}"
            self._records[evidence_id] = Evidence(
                id=evidence_id,
                tool=tool,
                input=copy.deepcopy(input),
                ts=datetime.now(timezone.utc).isoformat(),
                result=copy.deepcopy(result),
                error=error,
            )
        return evidence_id

    def get(self, evidence_id: str) -> Evidence | None:
        """Return a copy, so callers cannot change what was recorded."""
        return copy.deepcopy(self._records.get(evidence_id))

    def all(self) -> list[Evidence]:
        with self._lock:
            return copy.deepcopy(list(self._records.values()))
