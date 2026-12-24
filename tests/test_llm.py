from unittest.mock import Mock

import httpx
import pytest

from investigator import llm


def response(status, payload=None):
    return httpx.Response(status, json=payload or {})


def test_generate_preserves_content_and_disables_tools(monkeypatch):
    content = {"role": "model", "parts": [{"text": "hello", "thoughtSignature": "opaque"}]}
    post = Mock(return_value=response(200, {"candidates": [{"content": content}]}))
    monkeypatch.setattr(llm.config, "GEMINI_API_KEY", "test-secret")
    monkeypatch.setattr(llm.httpx, "post", post)
    assert llm.generate("system", [{"role": "user", "parts": [{"text": "hi"}]}], [{"name": "f"}], False) == content
    args = post.call_args.kwargs
    assert args["headers"] == {"x-goog-api-key": "test-secret"}
    assert args["timeout"] == 60.0
    assert args["json"]["toolConfig"]["functionCallingConfig"]["mode"] == "NONE"


def test_retries_with_requested_delays(monkeypatch):
    post = Mock(side_effect=[response(429), response(503), response(200, {"candidates": [{"content": {"parts": []}}]})])
    sleep = Mock()
    monkeypatch.setattr(llm.config, "GEMINI_API_KEY", "test-secret")
    monkeypatch.setattr(llm.httpx, "post", post)
    monkeypatch.setattr(llm.time, "sleep", sleep)
    assert llm.generate("", [], [], True) == {"parts": []}
    assert [call.args[0] for call in sleep.call_args_list] == [5, 20]
    assert post.call_count == 3


@pytest.mark.parametrize("error", [httpx.ConnectError("test-secret"), httpx.ReadTimeout("test-secret")])
def test_network_errors_do_not_expose_key(monkeypatch, error):
    monkeypatch.setattr(llm.config, "GEMINI_API_KEY", "test-secret")
    monkeypatch.setattr(llm.httpx, "post", Mock(side_effect=error))
    monkeypatch.setattr(llm.time, "sleep", Mock())
    with pytest.raises(llm.LLMError) as exc:
        llm.generate("", [], [], True)
    assert "test-secret" not in str(exc.value)


def test_invalid_response_and_exhausted_retries(monkeypatch):
    monkeypatch.setattr(llm.config, "GEMINI_API_KEY", "test-secret")
    monkeypatch.setattr(llm.time, "sleep", Mock())
    monkeypatch.setattr(llm.httpx, "post", Mock(return_value=response(503)))
    with pytest.raises(llm.LLMError, match="503"):
        llm.generate("", [], [], True)
    monkeypatch.setattr(llm.httpx, "post", Mock(return_value=response(200)))
    with pytest.raises(llm.LLMError, match="invalid response"):
        llm.generate("", [], [], True)


def test_timeout_is_retried_then_succeeds(monkeypatch):
    post = Mock(side_effect=[httpx.ReadTimeout("slow"), httpx.ConnectError("down"),
                             response(200, {"candidates": [{"content": {"parts": []}}]})])
    sleep = Mock()
    monkeypatch.setattr(llm.config, "GEMINI_API_KEY", "test-secret")
    monkeypatch.setattr(llm.httpx, "post", post)
    monkeypatch.setattr(llm.time, "sleep", sleep)
    assert llm.generate("", [], [], True) == {"parts": []}
    assert [call.args[0] for call in sleep.call_args_list] == [5, 20]


@pytest.mark.parametrize("reply,expected", [
    (response(400, {"error": {"message": "bad key test-secret"}}), "HTTP 400: bad key ***"),
    (response(200, {"candidates": [{"finishReason": "MAX_TOKENS"}]}), "finishReason=MAX_TOKENS"),
    (response(200, {"promptFeedback": {"blockReason": "SAFETY"}}), "blockReason=SAFETY"),
])
def test_failures_say_why(monkeypatch, reply, expected):
    monkeypatch.setattr(llm.config, "GEMINI_API_KEY", "test-secret")
    monkeypatch.setattr(llm.httpx, "post", Mock(return_value=reply))
    with pytest.raises(llm.LLMError) as exc:
        llm.generate("", [], [], True)
    assert expected in str(exc.value) and "test-secret" not in str(exc.value)
