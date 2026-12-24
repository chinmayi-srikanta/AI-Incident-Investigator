"""RCA draft format: ranked causes whose claims point to evidence IDs.

This module only defines the shape. It does not check that evidence IDs exist
or reject claims without evidence; that is the verifier's job.
"""
from __future__ import annotations

from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ClaimStatus(str, Enum):
    SUPPORTED = "supported"
    REJECTED = "rejected"


class InvestigationStatus(str, Enum):
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Category(str, Enum):
    BAD_DEPLOY = "bad_deploy"
    SLOW_QUERY = "slow_query"
    CONNECTION_POOL_EXHAUSTION = "connection_pool_exhaustion"
    DEPENDENCY_TIMEOUT = "dependency_timeout"
    OTHER = "other"


class _Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Claim(_Strict):
    text: str = Field(min_length=1)
    evidence_ids: list[str] = Field(default_factory=list)
    status: ClaimStatus | None = None  # None until the verifier has checked it
    rejection_reason: str | None = None  # set by the verifier only


class Cause(_Strict):
    rank: int = Field(ge=1)
    title: str = Field(min_length=1)
    category: Category = Category.OTHER
    claims: list[Claim] = Field(min_length=1)


class Report(_Strict):
    alert: str = Field(min_length=1)
    status: InvestigationStatus
    causes: list[Cause] = Field(default_factory=list)

    @field_validator("causes")
    @classmethod
    def _ranked(cls, causes: list[Cause]) -> list[Cause]:
        ordered = sorted(causes, key=lambda cause: cause.rank)
        if [cause.rank for cause in ordered] != list(range(1, len(ordered) + 1)):
            raise ValueError("cause ranks must be 1, 2, 3, ... with no repeats or gaps")
        return ordered


def _one_line(text: str) -> str:
    """Keep model-written text from breaking the Markdown layout."""
    return " ".join(text.split())


def to_markdown(report: Report) -> str:
    lines = [
        "# Root cause analysis draft",
        "",
        f"**Alert:** {_one_line(report.alert)}",
        f"**Investigation status:** {report.status.value}",
    ]
    if not report.causes:
        lines += ["", "No causes listed."]
    for cause in report.causes:
        lines += ["", f"## {cause.rank}. {_one_line(cause.title)}", "",
                  f"Category: {cause.category.value}", ""]
        for claim in cause.claims:
            evidence = ", ".join(claim.evidence_ids) or "no evidence cited"
            status = claim.status.value if claim.status else "not verified"
            if claim.rejection_reason:
                status += f": {claim.rejection_reason}"
            lines.append(f"- {_one_line(claim.text)} (evidence: {evidence}; {status})")
    return "\n".join(lines) + "\n"
