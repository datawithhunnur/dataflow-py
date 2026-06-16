"""Video 03 — Transformer (with logging in Video 05).

Transforms validated API responses into clean pandas DataFrames.

Run:
    python src/transformer.py
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd
import requests

from ingestor import fetch_open_meteo, fetch_rest_countries
from logger import setup_logging
from validator import (
    OpenMeteoResponse,
    RestCountry,
    validate_open_meteo,
    validate_rest_countries,
)


log = logging.getLogger(__name__)


@dataclass(frozen=True)
class TransformedData:
    weather_hourly: pd.DataFrame
    countries: pd.DataFrame


def _project_root() -> Path:
    return Path(__file__).resolve().parents[1]


def _find_latest_json(prefix: str) -> Path | None:
    raw_dir = _project_root() / "data" / "raw"
    if not raw_dir.exists():
        return None
    matches = sorted(raw_dir.glob(f"{prefix}_*.json"))
    return matches[-1] if matches else None


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def _parse_hour(ts: str) -> datetime:
    return datetime.fromisoformat(ts)


def transform_open_meteo(weather: OpenMeteoResponse) -> pd.DataFrame:
    hourly = weather.hourly
    rows = []
    for i, t in enumerate(hourly.time):
        rows.append(
            {
                "latitude": weather.latitude,
                "longitude": weather.longitude,
                "timezone": weather.timezone,
                "hour": _parse_hour(t),
                "temperature_c": hourly.temperature_2m[i],
                "humidity_percent": hourly.relative_humidity_2m[i],
                "precipitation_mm": hourly.precipitation[i],
                "wind_speed_kmh": hourly.wind_speed_10m[i],
            }
        )

    df = pd.DataFrame(rows)
    df = df.drop_duplicates(subset=["latitude", "longitude", "timezone", "hour"]).reset_index(
        drop=True
    )
    return df


def transform_rest_countries(countries: list[RestCountry]) -> pd.DataFrame:
    rows: list[dict[str, Any]] = []
    for c in countries:
        rows.append(
            {
                "cca2": c.cca2,
                "name_common": c.name.common,
                "region": c.region,
                "population": c.population,
            }
        )

    df = pd.DataFrame(rows)
    if "cca2" in df.columns:
        df = df.drop_duplicates(subset=["cca2"], keep="first")
    return df.reset_index(drop=True)


def run() -> int:
    setup_logging(level=logging.INFO)

    latest_weather = _find_latest_json("open_meteo")
    latest_countries = _find_latest_json("rest_countries")

    if latest_weather and latest_countries:
        log.info("Loading latest raw JSON from data/raw/")
        weather_raw = _load_json(latest_weather)
        countries_raw = _load_json(latest_countries)
    else:
        log.info("Fetching raw data")
        with requests.Session() as session:
            weather_raw = fetch_open_meteo(session).payload
            countries_raw = fetch_rest_countries(session).payload

    log.info("Validating")
    weather = validate_open_meteo(weather_raw)
    try:
        countries = validate_rest_countries(countries_raw)
    except (TypeError, ValueError) as e:
        snippet = json.dumps(countries_raw, ensure_ascii=False)[:500]
        log.error("REST Countries validation failed: %s snippet=%s", e, snippet)
        return 1

    log.info("Transforming")
    weather_df = transform_open_meteo(weather)
    countries_df = transform_rest_countries(countries)

    log.info("Transformation complete weather_rows=%s countries_rows=%s", len(weather_df), len(countries_df))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
