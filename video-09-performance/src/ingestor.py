"""Video 09 — Performance (async ingestor).

Rewrites the ingestor to use async `httpx` + `asyncio.gather()` so the two API
calls happen in parallel (instead of sequential blocking I/O).

Run (with profiling):
    python -m cProfile -s cumtime src/ingestor.py
"""

from __future__ import annotations

import asyncio
import json
import logging
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

from config import get_settings
from logger import setup_logging


log = logging.getLogger(__name__)


@dataclass(frozen=True)
class FetchResult:
    url: str
    status_code: int
    payload: Any


def _project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _raw_data_dir() -> Path:
    d = _project_root() / "data" / "raw"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _utc_timestamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")


def _write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2, sort_keys=True)


async def fetch_json(
    client: httpx.AsyncClient,
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout_s: float | None = None,
) -> FetchResult:
    settings = get_settings()
    resp = await client.get(
        url,
        params=params,
        headers=headers,
        timeout=timeout_s or settings.request_timeout,
    )
    try:
        resp.raise_for_status()
    except httpx.HTTPStatusError as e:
        snippet = (resp.text or "").strip().replace("\n", " ")[:500]
        raise httpx.HTTPStatusError(
            f"{e} | body_snippet={snippet!r}",
            request=e.request,
            response=e.response,
        ) from e
    try:
        payload = resp.json()
    except json.JSONDecodeError as e:
        snippet = (resp.text or "").strip().replace("\n", " ")[:500]
        raise json.JSONDecodeError(
            f"{e.msg}. Response snippet: {snippet!r}", e.doc, e.pos
        ) from e
    return FetchResult(url=url, status_code=resp.status_code, payload=payload)


async def fetch_open_meteo(client: httpx.AsyncClient) -> FetchResult:
    params = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "auto",
    }
    return await fetch_json(client, get_settings().open_meteo_url, params=params)


async def fetch_rest_countries(client: httpx.AsyncClient) -> FetchResult:
    settings = get_settings()
    return await fetch_json(
        client,
        settings.rest_countries_url,
        headers={"Authorization": f"Bearer {settings.restcountries_api_key}"},
    )


async def run_async() -> int:
    setup_logging(level=logging.INFO)

    log.info("Starting ingestion (async)")
    ts = _utc_timestamp()
    out_dir = _raw_data_dir()

    async with httpx.AsyncClient(
        headers={
            "User-Agent": "dataflow-py (video-09) - educational pipeline",
            "Accept": "application/json",
        }
    ) as client:
        try:
            weather, countries = await asyncio.gather(
                fetch_open_meteo(client),
                fetch_rest_countries(client),
            )
        except (httpx.HTTPError, json.JSONDecodeError, ValueError) as e:
            log.exception("Ingestion failed")
            print(e, file=sys.stderr)
            return 1

    weather_path = out_dir / f"open_meteo_{ts}.json"
    countries_path = out_dir / f"rest_countries_{ts}.json"
    _write_json(weather_path, weather.payload)
    _write_json(countries_path, countries.payload)

    log.info("Ingestion complete")
    log.info("Open-Meteo saved to: %s", weather_path.relative_to(_project_root()))
    log.info("REST Countries saved to: %s", countries_path.relative_to(_project_root()))
    return 0


def run() -> int:
    return asyncio.run(run_async())


if __name__ == "__main__":
    raise SystemExit(run())
