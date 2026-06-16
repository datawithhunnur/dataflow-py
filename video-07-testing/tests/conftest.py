from __future__ import annotations

import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))


@pytest.fixture(autouse=True)
def _clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    # Keep tests deterministic across machines.
    monkeypatch.delenv("RESTCOUNTRIES_API_KEY", raising=False)
    monkeypatch.delenv("REST_COUNTRIES_API_KEY", raising=False)
    monkeypatch.delenv("DATABASE_URL", raising=False)
