from __future__ import annotations

import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))


@pytest.fixture(autouse=True)
def _test_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("RESTCOUNTRIES_API_KEY", "test-key")
    monkeypatch.delenv("DATABASE_URL", raising=False)
    try:
        from config import get_settings

        get_settings.cache_clear()
    except ImportError:
        pass
    yield
    try:
        from config import get_settings

        get_settings.cache_clear()
    except ImportError:
        pass
