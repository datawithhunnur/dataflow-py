# dataflow-py — Video 2: Validator

## What this video covers
- Building Pydantic v2 models for API responses
- Using `field_validator` for custom validation rules
- Handling `Optional` fields for missing data
- Validating nested JSON structures
- Catching and handling `ValidationError`

## New files introduced in this video
- `src/validator.py`

## New concepts introduced in this video
- Pydantic v2 `BaseModel`
- `model_validate` (not v1 `parse_obj`)
- `field_validator` decorator
- `Optional` type hints
- `ValidationError` exception handling

## How to run
```bash
cd dataflow-py/video-02-validator
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Option A: validate cached JSON (offline)
python src/validator.py

# Option B: fetch fresh data first
export RESTCOUNTRIES_API_KEY=your-key-here
python src/ingestor.py
python src/validator.py
```

## Prerequisites
- Completed Video 1 (or sample JSON in `data/raw/`)
- Virtual environment with dependencies installed

## Common errors and fixes
1. **ValidationError on missing field** — A required field is absent in the API response. Fix: mark the field as `Optional` or provide a default value.
2. **v1 vs v2 syntax confusion** — Using deprecated Pydantic v1 methods. Fix: always use `model_validate()` instead of `parse_obj()`.
3. **ModuleNotFoundError: pydantic** — Pydantic not installed. Fix: run `pip install -r requirements.txt` to install the new dependency.

## What's coming in the next video
You'll transform and normalise the validated data using pure Python functions and pandas.
