from __future__ import annotations

from validator import validate_open_meteo, validate_rest_countries
from transformer import transform_open_meteo_rows, transform_rest_countries_rows


def test_transform_open_meteo_produces_dataframe() -> None:
    weather = validate_open_meteo(
        {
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
    )
    rows = transform_open_meteo_rows(weather)
    assert len(rows) == 2
    assert "temperature_c" in rows[0]


def test_transform_rest_countries_produces_dataframe() -> None:
    countries = validate_rest_countries(
        {
            "success": True,
            "data": [
                {"cca2": "IN", "name": {"common": "India"}, "region": "Asia", "population": 1},
                {"cca2": "IN", "name": {"common": "India 2"}, "region": "Asia", "population": 2},
            ],
            "errors": [],
        }
    )
    rows = transform_rest_countries_rows(countries)
    assert len(rows) == 1
    assert rows[0]["cca2"] == "IN"
