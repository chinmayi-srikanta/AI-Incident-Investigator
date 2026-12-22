import pytest
from pydantic import ValidationError

from investigator.report import Report, to_markdown


def bad_deploy():
    return {
        "alert": "High /checkout error rate",
        "status": "completed",
        "causes": [{
            "rank": 1,
            "title": "Bad deploy of v1.1.0",
            "claims": [
                {"text": "/checkout returns 500", "evidence_ids": ["E1"]},
                {"text": "Column inventory_reserved is missing", "evidence_ids": ["E1", "E4"]},
            ],
        }],
    }


def test_bad_deploy_example_renders():
    text = to_markdown(Report.model_validate(bad_deploy()))
    assert "## 1. Bad deploy of v1.1.0" in text
    assert "/checkout returns 500 (evidence: E1; not verified)" in text
    assert "(evidence: E1, E4; not verified)" in text


def test_claim_without_evidence_is_accepted_and_labelled():
    data = bad_deploy()
    data["causes"][0]["claims"] = [{"text": "guess", "status": "rejected"}]
    assert "guess (evidence: no evidence cited; rejected)" in to_markdown(Report.model_validate(data))


def test_causes_are_sorted_by_rank():
    data = bad_deploy()
    data["causes"].insert(0, {"rank": 2, "title": "Other", "claims": [{"text": "x"}]})
    assert [c.rank for c in Report.model_validate(data).causes] == [1, 2]


@pytest.mark.parametrize("change", [
    lambda d: d.update(status="done"),
    lambda d: d.update(alert="  "),
    lambda d: d.update(extra="x"),
    lambda d: d["causes"][0].update(rank=2),
    lambda d: d["causes"][0].update(claims=[]),
    lambda d: d["causes"].append(dict(d["causes"][0])),
    lambda d: d["causes"][0]["claims"][0].update(status="maybe"),
    lambda d: d["causes"][0]["claims"][0].update(text=""),
])
def test_invalid_reports_are_rejected(change):
    data = bad_deploy()
    change(data)
    with pytest.raises(ValidationError):
        Report.model_validate(data)


def test_report_with_no_causes():
    report = Report(alert="a", status="failed")
    assert "No causes listed." in to_markdown(report)
