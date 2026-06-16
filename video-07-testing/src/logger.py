"""Video 05 — Logging.

Central logging configuration for the whole pipeline using only Python's
standard `logging` module.

Pattern used across the repo:
- Call `setup_logging()` once in the entrypoint (script run)
- Use `logging.getLogger(__name__)` inside modules
"""

from __future__ import annotations

import logging


DEFAULT_LOG_FORMAT = "%(asctime)s %(levelname)s %(name)s - %(message)s"


def setup_logging(*, level: int = logging.INFO) -> None:
    # basicConfig is a no-op if handlers are already configured.
    logging.basicConfig(level=level, format=DEFAULT_LOG_FORMAT)


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
