"""Parse a draft into the report shape without checking evidence IDs."""
from __future__ import annotations

import json
import re

from .report import InvestigationStatus, Report


def parse_draft(alert: str, text: str) -> Report:
    if not isinstance(text, str):
        raise ValueError("draft must be JSON text")
    fenced = re.fullmatch(r"\s*```json\s*\n(.*?)\n\s*```\s*", text, re.DOTALL | re.IGNORECASE)
    try:
        draft = json.loads(fenced.group(1) if fenced else text)
        if not isinstance(draft, dict) or set(draft) != {"causes"}:
            raise ValueError("draft must contain only causes")
        if isinstance(draft["causes"], list):
            for cause in draft["causes"]:
                if isinstance(cause, dict) and isinstance(cause.get("claims"), list):
                    for claim in cause["claims"]:
                        if isinstance(claim, dict):
                            claim["status"] = None
                            claim.pop("rejection_reason", None)
        return Report(alert=alert, status=InvestigationStatus.COMPLETED, causes=draft["causes"])
    except (ValueError, TypeError) as exc:
        raise ValueError("invalid draft") from exc
