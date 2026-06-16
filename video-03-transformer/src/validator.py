"""Video 02 — Validator.

Validates raw API responses using Pydantic v2.

Run:
    python src/validator.py
"""

from __future__ import annotations

from datetime import datetime
import json
from typing import Any, Optional

import requests
from pydantic import BaseModel, Field, ValidationError, field_validator

from ingestor import fetch_open_meteo, fetch_rest_countries


class OpenMeteoHourly(BaseModel):
    time: list[str]
    temperature_2m: list[float]
    relative_humidity_2m: list[float]
    precipitation: list[float]
    wind_speed_10m: list[float]

    @field_validator(
        "time",
        "temperature_2m",
        "relative_humidity_2m",
        "precipitation",
        "wind_speed_10m",
    )
    @classmethod
    def _non_empty(cls, v: list[Any]) -> list[Any]:
        if not v:
            raise ValueError("hourly arrays must not be empty")
        return v

    @field_validator("time")
    @classmethod
    def _times_are_iso_like(cls, v: list[str]) -> list[str]:
        for s in v[:3]:
            try:
                datetime.fromisoformat(s)
            except ValueError as e:
                raise ValueError(f"invalid ISO datetime string: {s!r}") from e
        return v


class OpenMeteoResponse(BaseModel):
    latitude: float
    longitude: float
    timezone: str
    hourly: OpenMeteoHourly

    @field_validator("timezone")
    @classmethod
    def _timezone_non_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("timezone must be non-empty")
        return v


class CountryName(BaseModel):
    common: str = Field(..., min_length=1)


class RestCountry(BaseModel):
    cca2: Optional[str] = Field(default=None, min_length=2, max_length=2)
    name: CountryName
    region: Optional[str] = None
    population: Optional[int] = Field(default=None, ge=0)

    @field_validator("region")
    @classmethod
    def _region_strip(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        v = v.strip()
        return v or None


def validate_open_meteo(payload: dict[str, Any]) -> OpenMeteoResponse:
    return OpenMeteoResponse.model_validate(payload)


def _unwrap_rest_countries_payload(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict) and "data" in payload and "success" in payload:
        if payload.get("success") is True and isinstance(payload.get("data"), list):
            return payload["data"]
        errors = payload.get("errors")
        raise ValueError(f"REST Countries API returned success=false errors={errors!r}")
    raise TypeError(f"Unexpected REST Countries payload type: {type(payload).__name__}")


def validate_rest_countries(payload: Any) -> list[RestCountry]:
    items = _unwrap_rest_countries_payload(payload)
    return [RestCountry.model_validate(item) for item in items]


def run() -> int:
    print("Fetching raw data (for validation)...")
    with requests.Session() as session:
        weather_raw = fetch_open_meteo(session).payload
        countries_raw = fetch_rest_countries(session).payload

    try:
        weather = validate_open_meteo(weather_raw)
        countries = validate_rest_countries(countries_raw)
    except ValidationError as e:
        print("Validation failed.")
        print(e)
        return 1
    except (TypeError, ValueError) as e:
        snippet = json.dumps(countries_raw, ensure_ascii=False)[:500]
        print("Validation failed.")
        print(f"{e}\nREST Countries snippet={snippet}")
        return 1

    print("Validation successful.")
    print(
        f"- Open-Meteo timezone={weather.timezone!r}, lat={weather.latitude}, lon={weather.longitude}"
    )
    print(f"- Open-Meteo hourly rows={len(weather.hourly.time)}")
    print(f"- REST Countries validated records={len(countries)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
