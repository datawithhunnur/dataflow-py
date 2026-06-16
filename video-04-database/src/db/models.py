"""Video 04 — Database models.

Defines SQLAlchemy 2.0 DeclarativeBase ORM models for PostgreSQL.

Tables:
- weather_hourly: one row per hour for a single location forecast
- countries: country metadata from REST Countries
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class WeatherHourly(Base):
    __tablename__ = "weather_hourly"
    __table_args__ = (
        UniqueConstraint(
            "latitude", "longitude", "timezone", "hour", name="uq_weather_hour"
        ),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)
    timezone: Mapped[str] = mapped_column(String(64), nullable=False)
    hour: Mapped[datetime] = mapped_column(DateTime(timezone=False), nullable=False)

    temperature_c: Mapped[float] = mapped_column(Float, nullable=False)
    humidity_percent: Mapped[float] = mapped_column(Float, nullable=False)
    precipitation_mm: Mapped[float] = mapped_column(Float, nullable=False)
    wind_speed_kmh: Mapped[float] = mapped_column(Float, nullable=False)


class Country(Base):
    __tablename__ = "countries"
    __table_args__ = (UniqueConstraint("cca2", name="uq_country_cca2"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cca2: Mapped[str | None] = mapped_column(String(2), nullable=True)
    name_common: Mapped[str] = mapped_column(String(128), nullable=False)
    region: Mapped[str | None] = mapped_column(String(64), nullable=True)
    population: Mapped[int | None] = mapped_column(Integer, nullable=True)
