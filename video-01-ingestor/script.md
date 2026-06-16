# Video 1 Script — Ingestor: Fetching Data from REST APIs

**Series:** dataflow-py  
**Target audience:** Junior developers (1–3 YOE), final-year BTech students (India)  
**Suggested length:** 18–25 minutes  
**Folder:** `video-01-ingestor/`

---

## Hook (first 30 seconds — say this on camera)

> "Most Python tutorials show you `requests.get(url)` in three lines and call it a data pipeline. In production, that code breaks on the first bad network day. Today we start building **dataflow-py** — a real pipeline you'll actually put on your resume — and Video 1 is where every production pipeline begins: **getting raw data in reliably**."

**Visual hook:** Show a broken pipeline diagram vs a real one with retry + raw storage.

---

## What we will discuss in this video

1. Why pipelines always start with **raw ingestion** (not transformation)
2. Two public APIs we'll use for the whole series:
   - Open-Meteo (weather) — no API key
   - REST Countries (country metadata) — v5 API key required
3. `requests.Session()` — why teams reuse connections
4. Timeouts — why the default "wait forever" is dangerous
5. Retries with **tenacity** — exponential backoff on transient failures
6. Saving **raw JSON to disk** under `data/raw/` (audit trail + replay)
7. Basic error handling: HTTP errors, JSON decode errors, missing API key

---

## By the end of this video, viewers will learn

- How to structure a small Python ingest script (`src/ingestor.py`)
- The difference between "fetch and pray" vs "fetch with timeouts + retries"
- Why production teams save **raw** data before validating or transforming
- How to use `requests.Session()` and `response.raise_for_status()`
- How to persist API responses as timestamped JSON files
- How to set up a virtual environment and pin dependencies in `requirements.txt`

---

## Setup required (show this on screen)

| Requirement | Notes |
|-------------|-------|
| Python 3.11+ | Recommend 3.11 for the series |
| Git clone of `dataflow-py` | `cd video-01-ingestor` |
| Virtual env | `python3.11 -m venv .venv` |
| REST Countries API key | Free at [restcountries.com](https://restcountries.com/) — v5 requires `RESTCOUNTRIES_API_KEY` |
| Internet | For live API calls |

```bash
cd dataflow-py/video-01-ingestor
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export RESTCOUNTRIES_API_KEY=your-key-here
python src/ingestor.py
```

---

## On-screen demo flow

1. Show empty `data/raw/` folder
2. Walk through `src/ingestor.py` top to bottom (high level, not every line)
3. Highlight: `OPEN_METEO_URL`, `REST_COUNTRIES_URL`, `fetch_json`, `@retry`
4. Run the script live — show terminal output
5. Open `data/raw/open_meteo_*.json` and `rest_countries_*.json` in editor
6. Deliberately show one failure scenario (wrong API key → 401) and how error message helps

---

## Rough script (what to say)

### Intro (0:00–1:30)
"Welcome to **dataflow-py**. Over 10 videos we're building one pipeline — ingest, validate, transform, load to Postgres, log, schedule, test, configure, optimise, and deploy. Same project, same repo, cumulative folders. By Video 10 you'll have something deployable on Google Cloud Run."

"This is not the toy version. This is how junior engineers are expected to think on real data teams."

### Context (1:30–4:00)
"Step one in any pipeline is **ingestion**. You don't clean data at the API. You don't validate in the HTTP layer. You fetch raw JSON and store it. Why? Because when something breaks at 2 AM, you need the original payload to debug."

"Our sources: Open-Meteo for weather forecasts, REST Countries for country metadata. We'll join these later — today we only ingest."

### Code walkthrough (4:00–12:00)
"Open `src/ingestor.py`. Notice we use a `FetchResult` dataclass — small pattern, big clarity."

"`requests.Session()` — in production you're not creating a new TCP connection for every call. Session reuses connections."

"`fetch_json` — we pass `timeout=30`. Without a timeout, your script hangs forever if the API is slow."

"The `@retry` decorator from tenacity — we retry on timeout, connection error, and HTTP error. Three attempts, exponential backoff. This is standard production hygiene."

"`fetch_rest_countries` needs a Bearer token. REST Countries moved to v5 — you need a free API key. Set `RESTCOUNTRIES_API_KEY` in your environment."

"`run()` saves files with UTC timestamps — `open_meteo_2026-06-16T09-00-00Z.json`. Timestamped raw files = idempotency and audit trail."

### Live run (12:00–16:00)
"Let's run it."
```bash
python src/ingestor.py
```
"Two files in `data/raw/`. Open-Meteo has hourly temperature, humidity, precipitation. Countries file has country metadata. Raw. Untouched. That's intentional."

### Errors segment (16:00–19:00)
"Three errors you'll hit in your first week:"
1. **ConnectionTimeout** — increase timeout or check network
2. **JSONDecodeError** — print `response.text` before `.json()`
3. **401 Unauthorized** — wrong or missing REST Countries API key

### Wrap (19:00–22:00)
"Video 1 done. You have a working ingestor with retries, timeouts, and raw JSON on disk. Next video: we don't trust this JSON yet — we **validate** it with Pydantic v2."

---

## Things to emphasise while recording

- **Raw before clean** — say this at least twice
- **Production ≠ tutorial** — contrast 3-line script vs what we built
- **API keys are normal** — not scary, just configuration
- **India context:** "This is the kind of project you can demo in a TCS/Infosys/startup interview when they ask about data engineering basics"

---

## CTA (end of video)

**Primary CTA:**
> "Clone the repo, run Video 1 yourself, and comment **'ingested'** when you see two JSON files in `data/raw/`. Link in description."

**Secondary CTAs:**
- Star the GitHub repo if this series is useful
- Subscribe — Video 2 drops Pydantic validation (where most tutorials skip schema design)
- Download checklist: Python 3.11 + venv + REST Countries API key

**Pinned comment template:**
```
📁 Repo: [link]
🔑 Get REST Countries API key: https://restcountries.com/
▶️ Next: Video 2 — Pydantic v2 validation
Run: python src/ingestor.py
```

---

## Teaser for Video 2

> "Next time: your API returns JSON. Your database expects rows. In between, something has to say 'this payload is valid.' That's Pydantic v2 — and we're not using v1 syntax."
