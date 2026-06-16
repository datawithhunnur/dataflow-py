# dataflow-py — Video 5: Logging

## What this video covers
- Replacing all `print()` statements across the codebase
- Using `logging.getLogger(__name__)` pattern
- Log levels and when to use each (DEBUG, INFO, WARNING, ERROR)
- Structured log format with timestamp and module name
- Tracing a pipeline failure using only logs

## New files introduced in this video
- `src/logger.py`

## New concepts introduced in this video
- Python `logging` module
- Log levels and their purpose
- `__name__` for module-scoped loggers
- Structured logging with format strings
- Log formatting with timestamps

## How to run
```bash
cd dataflow-py/video-05-logging
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d

python src/ingestor.py      # live fetch (API key required)
python src/validator.py     # offline with data/raw/
python src/transformer.py   # offline with data/raw/
python src/db/writer.py     # full pipeline to Postgres
```

## Prerequisites
- Completed Videos 1–4
- Docker running with PostgreSQL for DB writes

## Common errors and fixes
1. **No log output** — Logs are not appearing at all. Fix: ensure `logging.basicConfig()` is called before any `getLogger()` calls.
2. **All logs showing as WARNING** — Only warnings and errors appear. Fix: set `level=logging.DEBUG` explicitly in `basicConfig()`.
3. **Duplicate log lines** — Each message prints twice. Fix: check that `basicConfig()` is only called once (typically in `logger.py`).

## What's coming in the next video
You'll automate the full pipeline to run every hour using APScheduler with email failure alerts.
