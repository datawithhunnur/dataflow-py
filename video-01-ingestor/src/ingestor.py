"""Video 01 — Ingestor.

Fetches raw JSON from two public REST APIs:
- Open-Meteo forecast: https://api.open-meteo.com/v1/forecast
- REST Countries: https://api.restcountries.com/countries/v5/all

Focus in this video:
- Use requests.Session() for connection reuse
- Handle timeouts and HTTP errors
- Retry transient failures with tenacity
- Save raw JSON to disk under data/raw/

Run:
    python src/ingestor.py
"""

from __future__ import annotations

import json
import os
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
from requests import Response
from tenacity import (
    RetryError,
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)


OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"
# REST Countries migrated to an authenticated v5 API under a new hostname.
# Docs: https://restcountries.com/docs
REST_COUNTRIES_URL = "https://api.restcountries.com/countries/v5/all"


@dataclass(frozen=True)
class FetchResult:
    """Container for a fetched JSON payload and metadata."""

    url: str
    status_code: int
    payload: Any


def _project_root() -> Path:
    # video-01-ingestor/src/ingestor.py -> video-01-ingestor/
    return Path(__file__).resolve().parents[1]


def _raw_data_dir() -> Path:
    d = _project_root() / "data" / "raw"
    d.mkdir(parents=True, exist_ok=True)
    return d


def _utc_timestamp() -> str:
    # Example: 2026-06-16T09-05-00Z (safe for filenames)
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")


def _write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2, sort_keys=True)


def _raise_for_bad_status(resp: Response) -> None:
    try:
        resp.raise_for_status()
    except requests.HTTPError as e:
        # Attach a small response body snippet to speed up debugging.
        snippet = (resp.text or "").strip().replace("\n", " ")[:500]
        raise requests.HTTPError(f"{e} | body_snippet={snippet!r}") from e


@retry(
    reraise=True,
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=8),
    retry=retry_if_exception_type(
        (requests.Timeout, requests.ConnectionError, requests.HTTPError)
    ),
)
def fetch_json(
    session: requests.Session,
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    timeout_s: float = 30.0,
) -> FetchResult:
    """Fetch JSON with retries for transient failures."""
    resp = session.get(url, params=params, headers=headers, timeout=timeout_s)
    _raise_for_bad_status(resp)
    try:
        payload = resp.json()
    except json.JSONDecodeError as e:
        snippet = (resp.text or "").strip().replace("\n", " ")[:500]
        raise json.JSONDecodeError(
            f"{e.msg}. Response snippet: {snippet!r}", e.doc, e.pos
        ) from e
    return FetchResult(url=url, status_code=resp.status_code, payload=payload)


def fetch_open_meteo(session: requests.Session) -> FetchResult:
    """Fetch forecast data for a single location (Bengaluru by default)."""
    params = {
        # Bengaluru, India (example location for the series)
        "latitude": 12.9716,
        "longitude": 77.5946,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m",
        "timezone": "auto",
    }
    return fetch_json(session, OPEN_METEO_URL, params=params)


def fetch_rest_countries(session: requests.Session) -> FetchResult:
    """Fetch country metadata (large payload)."""
    api_key = os.getenv("RESTCOUNTRIES_API_KEY") or os.getenv("REST_COUNTRIES_API_KEY")
    if not api_key:
        raise ValueError(
            "Missing REST Countries API key. Set RESTCOUNTRIES_API_KEY in your environment."
        )
    return fetch_json(session, REST_COUNTRIES_URL, headers={"Authorization": f"Bearer {api_key}"})


def run() -> int:
    print("Starting ingestion...")
    ts = _utc_timestamp()
    out_dir = _raw_data_dir()

    with requests.Session() as session:
        session.headers.update(
            {
                "User-Agent": "dataflow-py (video-01) - educational pipeline",
                "Accept": "application/json",
            }
        )

        try:
            weather = fetch_open_meteo(session)
            countries = fetch_rest_countries(session)
        except RetryError as e:
            # Tenacity wraps the final error; show the root cause.
            print(f"Failed after retries: {e.last_attempt.exception()}", file=sys.stderr)
            return 1
        except (requests.RequestException, json.JSONDecodeError) as e:
            print(f"Ingestion failed: {e}", file=sys.stderr)
            return 1

    weather_path = out_dir / f"open_meteo_{ts}.json"
    countries_path = out_dir / f"rest_countries_{ts}.json"
    _write_json(weather_path, weather.payload)
    _write_json(countries_path, countries.payload)

    print("Ingestion complete.")
    print(f"- Open-Meteo saved to: {weather_path.relative_to(_project_root())}")
    print(f"- REST Countries saved to: {countries_path.relative_to(_project_root())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
