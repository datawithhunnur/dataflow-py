from __future__ import annotations

import asyncio
import json

import httpx
import pytest

import ingestor
from config import get_settings


class DummyResponse:
    def __init__(self, *, status_code: int = 200, json_payload=None, text: str = ""):
        self.status_code = status_code
        self._json_payload = json_payload
        self.text = text

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            request = httpx.Request("GET", "https://example.com")
            response = httpx.Response(self.status_code, request=request, text=self.text)
            raise httpx.HTTPStatusError("error", request=request, response=response)

    def json(self):
        if isinstance(self._json_payload, Exception):
            raise self._json_payload
        return self._json_payload


def test_get_settings_loads_api_key_from_env() -> None:
    settings = get_settings()
    assert settings.restcountries_api_key == "test-key"


def test_fetch_json_raises_on_http_error(mocker) -> None:
    async def _run() -> None:
        async with httpx.AsyncClient() as client:
            mocker.patch.object(
                client,
                "get",
                return_value=DummyResponse(status_code=500, json_payload={"x": 1}, text="boom"),
            )
            with pytest.raises(httpx.HTTPStatusError):
                await ingestor.fetch_json(client, "https://example.com")

    asyncio.run(_run())


def test_fetch_json_raises_on_json_decode_error(mocker) -> None:
    async def _run() -> None:
        async with httpx.AsyncClient() as client:
            decode_err = json.JSONDecodeError("bad", doc="{", pos=1)
            mocker.patch.object(
                client,
                "get",
                return_value=DummyResponse(status_code=200, json_payload=decode_err, text="{"),
            )
            with pytest.raises(json.JSONDecodeError):
                await ingestor.fetch_json(client, "https://example.com")

    asyncio.run(_run())
