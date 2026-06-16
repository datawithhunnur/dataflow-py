# Video 4 Script — Database: PostgreSQL + SQLAlchemy 2.0

**Series:** dataflow-py  
**Suggested length:** 25–35 minutes  
**Folder:** `video-04-database/`

---

## Hook (first 30 seconds)

> "Your data is validated and transformed. It's sitting in a pandas DataFrame. Then your laptop restarts — and it's gone. Video 4 is where we persist to **PostgreSQL** the way real teams do: ORM models, sessions, bulk insert, and duplicate handling."

---

## What we will discuss

1. Why PostgreSQL for this series (relational, industry standard, free locally)
2. `docker compose up -d` — Postgres in one command
3. SQLAlchemy 2.0 `DeclarativeBase` (not legacy `Base = declarative_base()`)
4. ORM models: `WeatherHourly`, `Country` with `UniqueConstraint`
5. `sessionmaker`, `session.commit()` — the commit you must not forget
6. Bulk insert via `insert().values(records)`
7. `ON CONFLICT DO NOTHING` — idempotent pipeline runs
8. `src/db/writer.py` — full orchestration: load → validate → transform → write

---

## By the end, viewers will learn

- How to define tables as Python classes with SQLAlchemy 2.0
- Session lifecycle: create → add/execute → **commit** → close
- Bulk insert vs row-by-row (performance + simplicity)
- Idempotency with unique constraints + conflict handling
- Running Postgres locally with Docker Compose
- Connection string: `postgresql+psycopg2://dataflow:dataflow@localhost:5432/dataflow`

---

## Setup required

| Tool | Purpose |
|------|---------|
| Docker Desktop | Run Postgres container |
| Docker Compose | `docker-compose.yml` in this folder |

```bash
cd dataflow-py/video-04-database
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
python src/db/writer.py
```

Verify: `docker compose ps` shows healthy postgres.

---

## On-screen demo flow

1. `docker compose up -d` — show container healthy
2. Walk `src/db/models.py` — columns, types, unique constraints
3. Walk `src/db/writer.py` — `get_engine`, `init_db`, `_insert_weather`
4. Run writer — show inserted row counts
5. Run writer **again** — show `inserted~=0` (idempotency)
6. Optional: `psql` or DBeaver quick peek at tables

---

## Rough script

### Intro (0:00–2:00)
"Transform output is ephemeral. Databases are durable. Today we **load**."

"Stack: PostgreSQL + SQLAlchemy 2.0 + psycopg2. SQLAlchemy 2.0 syntax only — if your tutorial uses old `Base = declarative_base()`, it's outdated."

### Docker Postgres (2:00–5:00)
"`docker compose up -d`. Postgres 16 Alpine. User `dataflow`, password `dataflow`, database `dataflow`. Healthcheck waits until ready."

"Junior dev interview question: 'How do you run Postgres locally?' — Docker Compose. Done."

### Models (5:00–12:00)
"`WeatherHourly` — one row per hour per location. Unique on `latitude, longitude, timezone, hour`."

"`Country` — dimension table. Unique on `cca2`."

"`Base.metadata.create_all(engine)` — creates tables if missing. Not migrations yet — we'll keep it simple for the series."

### Writer (12:00–20:00)
"`writer.py` runs the full pipeline. Load raw JSON or fetch live. Validate. Transform. Write."

"Bulk insert: `df.to_dict(orient='records')` then `insert(WeatherHourly).values(records)`."

"`on_conflict_do_nothing` — second run doesn't explode on duplicates. Production pipelines must be **re-runnable**."

"**Always `session.commit()`**. Biggest beginner bug: forget commit, see empty table, blame Postgres."

### Live run (20:00–25:00)
```bash
docker compose up -d
python src/db/writer.py
```
Run twice. Show idempotent behaviour.

### Wrap (25:00–28:00)
"Data is in Postgres. But our code still uses `print()`. Video 5: **structured logging**."

---

## Things to emphasise

- `commit()` — say it three times
- SQLAlchemy **2.0** DeclarativeBase
- Idempotency = production requirement
- Connection refused → `docker compose up -d` first

---

## CTA

**Primary:**
> "Get Postgres running locally, run the writer twice, comment **'idempotent'** when the second run inserts zero duplicates."

**Secondary:**
- Docker install link for Windows/Mac
- Subscribe for logging episode

**Pinned comment:**
```
docker compose up -d
python src/db/writer.py
Connection string: postgresql+psycopg2://dataflow:dataflow@localhost:5432/dataflow
```

---

## Teaser for Video 5

> "Next: replace every `print()` with logging you can grep at 2 AM. `logging.getLogger(__name__)` — the pattern every Python service uses."
