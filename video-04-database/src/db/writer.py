"""Video 04 — Database writer.

Orchestrates the full flow for this stage:
ingest -> validate -> transform -> write to Postgres.

Run:
    docker-compose up -d
    python src/db/writer.py
"""

from __future__ import annotations

import os
from typing import Any

import pandas as pd
from sqlalchemy import Engine, create_engine
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session, sessionmaker

from db.models import Base, Country, WeatherHourly
from transformer import transform_open_meteo, transform_rest_countries
from validator import validate_open_meteo, validate_rest_countries
from ingestor import fetch_open_meteo, fetch_rest_countries
import requests
import json
from pathlib import Path


DEFAULT_DATABASE_URL = "postgresql+psycopg2://dataflow:dataflow@localhost:5432/dataflow"


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _find_latest_json(prefix: str) -> Path | None:
    raw_dir = _project_root() / "data" / "raw"
    if not raw_dir.exists():
        return None
    matches = sorted(raw_dir.glob(f"{prefix}_*.json"))
    return matches[-1] if matches else None


def _load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_engine() -> Engine:
    url = os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)
    return create_engine(url, future=True)


def init_db(engine: Engine) -> None:
    Base.metadata.create_all(engine)


def _insert_weather(session: Session, df: pd.DataFrame) -> int:
    records = df.to_dict(orient="records")
    if not records:
        return 0

    stmt = insert(WeatherHourly).values(records)
    stmt = stmt.on_conflict_do_nothing(
        index_elements=["latitude", "longitude", "timezone", "hour"]
    )
    result = session.execute(stmt)
    # rowcount is best-effort for INSERT..ON CONFLICT in PostgreSQL
    return int(result.rowcount or 0)


def _insert_countries(session: Session, df: pd.DataFrame) -> int:
    records = df.to_dict(orient="records")
    if not records:
        return 0

    stmt = insert(Country).values(records)
    stmt = stmt.on_conflict_do_nothing(index_elements=["cca2"])
    result = session.execute(stmt)
    return int(result.rowcount or 0)


def run() -> int:
    engine = get_engine()
    init_db(engine)
    SessionLocal = sessionmaker(engine, expire_on_commit=False, future=True)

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

    print("Writing to Postgres...")
    with SessionLocal() as db:
        try:
            weather_inserted = _insert_weather(db, weather_df)
            countries_inserted = _insert_countries(db, countries_df)
            db.commit()
        except Exception:
            db.rollback()
            raise

    print("Done.")
    print(f"- weather_hourly attempted={len(weather_df)} inserted~={weather_inserted}")
    print(f"- countries attempted={len(countries_df)} inserted~={countries_inserted}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
