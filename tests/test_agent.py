import json
from datetime import datetime, timezone

import httpx
import pytest

from investigator import llm
from investigator.agent import MAX_TOOL_CALLS, investigate
from investigator.tools import InvestigationTools

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=timezone.utc)
DRAFT = {"causes": [{"rank": 1, "title": "Bad deploy",
                     "claims": [{"text": "checkout fails", "evidence_ids": ["E1"]}]}]}


def tools():
    def respond(request):
        return httpx.Response(200, json={"status": "success", "data": {"result": []}})
    return InvestigationTools(prometheus_url="http://prom", log_dir="missing",
                              transport=httpx.MockTransport(respond))


def call(name="query_metrics", **args):
    if name == "query_metrics" and not args:
        args = {"promql": "up", "start": "2026-01-01T11:50:00+00:00", "end": NOW.isoformat()}
    return {"functionCall": {"name": name, "args": args, "id": "c1"}, "thoughtSignature": "sig"}


def answer(draft=DRAFT):
    return {"role": "model", "parts": [{"text": "private", "thought": True}, {"text": json.dumps(draft)}]}


class Fake:
    def __init__(self, *turns):
        self.turns, self.seen = list(turns), []

    def __call__(self, system, contents, declarations, allow_tools):
        self.seen.append((json.loads(json.dumps(contents)), allow_tools))
        return self.turns.pop(0)


def test_tool_call_then_report():
    turn = {"role": "model", "parts": [call()]}
    fake, t = Fake(turn, answer()), tools()
    result = investigate("checkout errors", t, generate=fake, now=NOW)
    assert result.failure_reason is None
    assert result.report.status.value == "completed"
    assert result.report.causes[0].claims[0].status is None
    history = fake.seen[1][0]
    assert history[1] == turn  # thought signature returned unchanged
    response = history[2]["parts"][0]["functionResponse"]
    assert response["id"] == "c1" and response["response"]["evidence_id"] == "E1"


def test_tool_limit_then_answer_without_tools():
    turn = {"role": "model", "parts": [call()] * 5}
    fake, t = Fake(turn, turn, answer()), tools()
    result = investigate("a", t, generate=fake, now=NOW)
    assert result.failure_reason is None
    assert len(t.store.all()) == MAX_TOOL_CALLS
    assert [allow for _, allow in fake.seen] == [True, True, False]
    parts = fake.seen[2][0][-1]["parts"]
    assert sum("functionResponse" in part for part in parts) == 5  # every call gets a response


def test_model_that_never_stops_fails():
    turn = {"role": "model", "parts": [call()]}
    result = investigate("a", tools(), generate=Fake(*[turn] * 9), now=NOW)
    assert result.report.status.value == "failed"


def test_bad_tool_calls_do_not_crash():
    turn = {"role": "model", "parts": [call("delete_everything"), call("search_logs", nope=1)]}
    fake = Fake(turn, answer({"causes": []}))
    result = investigate("a", tools(), generate=fake, now=NOW)
    assert result.failure_reason is None
    errors = [p["functionResponse"]["response"]["error"] for p in fake.seen[1][0][-1]["parts"]]
    assert "unknown tool" in errors[0] and "wrong arguments" in errors[1]


@pytest.mark.parametrize("content", [{"parts": [{"text": "I think it broke"}]}, {}])
def test_unreadable_answer_fails(content):
    fake = Fake(content, content)
    result = investigate("a", tools(), generate=fake, now=NOW)
    assert result.report.status.value == "failed" and result.failure_reason
    assert len(fake.seen) == 2 and result.bad_answer is not None


def test_bad_format_is_corrected_once():
    wrong = {"role": "model", "parts": [{"text": "I think it broke"}]}
    fake = Fake(wrong, answer())
    result = investigate("a", tools(), generate=fake, now=NOW)
    assert result.failure_reason is None and result.report.causes
    assert result.bad_answer == "I think it broke"
    history, allow_tools = fake.seen[1]
    assert history[-2] == wrong and "required format" in history[-1]["parts"][0]["text"]
    assert allow_tools is False


def test_api_error_fails():
    def broken(*args):
        raise llm.LLMError("Gemini returned HTTP 429")
    result = investigate("a", tools(), generate=broken, now=NOW)
    assert result.report.status.value == "failed" and "429" in result.failure_reason


@pytest.mark.parametrize("alert,minutes", [(" ", 15), ("a", 0), ("a", 61)])
def test_bad_input_is_rejected(alert, minutes):
    with pytest.raises(ValueError):
        investigate(alert, tools(), minutes, generate=Fake(), now=NOW)


def test_final_turn_withdraws_the_tools():
    turn = {"role": "model", "parts": [call()] * MAX_TOOL_CALLS}
    seen = []
    turns = [turn, answer()]

    def fake(system, contents, declarations, allow_tools):
        seen.append((list(declarations), contents[-1]["parts"][-1]))
        return turns.pop(0)

    assert investigate("a", tools(), generate=fake, now=NOW).failure_reason is None
    assert seen[1][0] == [] and "No tool calls remain" in seen[1][1]["text"]
