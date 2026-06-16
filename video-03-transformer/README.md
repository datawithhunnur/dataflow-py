# dataflow-py — Video 3: Transformer

## What this video covers
- Normalising nested dictionaries into flat records
- Deduplication logic for repeated entries
- Unit conversion as pure functions
- Introduction to pandas DataFrames
- Separating transform logic from ingest logic

## New files introduced in this video
- `src/transformer.py`

## New concepts introduced in this video
- Pure functions (no side effects)
- Data normalisation
- pandas `DataFrame`
- Deduplication strategies
- Separation of concerns

## How to run
```bash
cd dataflow-py/video-03-transformer
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/transformer.py
```
Uses latest files in `data/raw/` if present; otherwise fetches live (API key required).

## Prerequisites
- Completed Videos 1–2
- Sample or cached JSON in `data/raw/` recommended

## Common errors and fixes
1. **KeyError on missing field** — Accessing a dict key that doesn't exist. Fix: use `dict.get("key", default)` instead of `dict["key"]`.
2. **pandas SettingWithCopyWarning** — Modifying a filtered DataFrame slice. Fix: call `.copy()` after filtering before making changes.
3. **ModuleNotFoundError: pandas** — pandas not installed. Fix: run `pip install -r requirements.txt`.

## What's coming in the next video
You'll persist clean records to a PostgreSQL database using SQLAlchemy 2.0.
