"""Simple verifier: a claim must cite evidence that exists and contains data.

"supported" does NOT mean the evidence proves the sentence. Only the citations
are checked.
"""
from __future__ import annotations

import math

from .evidence import Evidence, EvidenceStore
from .report import Claim, ClaimStatus, Report


def _has_data(record: Evidence) -> bool:
    if record.tool == "search_logs":
        return bool(record.result["matches"])
    if record.tool == "latency_summary":
        return bool(record.result["latency_by_path"])
    if record.tool == "recent_deploys":
        return bool(record.result["version_at_start"] or record.result["deploys"])
    if record.tool == "service_deps":
        return bool(record.result["dependencies"])
    if record.tool == "query_metrics":
        return any(math.isfinite(float(value))
                   for series in record.result["data"]["result"]
                   for _, value in series["values"])
    return False


def _problem(claim: Claim, store: EvidenceStore) -> str | None:
    if not claim.evidence_ids:
        return "no evidence cited"
    for evidence_id in claim.evidence_ids:
        record = store.get(evidence_id)
        if record is None:
            return f"{evidence_id} does not exist"
        if record.error:
            return f"{evidence_id} is a failed tool call"
        if not _has_data(record):
            return f"{evidence_id} returned no data"
    return None


def verify(report: Report, store: EvidenceStore) -> Report:
    """Return a copy of the report with every claim marked. Nothing is removed."""
    checked = report.model_copy(deep=True)
    for cause in checked.causes:
        for claim in cause.claims:
            claim.rejection_reason = _problem(claim, store)
            claim.status = ClaimStatus.REJECTED if claim.rejection_reason else ClaimStatus.SUPPORTED
    return checked
