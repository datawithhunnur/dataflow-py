"""Video 03 — Transformer.

Takes validated payloads and converts them into clean tabular structures.

In this video we focus on:
- Normalising nested dicts into flat rows
- Deduplication logic
- Small pure functions for unit conversion / cleanup
- Using pandas DataFrames as a convenient table representation
- Keeping ingest/validate/transform separated

Run:
    python src/transformer.py
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd
import requests

from ingestor import fetch_open_meteo, fetch_rest_countries
from validator import (
    OpenMeteoResponse,
    RestCountry,
    validate_open_meteo,
    validate_rest_countries,
)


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
    # Open-Meteo returns ISO-like strings: "2026-06-16T00:00"
    return datetime.fromisoformat(ts)


def transform_open_meteo(weather: OpenMeteoResponse) -> pd.DataFrame:
    """Flatten the hourly block into one row per hour."""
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
    # Deduplicate by hour to make the transform idempotent.
    df = df.drop_duplicates(subset=["latitude", "longitude", "timezone", "hour"]).reset_index(
        drop=True
    )
    return df


def transform_rest_countries(countries: list[RestCountry]) -> pd.DataFrame:
    """Create a clean country dimension table."""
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
    # Basic cleanup: keep first occurrence of a cca2 code, if present.
    if "cca2" in df.columns:
        df = df.drop_duplicates(subset=["cca2"], keep="first")
    return df.reset_index(drop=True)


def run() -> int:
    latest_weather = _find_latest_json("open_meteo")
    latest_countries = _find_latest_json("rest_countries")

    if latest_weather and latest_countries:
        print("Loading latest raw JSON from data/raw/ ...")
        weather_raw = _load_json(latest_weather)
        countries_raw = _load_json(latest_countries)
    else:
        print("Fetching raw data...")
        with requests.Session() as session:
            weather_raw = fetch_open_meteo(session).payload
            countries_raw = fetch_rest_countries(session).payload

    print("Validating...")
    weather = validate_open_meteo(weather_raw)
    try:
        countries = validate_rest_countries(countries_raw)
    except (TypeError, ValueError) as e:
        snippet = json.dumps(countries_raw, ensure_ascii=False)[:500]
        print(f"REST Countries validation failed: {e}\nSnippet={snippet}")
        return 1

    print("Transforming...")
    weather_df = transform_open_meteo(weather)
    countries_df = transform_rest_countries(countries)

    print("Transformation complete.")
    print(f"- weather_hourly rows={len(weather_df)} cols={len(weather_df.columns)}")
    print(f"- countries rows={len(countries_df)} cols={len(countries_df.columns)}")
    print("\nWeather sample:")
    print(weather_df.head(3).to_string(index=False))
    print("\nCountries sample:")
    print(countries_df.head(3).to_string(index=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
