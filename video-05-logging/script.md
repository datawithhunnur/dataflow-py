# Video 5 Script — Logging: Structured Logs Across the Pipeline

**Series:** dataflow-py  
**Suggested length:** 18–25 minutes  
**Folder:** `video-05-logging/`

---

## Hook (first 30 seconds)

> "`print('done')` works in a notebook. In production, when the pipeline fails at 3 AM, nobody is watching your terminal. They read **logs**. Video 5: we rip out `print()` and wire proper structured logging across every module."

---

## What we will discuss

1. Why `print()` is not logging (no levels, no timestamps, no module name)
2. Python standard `logging` module only — no loguru, no third-party
3. `src/logger.py` — `setup_logging()` with format string
4. `logging.getLogger(__name__)` in every module
5. Log levels: DEBUG, INFO, WARNING, ERROR — when to use each
6. Refactoring: `ingestor.py`, `validator.py`, `transformer.py`, `db/writer.py`
7. Tracing a failure using log lines only (demo scenario)
8. `basicConfig` must run before loggers emit

---

## By the end, viewers will learn

- Central logging setup vs per-module loggers
- The `__name__` pattern for knowing **which file** logged what
- Structured format: timestamp + level + module + message
- How to grep logs to follow pipeline stages
- Why teams standardise on stdlib logging (no extra deps)

---

## Setup required

```bash
cd dataflow-py/video-05-logging
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d   # for full db/writer run
python src/ingestor.py   # observe logs
python src/db/writer.py  # full pipeline with logs
```

---

## On-screen demo flow

1. Before/after: `print()` vs log output side by side
2. Open `src/logger.py` — show `DEFAULT_LOG_FORMAT`
3. Show `log = logging.getLogger(__name__)` in ingestor
4. Run `python src/db/writer.py` — scroll through INFO lines
5. Trigger a validation failure — show ERROR with context
6. Mention duplicate logs bug (basicConfig called twice)

---

## Rough script

### Intro (0:00–2:00)
"Every file in our pipeline now does real work. When it breaks, you need observability. Logging is the cheapest observability you have."

"We use Python's **standard library only**. No loguru. No structlog. What you learn here transfers to every Python job."

### logger.py (2:00–6:00)
"`setup_logging()` calls `logging.basicConfig` once with a format string."

"`%(asctime)s %(levelname)s %(name)s - %(message)s` — timestamp, severity, module path, message. This is what SREs expect."

### Refactor pattern (6:00–12:00)
"In each module: `log = logging.getLogger(__name__)`. Replace `print` with `log.info`, errors with `log.error` or `log.exception`."

"`log.exception` inside except block — automatically includes traceback. Use it."

"Entry points call `setup_logging()` first — ingestor, validator, writer, scheduler later."

### Demo trace (12:00–17:00)
Run writer. Read logs aloud:
- "Loading latest raw JSON"
- "Validating"
- "Transforming"
- "Writing to Postgres"
- "Done weather_attempted=..."

"Pretend it's 2 AM. You have only this log file. Can you tell where it failed? That's the bar."

### Common errors (17:00–19:00)
- No output → `basicConfig` not called
- Only WARNING+ → set `level=logging.INFO` or DEBUG
- Duplicate lines → basicConfig called multiple times

### Wrap (19:00–22:00)
"Logging is in. Video 6: run this entire pipeline **every hour** automatically with APScheduler."

---

## Things to emphasise

- stdlib logging = interview-safe answer
- `__name__` shows exact module in multi-file projects
- `log.exception` for failures

---

## CTA

**Primary:**
> "Run `python src/db/writer.py` and paste your favourite log line in the comments."

**Secondary:**
- Subscribe for scheduler + email alerts

**Pinned comment:**
```
Pattern: log = logging.getLogger(__name__)
Never print() in production pipelines.
```

---

## Teaser for Video 6

> "Next: APScheduler, graceful shutdown, and Gmail SMTP alerts when the job fails. Your laptop becomes a cron server — then we containerise it."
