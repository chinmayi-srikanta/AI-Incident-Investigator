import pytest

from investigator.evidence import EvidenceStore
from investigator.parsing import parse_draft
from investigator.report import Report, to_markdown
from investigator.verifier import verify


def metrics(values):
    return {"status": "success", "data": {"result": [{"metric": {}, "values": values}] if values else []}}


def store():
    s = EvidenceStore()
    s.add("query_metrics", {}, metrics([[1, "0"]]))               # E1: a zero is data
    s.add("search_logs", {}, {"matches": [{"line": 1}]})          # E2
    s.add("query_metrics", {}, metrics([]))                       # E3: no series
    s.add("query_metrics", {}, metrics([[1, "NaN"]]))             # E4: no usable value
    s.add("search_logs", {}, {"matches": []})                     # E5
    s.add("query_metrics", {}, None, "ReadTimeout: too slow")     # E6
    return s


def report(ids):
    return Report(alert="a", status="completed", causes=[
        {"rank": 1, "title": "t", "claims": [{"text": "c", "evidence_ids": ids}]}])


def check(ids):
    return verify(report(ids), store()).causes[0].claims[0]


@pytest.mark.parametrize("ids", [["E1"], ["E2"], ["E1", "E2"]])
def test_real_evidence_is_supported(ids):
    claim = check(ids)
    assert claim.status.value == "supported" and claim.rejection_reason is None


@pytest.mark.parametrize("ids,reason", [
    ([], "no evidence cited"),
    (["E99"], "E99 does not exist"),
    (["E3"], "E3 returned no data"),
    (["E4"], "E4 returned no data"),
    (["E5"], "E5 returned no data"),
    (["E6"], "E6 is a failed tool call"),
    (["E1", "E99"], "E99 does not exist"),
])
def test_bad_citations_are_rejected(ids, reason):
    claim = check(ids)
    assert claim.status.value == "rejected" and claim.rejection_reason == reason


def test_original_is_unchanged_and_reason_is_shown():
    original = report(["E99"])
    checked = verify(original, store())
    assert original.causes[0].claims[0].status is None
    assert "rejected: E99 does not exist" in to_markdown(checked)


def test_model_cannot_set_its_own_reason_or_status():
    text = ('{"causes":[{"rank":1,"title":"t","claims":[{"text":"c","evidence_ids":[],'
            '"status":"supported","rejection_reason":"x"}]}]}')
    claim = parse_draft("a", text).causes[0].claims[0]
    assert claim.status is None and claim.rejection_reason is None
