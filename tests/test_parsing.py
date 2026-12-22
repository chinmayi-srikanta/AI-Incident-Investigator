import json

import pytest

from investigator.parsing import parse_draft
from investigator.report import InvestigationStatus


def test_parse_fenced_draft_without_evidence_checks():
    draft = {"causes": [{"rank": 1, "title": "Bad deploy", "claims": [
        {"text": "Checkout failed", "evidence_ids": ["anything"], "status": "supported"},
        {"text": "Errors increased", "evidence_ids": []},
    ]}]}
    report = parse_draft("Checkout errors", "```json\n" + json.dumps(draft) + "\n```")
    assert report.status == InvestigationStatus.COMPLETED
    assert report.alert == "Checkout errors"
    assert [claim.status for claim in report.causes[0].claims] == [None, None]
    assert report.causes[0].claims[0].evidence_ids == ["anything"]


@pytest.mark.parametrize("text", ["not json", "[]", '{"causes": [], "status": "running"}',
                                  '{"causes": [{"rank": 2, "title": "x", "claims": [{"text": "x"}]}]}'])
def test_invalid_drafts_raise_value_error(text):
    with pytest.raises(ValueError):
        parse_draft("alert", text)
