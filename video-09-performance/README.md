# dataflow-py — Video 9: Performance

## What this video covers
- Profiling the pipeline with `cProfile`
- Identifying the bottleneck in synchronous API calls
- Rewriting the ingestor with async `httpx`
- Parallel fetches with `asyncio.gather()`
- Batch database writes vs row-by-row inserts
- Before/after timing comparisons

## New files introduced in this video
- None (this video modifies existing files)

## New concepts introduced in this video
- `cProfile` for performance profiling
- `async`/`await` syntax
- `httpx` for async HTTP requests
- `asyncio.gather()` for concurrent execution
- Batch inserts for database performance
- Performance measurement and comparison

## How to run
```bash
cd dataflow-py/video-09-performance
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d
python -m cProfile -s cumtime src/ingestor.py
python src/db/writer.py
pytest -v
```

## Prerequisites
- Completed Videos 1–8
- `.env` configured
- Docker + PostgreSQL for DB writes

## Common errors and fixes
1. **RuntimeError: event loop** — Trying to reuse a closed event loop. Fix: use `asyncio.run(main())` instead of `loop.run_until_complete()`.
2. **SyntaxError: await outside async** — Using `await` in a regular function. Fix: declare the function with `async def`.
3. **httpx not installed** — Import fails for httpx. Fix: run `pip install -r requirements.txt` to install the new dependency.

## What's coming in the next video
You'll containerise the app with a production Dockerfile and deploy it to Google Cloud Run.
