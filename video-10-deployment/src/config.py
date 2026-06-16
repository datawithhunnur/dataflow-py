"""Video 08 — Config.

Centralised, type-safe configuration using:
- python-dotenv to load `.env`
- pydantic-settings BaseSettings for validation + defaults

Pattern:
    from config import get_settings
    settings = get_settings()
"""

from __future__ import annotations

from functools import lru_cache

from dotenv import load_dotenv
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=None, extra="ignore")

    # APIs
    open_meteo_url: str = "https://api.open-meteo.com/v1/forecast"
    rest_countries_url: str = "https://api.restcountries.com/countries/v5/all"
    restcountries_api_key: str = Field(..., min_length=1, alias="RESTCOUNTRIES_API_KEY")

    # Requests
    request_timeout: float = 30.0
    request_retries: int = 3

    # Database
    database_url: str = "postgresql+psycopg2://dataflow:dataflow@localhost:5432/dataflow"

    # Scheduler
    scheduler_interval_hours: int = 1

    # SMTP Alerts
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str | None = None
    smtp_password: str | None = None
    alert_email: str | None = None

    # Logging
    log_level: str = "INFO"

    @field_validator("database_url")
    @classmethod
    def _normalize_database_url(cls, v: str) -> str:
        # SQLAlchemy needs an explicit driver for psycopg2.
        if v.startswith("postgresql://"):
            return "postgresql+psycopg2://" + v.removeprefix("postgresql://")
        return v


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    load_dotenv()
    return Settings()
