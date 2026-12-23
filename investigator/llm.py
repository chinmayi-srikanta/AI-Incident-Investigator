"""Small REST client for Gemini generateContent."""
from __future__ import annotations

import time

import httpx

import config


class LLMError(RuntimeError):
    """A Gemini request could not be completed."""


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
        except Exception:
            raise LLMError("Gemini request failed") from None
        if (response.status_code == 429 or 500 <= response.status_code < 600) and attempt < 2:
            time.sleep((5, 20)[attempt])
            continue
        if not 200 <= response.status_code < 300:
            raise LLMError(f"Gemini returned HTTP {response.status_code}")
        try:
            content = response.json()["candidates"][0]["content"]
            if not isinstance(content, dict):
                raise ValueError
            return content
        except Exception:
            raise LLMError("Gemini returned an invalid response") from None
    raise LLMError("Gemini request failed")
