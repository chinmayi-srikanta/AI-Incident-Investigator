"""Small REST client for Gemini generateContent."""
from __future__ import annotations

import time

import httpx

import config


class LLMError(RuntimeError):
    """A Gemini request could not be completed."""


RETRY_DELAYS = (5, 20)
# Problems that may pass on their own. Only the type name is reported.
TEMPORARY_ERRORS = (httpx.TimeoutException, httpx.NetworkError, httpx.RemoteProtocolError)


def _error_message(response: httpx.Response) -> str:
    """Google's own explanation, on one line, with the key removed."""
    try:
        message = str(response.json()["error"]["message"])
    except Exception:
        return ""
    message = " ".join(message.replace(config.GEMINI_API_KEY, "***").split())
    return f": {message[:300]}" if message else ""


def _no_content_reason(response: httpx.Response) -> str:
    try:
        data = response.json()
        if data.get("candidates"):
            return f"finishReason={data['candidates'][0].get('finishReason')}"
        return f"blockReason={data.get('promptFeedback', {}).get('blockReason')}"
    except Exception:
        return "body was not the expected JSON"


def generate(system: str, contents: list, tools: list, allow_tools: bool) -> dict:
    if not config.GEMINI_API_KEY:
        raise LLMError("GEMINI_API_KEY is not configured")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{config.GEMINI_MODEL}:generateContent"
    body = {"systemInstruction": {"parts": [{"text": system}]}, "contents": contents}
    if tools:
        body["tools"] = [{"functionDeclarations": tools}]
        body["toolConfig"] = {"functionCallingConfig": {"mode": "AUTO" if allow_tools else "NONE"}}

    for attempt in range(3):
        try:
            response = httpx.post(url, json=body, headers={"x-goog-api-key": config.GEMINI_API_KEY}, timeout=60.0)
        except TEMPORARY_ERRORS as exc:
            if attempt < 2:
                time.sleep(RETRY_DELAYS[attempt])
                continue
            raise LLMError(f"Gemini request failed: {type(exc).__name__} after 3 attempts") from None
        except Exception as exc:
            raise LLMError(f"Gemini request failed: {type(exc).__name__}") from None
        if (response.status_code == 429 or 500 <= response.status_code < 600) and attempt < 2:
            time.sleep(RETRY_DELAYS[attempt])
            continue
        if not 200 <= response.status_code < 300:
            raise LLMError(f"Gemini returned HTTP {response.status_code}{_error_message(response)}")
        try:
            content = response.json()["candidates"][0]["content"]
            if not isinstance(content, dict):
                raise ValueError
            return content
        except Exception:
            raise LLMError(f"Gemini returned an invalid response: {_no_content_reason(response)}") from None
    raise LLMError("Gemini request failed")
