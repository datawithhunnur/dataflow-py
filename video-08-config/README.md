# dataflow-py — Video 8: Config

## What this video covers
- Moving all hardcoded values to `.env` files
- Loading environment variables with `python-dotenv`
- Type-safe config with `pydantic-settings` `BaseSettings`
- The `.env.example` pattern for documenting required variables
- Fail-fast validation on missing required env vars
- Refactoring existing files to use centralised config

## New files introduced in this video
- `src/config.py`
- `.env.example`

## New concepts introduced in this video
- Environment variables for configuration
- `python-dotenv` and `load_dotenv()`
- `pydantic-settings` `BaseSettings`
- Fail-fast config validation on startup
- Secrets management best practices

## How to run
```bash
cd dataflow-py/video-08-config
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # edit RESTCOUNTRIES_API_KEY
docker compose up -d
python src/scheduler.py
```
Also: `python src/ingestor.py`, `python src/db/writer.py`, `pytest -v`

## Prerequisites
- Completed Videos 1–7
- `.env` file configured from `.env.example`
- Docker + PostgreSQL for full pipeline runs

## Common errors and fixes
1. **Env var not loading** — Config values are `None` or missing. Fix: call `load_dotenv()` before accessing `os.environ` or instantiating `BaseSettings`.
2. **ValidationError on startup** — pydantic-settings rejects your config. Fix: check `.env.example` for all required fields and ensure each is set in your `.env` file.
3. **Wrong DATABASE_URL** — Database connection fails after config refactor. Fix: verify the `DATABASE_URL` format matches `postgresql://user:password@host:port/dbname`.

## What's coming in the next video
You'll profile the pipeline, rewrite the ingestor with async httpx, and batch database writes for real performance gains.
