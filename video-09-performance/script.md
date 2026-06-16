# Video 9 Script — Performance: Async httpx + Profiling

**Series:** dataflow-py  
**Suggested length:** 22–30 minutes  
**Folder:** `video-09-performance/`

---

## Hook (first 30 seconds)

> "Your pipeline works. It takes 8 seconds. Your manager asks 'can we make it faster?' If you can't **measure**, you're guessing. Video 9: profile first, then rewrite the ingestor with async httpx — and show before/after numbers on screen."

---

## What we will discuss

1. Premature optimisation vs measurement-driven optimisation
2. `cProfile` — `python -m cProfile -s cumtime src/ingestor.py`
3. Reading cumulative time — finding the bottleneck (usually I/O)
4. Sync `requests` — sequential API calls block the thread
5. Async rewrite with `httpx.AsyncClient`
6. `asyncio.gather()` — parallel Open-Meteo + REST Countries fetch
7. `asyncio.run()` entry point — not legacy event loop hacks
8. Batch DB writes (already in writer — reinforce idempotent bulk insert)
9. When async helps (I/O bound) vs when it doesn't (CPU bound)

---

## By the end, viewers will learn

- How to profile a Python script with cProfile
- How to read `cumtime` column to find hot paths
- Basic `async`/`await` syntax for HTTP
- Parallel fetches with `asyncio.gather`
- Why Video 9 keeps sync `requests` in earlier folders but async here
- Honest limits: async doesn't fix slow SQL or bad algorithms

---

## Setup required

```bash
cd dataflow-py/video-09-performance
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # real API key for live timing demo
docker compose up -d

# Profile sync path (compare mentally to async):
python -m cProfile -s cumtime src/ingestor.py

# Full pipeline:
python src/db/writer.py
pytest -v
```

---

## On-screen demo flow

1. Show sync mental model: API1 → wait → API2 → wait
2. Run cProfile — circle `requests` / `socket` time
3. Walk async `ingestor.py` — `fetch_json`, `gather`, `run_async`
4. Run ingestor — compare wall-clock time (live or pre-recorded numbers)
5. Show `asyncio.run(run_async())` in `if __name__`
6. Common error: `await` outside async function
7. Run pytest — async tests with `asyncio.run` in tests

---

## Rough script

### Intro (0:00–2:00)
"Working code isn't enough. Production code has **SLOs** — latency matters."

"Rule one: profile before optimising. Rule two: optimise the bottleneck, not your ego."

### cProfile (2:00–8:00)
```bash
python -m cProfile -s cumtime src/ingestor.py
```
"`cumtime` — cumulative time. Sort descending. See HTTP/socket at top? That's I/O wait."

"We're not optimising pandas yet. The win is parallel API calls."

### Async ingestor (8:00–16:00)
"`httpx.AsyncClient` — async cousin of requests."

"`async def fetch_json` — `await client.get(...)`."

"`asyncio.gather(fetch_open_meteo, fetch_rest_countries)` — both requests in flight together."

"`asyncio.run(run_async())` — Python 3.11+ standard entry. Don't use deprecated loop patterns."

### Before / after (16:00–20:00)
Show timings (example script):
- Sync sequential: ~X seconds
- Async parallel: ~Y seconds (often ~half for two similar API calls)

"Be honest on camera: results vary with network. The **pattern** is what matters."

### DB batch (20:00–22:00)
"Writer already bulk inserts. Re-running is idempotent. Performance + correctness together."

### Wrap (22:00–25:00)
"Fast locally. Video 10: **Docker + Google Cloud Run** — ship it."

---

## Things to emphasise

- Measure first (cProfile screenshot for thumbnail)
- async for I/O, not CPU
- `asyncio.run` — show SyntaxError if you `await` in sync `def`

---

## CTA

**Primary:**
> "Profile your ingestor. Comment your top `cumtime` function — I'll reply if it's surprising."

**Secondary:**
- httpx docs link
- Subscribe for finale deploy video

**Pinned comment:**
```
python -m cProfile -s cumtime src/ingestor.py
Async: asyncio.gather() for parallel API fetches
```

---

## Teaser for Video 10

> "Finale: multi-stage Dockerfile, non-root user, docker-compose full stack, deploy to Cloud Run. This goes on your resume."
