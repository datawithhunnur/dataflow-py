# Video 2 Script — Validator: Pydantic v2 Schema Validation

**Series:** dataflow-py  
**Suggested length:** 20–28 minutes  
**Folder:** `video-02-validator/`

---

## Hook (first 30 seconds)

> "Your ingestor ran. JSON landed on disk. You're happy. Then the API adds a field, removes a field, or returns an error object instead of a list — and your pipeline silently corrupts data. Video 2 is where we stop trusting JSON and start **validating** it with Pydantic v2."

**Visual hook:** Show invalid JSON slipping into a database vs validation blocking it.

---

## What we will discuss

1. Why validation belongs **after ingest, before transform**
2. Pydantic v2 `BaseModel` — not v1 `parse_obj`
3. `model_validate()` for dict → typed model
4. `field_validator` for custom rules (non-empty arrays, ISO datetime strings)
5. `Optional` fields — APIs change; your models should survive
6. Nested models (`OpenMeteoHourly` inside `OpenMeteoResponse`)
7. Catching `ValidationError` with readable error output
8. REST Countries v5 wrapper shape: `{success, data, errors}`
9. Loading cached raw JSON from `data/raw/` (offline validation demo)

---

## By the end, viewers will learn

- How to define Pydantic v2 models for real API responses
- When to use `field_validator` vs just type hints
- How to validate nested JSON without manual `if` chains
- How to handle API error wrappers gracefully
- The v2 rule: **`model_validate`**, never `parse_obj`
- How to run `python src/validator.py` on cached or live data

---

## Setup required

| Requirement | Notes |
|-------------|-------|
| Completed Video 1 | Or use sample JSON in `data/raw/` |
| `pydantic==2.6.0` | In `requirements.txt` |
| Optional: API key | Only if fetching live data |

```bash
cd dataflow-py/video-02-validator
source .venv/bin/activate
pip install -r requirements.txt
python src/validator.py    # uses latest data/raw/ if present
```

---

## On-screen demo flow

1. Open raw JSON from Video 1 — point at nested `hourly` block
2. Create/walk through `OpenMeteoResponse`, `OpenMeteoHourly`, `RestCountry`
3. Show `field_validator` on `time` array and `timezone`
4. Run `python src/validator.py` — success output
5. Break a field in JSON (or show bad payload) — show `ValidationError`
6. Show REST Countries deprecation wrapper and our `_unwrap_rest_countries_payload`

---

## Rough script

### Intro (0:00–1:30)
"In Video 1 we ingested raw JSON. Today we ask: **is this JSON even usable?** Validation is not optional on real teams. It's the contract between the outside world and your code."

### Why Pydantic (1:30–5:00)
"You could write 200 lines of `if 'latitude' in data`. You won't. You'll use Pydantic."

"Pydantic v2 — important — use `model_validate`. If you learned `parse_obj` from an old tutorial, forget it. v2 syntax only."

### Models walkthrough (5:00–14:00)
"`OpenMeteoHourly` — nested model for the hourly block. Lists for temperature, humidity, precipitation, wind."

"`field_validator` — we check arrays aren't empty. We sample-check `time` strings are ISO-like. This catches API shape changes early."

"`RestCountry` — we only model fields we need: `cca2`, `name.common`, `region`, `population`. Resume-friendly subset, not the entire API."

"`Optional` on `cca2` and `region` — some records are messy. Optional means the pipeline doesn't crash on missing data."

### Error handling (14:00–17:00)
"Wrap validation in try/except `ValidationError`. Print the error — Pydantic tells you exactly which field failed."

"REST Countries v5 sometimes returns `{success: false, errors: [...]}`. We detect that and fail fast with a clear message."

### Live run (17:00–20:00)
```bash
python src/validator.py
```
"If you have files in `data/raw/`, we load those first — no API call needed. That's how you debug validation without burning API quota."

### Wrap (20:00–23:00)
"Validated data is typed Python objects. Next video: we **transform** those into clean tables with pandas."

---

## Things to emphasise

- Validation is a **gate** — nothing downstream runs on bad data
- Pydantic v2 syntax — call out v1 tutorials as outdated
- Show one real `ValidationError` on screen — viewers remember failures

---

## CTA

**Primary:**
> "Break the sample JSON on purpose, fix the model, and comment what field failed you. Tag **#dataflowpy**."

**Secondary:**
- Link to Pydantic v2 docs in description
- Subscribe for Video 3 (pandas transformation)
- Star the repo

**Pinned comment:**
```
v2 only: model_validate() ✅  |  parse_obj() ❌
Run: python src/validator.py
```

---

## Teaser for Video 3

> "Validated JSON is still nested. Your database wants flat rows. Next: pure functions, pandas DataFrames, and deduplication — the transform layer."
