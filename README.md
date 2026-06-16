# dataflow-py
A production-style Python data pipeline built across 10 videos. Each folder = one video's cumulative codebase.

## Video Index
- video-01-ingestor — Fetching data from REST APIs
- video-02-validator — Validating with Pydantic v2
- video-03-transformer — Transforming and normalising data
- video-04-database — Writing to PostgreSQL with SQLAlchemy 2.0
- video-05-logging — Structured logging across the pipeline
- video-06-scheduler — Automating with APScheduler
- video-07-testing — Testing with pytest and pytest-mock
- video-08-config — Config and secrets with pydantic-settings
- video-09-performance — Async, profiling, batch writes
- video-10-deployment — Docker + Google Cloud Run

## How to use this repo
Each video folder is self-contained and cumulative. Clone the repo, `cd` into the video folder you're on, follow that folder's README.md.

**Important:** REST Countries now requires a free API key (v5). Set `RESTCOUNTRIES_API_KEY` in your shell (Videos 1–6) or in `.env` (Videos 8–10). Open-Meteo needs no key. Videos 2+ can run offline using cached JSON in `data/raw/`.

Use **Python 3.11** (recommended) and create a virtual environment in each video folder.

## Tech stack
Python 3.11, Pydantic v2, SQLAlchemy 2.0, PostgreSQL, APScheduler, pytest, Docker, Google Cloud Run
