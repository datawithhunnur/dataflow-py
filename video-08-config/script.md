# Video 8 Script — Config: dotenv + pydantic-settings

**Series:** dataflow-py  
**Suggested length:** 22–30 minutes  
**Folder:** `video-08-config/`

---

## Hook (first 30 seconds)

> "Hardcoded API URLs. Database passwords in source code. 'Works on my machine' because your `.env` is different from mine. Video 8: centralised, type-safe configuration — the way every production Python service loads settings."

---

## What we will discuss

1. Why hardcoded config fails in teams (and interviews)
2. `.env` files — local secrets, never committed
3. `.env.example` — documents every required variable
4. `python-dotenv` + `load_dotenv()`
5. `pydantic-settings` `BaseSettings` — typed config with validation
6. `src/config.py` + `get_settings()` cached singleton
7. Refactoring `ingestor.py`, `db/writer.py`, `scheduler.py` to use settings
8. Fail-fast: missing `RESTCOUNTRIES_API_KEY` → `ValidationError` on startup
9. `DATABASE_URL` normalization (`postgresql://` → `postgresql+psycopg2://`)

---

## By the end, viewers will learn

- Environment variable conventions for 12-factor apps
- How to define typed settings with defaults and required fields
- The `.env.example` pattern for onboarding new devs
- How to refactor modules from `os.getenv` to `get_settings()`
- Why config should load once, not on every import
- Running scheduler with `.env` file

---

## Setup required

```bash
cd dataflow-py/video-08-config
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env — set RESTCOUNTRIES_API_KEY at minimum
docker compose up -d
python src/scheduler.py
```

Show `.gitignore` contains `.env`.

---

## On-screen demo flow

1. Show problem: secrets in code (redacted/blurred)
2. Create/walk `.env.example` — every field explained
3. Walk `src/config.py` — `Settings` class, `Field(alias=...)`
4. Show refactor in ingestor — `get_settings().restcountries_api_key`
5. Deliberately break `.env` — show ValidationError on startup
6. Run scheduler with valid `.env`
7. Run `pytest -v` — tests still pass

---

## Rough script

### Intro (0:00–2:00)
"Config is not boring. Config is how you avoid outages."

"Twelve-factor app rule: store config in environment. We use `.env` locally, env vars in Cloud Run later."

### dotenv + example (2:00–7:00)
"`.env` is gitignored. `.env.example` is committed — template only, no real secrets."

"`cp .env.example .env` — every new teammate does this on day one."

### pydantic-settings (7:00–14:00)
"`Settings(BaseSettings)` — fields map to env vars. Types validated automatically."

"`RESTCOUNTRIES_API_KEY` required — `Field(..., min_length=1)`. Missing key = crash at startup, not mid-pipeline."

"`database_url` default includes `postgresql+psycopg2` driver for SQLAlchemy."

"`get_settings()` with `lru_cache` — load once per process."

### Refactor tour (14:00–18:00)
"Ingestor: URLs and timeout from settings."

"Writer: `database_url` from settings."

"Scheduler: interval hours, SMTP host/port, log level from settings."

### Fail-fast demo (18:00–21:00)
Remove API key from `.env`. Run ingestor. Show clear error. Fix. Re-run.

### Wrap (21:00–24:00)
"Config is clean. Video 9: make it **fast** — async httpx and profiling."

---

## Things to emphasise

- Never commit `.env`
- Fail fast at startup > fail mysteriously at runtime
- pydantic-settings = typed + validated config (resume bullet)

---

## CTA

**Primary:**
> "Set up your `.env` from the example file. Comment **'configured'** when scheduler starts."

**Secondary:**
- Download `.env.example` from repo
- Subscribe for performance video

**Pinned comment:**
```
cp .env.example .env
Required: RESTCOUNTRIES_API_KEY
```

---

## Teaser for Video 9

> "Next: cProfile, async httpx, asyncio.gather — we'll prove where the bottleneck is and fix it with numbers on screen."
