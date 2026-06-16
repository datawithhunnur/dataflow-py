# Video 7 Script — Testing: pytest + Mocks + Coverage

**Series:** dataflow-py  
**Suggested length:** 25–35 minutes  
**Folder:** `video-07-testing/`

---

## Hook (first 30 seconds)

> "You've built a pipeline. It works on your machine. It worked yesterday. Today the API changed and nobody noticed until the dashboard was wrong. **Tests** are how teams sleep at night. Video 7: pytest, mocks, and coverage — no real API calls."

---

## What we will discuss

1. Why data pipelines need tests (not optional on real teams)
2. pytest basics — discovery, `assert`, `pytest -v`
3. `tests/conftest.py` — shared fixtures, `sys.path` for `src/`
4. Mocking HTTP with `pytest-mock` / `mocker.patch`
5. Patch **where used**, not where defined
6. Testing Pydantic validation — success + `ValidationError`
7. Testing pure transform functions (`transform_open_meteo_rows`)
8. `pytest-cov` — `--cov=src --cov-report=term-missing`
9. What to test vs what not to over-test

---

## By the end, viewers will learn

- How to structure tests mirroring `src/` modules
- How to mock `session.get` without calling real APIs
- How to test validators with dict fixtures
- How to test transformers without pandas import issues (pure row functions)
- How to read a coverage report and find gaps
- Run command: `pytest -v --cov=src --cov-report=term-missing`

---

## Setup required

```bash
cd dataflow-py/video-07-testing
source .venv/bin/activate
pip install -r requirements.txt
pytest -v --cov=src --cov-report=term-missing
```

No Docker, no API key, no network needed for tests.

---

## On-screen demo flow

1. Show `tests/` folder structure
2. Walk `test_ingestor.py` — `DummyResponse`, mock patch
3. Walk `test_validator.py` — valid + invalid payloads
4. Walk `test_transformer.py` — row functions, dedupe test
5. Run pytest — green bar
6. Run coverage — explain missing lines honestly
7. Show one intentional test failure — fix it live

---

## Rough script

### Intro (0:00–2:00)
"If it's not tested, it's not production code. Harsh but true for data teams."

"We test without network. No API quota burned. CI runs in seconds."

### conftest.py (2:00–5:00)
"`sys.path.insert(0, 'src')` — so `import ingestor` works from project root."

"`monkeypatch` cleans env vars — tests stay deterministic."

### Mocking ingestor (5:00–12:00)
"`DummyResponse` mimics requests response — status_code, json(), raise_for_status."

"`mocker.patch.object(session, 'get', return_value=DummyResponse(...))`"

"Golden rule: patch where the name is **used** — `ingestor.fetch_json` path, not requests library globally."

### Validator tests (12:00–16:00)
"Happy path: minimal valid Open-Meteo dict."

"Sad path: empty hourly arrays → `ValidationError`."

"REST Countries wrapper: `{success: true, data: [...]}` — test real API shape."

### Transformer tests (16:00–20:00)
"`transform_open_meteo_rows` — pure Python list of dicts. No pandas in test import path — faster, fewer env issues."

"Dedupe test: two India rows with same `cca2` → one output row."

### Coverage (20:00–24:00)
```bash
pytest -v --cov=src --cov-report=term-missing
```
"Coverage isn't a vanity metric. It shows which modules have zero tests. Aim for meaningful tests, not 100% theatre."

### Wrap (24:00–27:00)
"Tests pass. Video 8: hardcoded values die — **config and secrets** with pydantic-settings."

---

## Things to emphasise

- Mock external I/O, test your logic
- Pure functions = easy tests (callback to Video 3)
- pytest is the industry default for Python

---

## CTA

**Primary:**
> "Run pytest locally. Comment your coverage percentage — friendly competition in the comments."

**Secondary:**
- Share repo test folder link
- Subscribe for config video

**Pinned comment:**
```
pytest -v --cov=src --cov-report=term-missing
9 tests, 0 network calls
```

---

## Teaser for Video 8

> "Next: `.env`, `python-dotenv`, and pydantic-settings. No more secrets in source code. Fail fast when config is wrong."
