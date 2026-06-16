from __future__ import annotations

import json

import pytest
import requests

import ingestor


class DummyResponse:
    def __init__(self, *, status_code: int = 200, json_payload=None, text: str = ""):
        self.status_code = status_code
        self._json_payload = json_payload
        self.text = text

    def raise_for_status(self) -> None:
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} error")

    def json(self):
        if isinstance(self._json_payload, Exception):
            raise self._json_payload
        return self._json_payload


def test_fetch_rest_countries_requires_api_key() -> None:
    with requests.Session() as session:
        with pytest.raises(ValueError, match="REST Countries API key"):
            ingestor.fetch_rest_countries(session)


def test_fetch_json_raises_on_http_error(mocker) -> None:
    session = requests.Session()
    mocker.patch.object(
        session,
        "get",
        return_value=DummyResponse(status_code=500, json_payload={"x": 1}, text="boom"),
    )
    with pytest.raises(requests.HTTPError):
        ingestor.fetch_json(session, "https://example.com")


def test_fetch_json_raises_on_json_decode_error(mocker) -> None:
    session = requests.Session()
    decode_err = json.JSONDecodeError("bad", doc="{", pos=1)
    mocker.patch.object(
        session, "get", return_value=DummyResponse(status_code=200, json_payload=decode_err, text="{")
    )
    with pytest.raises(json.JSONDecodeError):
        ingestor.fetch_json(session, "https://example.com")
