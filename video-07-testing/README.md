# dataflow-py — Video 7: Testing

## What this video covers
- Writing pytest tests for existing pipeline code
- Mocking API calls with pytest-mock
- Testing Pydantic validation success and failure cases
- Testing transformer pure functions in isolation
- Using `conftest.py` and shared fixtures
- Generating a pytest-cov coverage report

## New files introduced in this video
- `tests/conftest.py`
- `tests/test_ingestor.py`
- `tests/test_validator.py`
- `tests/test_transformer.py`

## New concepts introduced in this video
- pytest test discovery and assertions
- Fixtures and `conftest.py`
- Mocking with `mocker.patch`
- Patching import paths (where used, not where defined)
- Testing `ValidationError` cases
- Code coverage with pytest-cov

## How to run
```bash
cd dataflow-py/video-07-testing
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v --cov=src --cov-report=term-missing
```

## Prerequisites
- Completed Videos 1–6
- pytest dependencies from `requirements.txt`

## Common errors and fixes
1. **ModuleNotFoundError in tests** — pytest cannot import `src`. Fix: run pytest from the project root (the video folder) and ensure `src/__init__.py` exists.
2. **Mock not working** — Patched function still calls the real API. Fix: patch the import path where the function is *used*, not where it is *defined*.
3. **Coverage shows 0%** — Coverage report is empty. Fix: use `--cov=src` flag and ensure test files are in the `tests/` directory.

## What's coming in the next video
You'll move all hardcoded values to environment variables with pydantic-settings for type-safe configuration.
