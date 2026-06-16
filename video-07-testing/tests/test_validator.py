from __future__ import annotations

import pytest
from pydantic import ValidationError

from validator import validate_open_meteo, validate_rest_countries


def test_validate_open_meteo_success() -> None:
    payload = {
        "latitude": 1.0,
        "longitude": 2.0,
        "timezone": "UTC",
        "hourly": {
            "time": ["2026-06-16T00:00", "2026-06-16T01:00"],
            "temperature_2m": [25.0, 26.0],
            "relative_humidity_2m": [40.0, 41.0],
            "precipitation": [0.0, 0.1],
            "wind_speed_10m": [5.0, 6.0],
        },
    }
    m = validate_open_meteo(payload)
    assert m.timezone == "UTC"
    assert len(m.hourly.time) == 2


def test_validate_open_meteo_fails_on_empty_hourly() -> None:
    payload = {
        "latitude": 1.0,
        "longitude": 2.0,
        "timezone": "UTC",
        "hourly": {
            "time": [],
            "temperature_2m": [],
            "relative_humidity_2m": [],
            "precipitation": [],
            "wind_speed_10m": [],
        },
    }
    with pytest.raises(ValidationError):
        validate_open_meteo(payload)


def test_validate_rest_countries_accepts_wrapped_response() -> None:
    payload = {
        "success": True,
        "data": [
            {"cca2": "IN", "name": {"common": "India"}, "region": "Asia", "population": 1},
            {"cca2": "US", "name": {"common": "United States"}, "region": "Americas", "population": 1},
        ],
        "errors": [],
    }
    countries = validate_rest_countries(payload)
    assert len(countries) == 2
    assert countries[0].cca2 == "IN"


def test_validate_rest_countries_raises_on_success_false() -> None:
    payload = {"success": False, "data": None, "errors": [{"message": "nope"}]}
    with pytest.raises(ValueError):
        validate_rest_countries(payload)
