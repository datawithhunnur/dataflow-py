# Video 3 Script — Transformer: Normalise Data with pandas

**Series:** dataflow-py  
**Suggested length:** 22–30 minutes  
**Folder:** `video-03-transformer/`

---

## Hook (first 30 seconds)

> "APIs give you nested JSON. Dashboards, SQL, and ML models want **flat tables**. The transform layer is where most junior devs either copy-paste dict keys forever — or learn to write clean functions once. Today we build the transform layer properly."

---

## What we will discuss

1. Separation of concerns: ingest → validate → **transform** (three different jobs)
2. Normalising nested Open-Meteo `hourly` block into one row per hour
3. Pure functions — transform logic with no HTTP, no DB side effects
4. Unit conversion naming (`temperature_c`, `precipitation_mm`, `wind_speed_kmh`)
5. Deduplication — `drop_duplicates` so re-runs don't double data
6. pandas `DataFrame` as the tabular interchange format
7. Country dimension table from REST Countries
8. Orchestration in `run()` — load/validate/transform pipeline stage

---

## By the end, viewers will learn

- How to flatten nested API JSON into row-oriented records
- Why transform functions should be **pure** (easy to test later)
- Basic pandas: `DataFrame`, `drop_duplicates`, `.head()`
- Idempotent transforms via dedupe keys
- How to chain validator output → transformer input
- Reading cached raw JSON vs live fetch

---

## Setup required

```bash
cd dataflow-py/video-03-transformer
source .venv/bin/activate
pip install -r requirements.txt
python src/transformer.py
```

Sample JSON in `data/raw/` works offline.

---

## On-screen demo flow

1. Diagram: nested JSON → flat rows (whiteboard or slide)
2. Walk `transform_open_meteo()` — loop over hourly arrays
3. Show `transform_rest_countries()` — simple dimension rows
4. Run script — print sample DataFrame output
5. Mention `SettingWithCopyWarning` — use `.copy()` when filtering

---

## Rough script

### Intro (0:00–2:00)
"Video 1 ingested. Video 2 validated. Now we **reshape**. This is ETL's T — transform."

"In production, transform code is where business logic lives. Keep it separate from HTTP and SQL."

### Pure functions (2:00–6:00)
"`transform_open_meteo` takes a validated `OpenMeteoResponse` — already typed from Pydantic. No raw dicts here."

"We zip parallel arrays: `time[i]`, `temperature_2m[i]`, etc. One row per hour. Latitude, longitude, timezone repeated on each row — that's normal for fact tables."

### pandas (6:00–12:00)
"`pd.DataFrame(rows)` — we're not doing heavy analytics yet. DataFrame is the standard way to hand off data to SQL writers, CSV exports, or notebooks."

"`drop_duplicates` on `latitude, longitude, timezone, hour` — if you re-run the pipeline, you don't want duplicate hours."

"Countries: `cca2`, `name_common`, `region`, `population`. Dedupe on `cca2`."

### Live run (12:00–16:00)
```bash
python src/transformer.py
```
"168 weather rows, 2 country rows in our sample. Show the printed sample table."

### Common mistake (16:00–18:00)
"`SettingWithCopyWarning` — if you filter a DataFrame and then assign, pandas warns you. Fix: `.copy()` after filter. You'll see this in every pandas job."

### Wrap (18:00–21:00)
"We have clean DataFrames. They don't belong in CSV forever. Video 4: **PostgreSQL** with SQLAlchemy 2.0."

---

## Things to emphasise

- Transform = **pure functions** (sets up Video 7 testing)
- Name columns for humans (`temperature_c` not `t2m`)
- Don't mix fetch/validate logic into transformer

---

## CTA

**Primary:**
> "Run the transformer and screenshot your `head(3)` output. Comment your row count."

**Secondary:**
- pandas docs link
- Subscribe for database video

**Pinned comment:**
```
Run: python src/transformer.py
Offline: works with data/raw/ sample files
```

---

## Teaser for Video 4

> "DataFrames are in memory. Production data lives in Postgres. Next: SQLAlchemy 2.0, DeclarativeBase, bulk insert, and ON CONFLICT DO NOTHING."
