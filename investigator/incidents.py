"""Save a run locally, and create one incident per alert on the incident platform."""
from __future__ import annotations

import json
import re
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path

import httpx

import config

from .report import InvestigationStatus, Report, to_markdown

LABEL = "[AI-generated, needs human review]"
SEVERITIES = ("LOW", "MEDIUM", "HIGH", "CRITICAL")
ALERT_ID = re.compile(r"[A-Za-z0-9_.-]{1,100}")
NOTE_LIMIT = 2000  # the platform counts UTF-16 units
TITLE_LIMIT = 200


class PlatformError(RuntimeError):
    """The incident platform did not do what was asked."""


def save_run(report: Report, records: list, failure: str | None = None,
             bad_answer: str | None = None, root: str = "reports") -> Path:
    """Keep the report and evidence, whatever happens to the platform."""
    base = Path(root) / datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S-%f")
    base.mkdir(parents=True)
    text = to_markdown(report) + (f"\nFailed: {failure}\n" if failure else "")
    (base / "report.md").write_text(text, encoding="utf-8")
    (base / "evidence.json").write_text(
        json.dumps([asdict(record) for record in records], indent=1, default=str), encoding="utf-8")
    if bad_answer is not None:
        (base / "bad_answer.txt").write_text(bad_answer, encoding="utf-8")
    return base


def skip_reason(report: Report) -> str | None:
    """Why this report should not become an incident, or None."""
    if report.status != InvestigationStatus.COMPLETED:
        return "the investigation did not complete"
    if not report.causes:
        return "no cause was found"
    if not any(claim.status and claim.status.value == "supported"
               for cause in report.causes for claim in cause.claims):
        return "no claim passed the verifier"
    return None


def _cut(text: str, units: int) -> str:
    encoded = text.encode("utf-16-le")
    if len(encoded) <= units * 2:
        return text
    return encoded[:(units - 3) * 2].decode("utf-16-le", errors="ignore") + "..."


def title_for(alert: str) -> str:
    # Built from the alert only: the platform rejects a repeat with a different title.
    return _cut(f"{LABEL} {' '.join(alert.split())}", TITLE_LIMIT)


def marker(alert_id: str) -> str:
    return f"AI-generated, needs human review. Alert ID: {alert_id} |"


def note_for(report: Report, alert_id: str) -> str:
    parts = [marker(alert_id)]
    for cause in report.causes:
        parts.append(f"CAUSE {cause.rank} ({cause.category.value}): {cause.title}")
        for claim in cause.claims:
            status = claim.status.value if claim.status else "not verified"
            evidence = ", ".join(claim.evidence_ids) or "none"
            parts.append(f"- {claim.text} [{evidence}; {status}]")
    parts.append("'supported' means the cited evidence exists, not that it proves the claim.")
    # The platform's page does not show line breaks.
    return _cut(" ".join(" ".join(part.split()) for part in parts), NOTE_LIMIT)


def _send(client: httpx.Client, method: str, path: str, **kwargs):
    try:
        response = client.request(method, path, **kwargs)
    except httpx.HTTPError as exc:
        raise PlatformError(f"cannot reach the incident platform: {type(exc).__name__}") from None
    if not 200 <= response.status_code < 300:
        try:
            data = response.json()
            detail = data.get("error", {}).get("message") or data.get("message")
        except Exception:
            detail = None
        raise PlatformError(f"{method} {path} returned HTTP {response.status_code}"
                            + (f": {detail}" if detail else ""))
    try:
        return response.status_code, response.json()
    except ValueError:
        raise PlatformError(f"{method} {path} did not return JSON") from None


def check_settings() -> None:
    if not config.ORM_EMAIL or not config.ORM_PASSWORD:
        raise PlatformError("set ORM_EMAIL and ORM_PASSWORD in .env")


def create_incident(report: Report, alert_id: str, severity: str,
                    transport: httpx.BaseTransport | None = None) -> dict:
    """Create the incident and its note. Safe to repeat for the same alert."""
    check_settings()
    if not ALERT_ID.fullmatch(alert_id):
        raise ValueError("alert ID may use letters, digits, . _ - (up to 100)")
    if severity not in SEVERITIES:
        raise ValueError(f"severity must be one of {', '.join(SEVERITIES)}")
    with httpx.Client(base_url=config.ORM_URL.rstrip("/"), timeout=10.0, transport=transport) as client:
        _, login = _send(client, "POST", "/api/auth/login",
                         json={"email": config.ORM_EMAIL, "password": config.ORM_PASSWORD})
        client.headers["Authorization"] = f"Bearer {login['token']}"
        status, incident = _send(client, "POST", "/api/incidents",
                                 json={"title": title_for(report.alert), "severity": severity},
                                 headers={"Idempotency-Key": f"alert:{alert_id}"})
        path = f"/api/incidents/{incident['id']}"
        _, detail = _send(client, "GET", path)
        has_note = any(entry.get("action") == "NOTE" and str(entry.get("details")).startswith(marker(alert_id))
                       for entry in detail.get("timeline", []))
        if not has_note:  # also repairs a run that stopped between the two calls
            _send(client, "POST", f"{path}/notes", json={"note": note_for(report, alert_id)})
    return {"id": incident["id"], "created": status == 201, "note_added": not has_note}
