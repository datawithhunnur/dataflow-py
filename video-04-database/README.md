# dataflow-py — Video 4: Database

## What this video covers
- SQLAlchemy 2.0 `DeclarativeBase` for defining tables
- Defining a PostgreSQL table as a Python class
- Writing records with SQLAlchemy sessions
- Bulk insert vs row-by-row writes
- Handling duplicates with `ON CONFLICT DO NOTHING`
- Running PostgreSQL locally via docker-compose

## New files introduced in this video
- `src/db/models.py`
- `src/db/writer.py`
- `docker-compose.yml`

## New concepts introduced in this video
- ORM (Object-Relational Mapping)
- SQLAlchemy 2.0 syntax
- Session management and `commit()`
- Bulk insert for performance
- Idempotency with conflict handling
- docker-compose for local database

## How to run
```bash
cd dataflow-py/video-04-database
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
python src/db/writer.py
```

## Prerequisites
- Completed Videos 1–3
- Docker and Docker Compose
- PostgreSQL via `docker compose up -d`

## Common errors and fixes
1. **Connection refused** — PostgreSQL is not running. Fix: run `docker-compose up -d` first and wait for the healthcheck to pass.
2. **Silent data loss** — Records disappear after the script exits. Fix: always call `session.commit()` before closing the session.
3. **Duplicate key error** — Re-running the pipeline inserts the same records again. Fix: add `ON CONFLICT DO NOTHING` to your insert statement.

## What's coming in the next video
You'll replace all `print()` statements with structured logging across the entire pipeline.
