# Video 6 Script — Scheduler: APScheduler + Email Alerts

**Series:** dataflow-py  
**Suggested length:** 22–30 minutes  
**Folder:** `video-06-scheduler/`

---

## Hook (first 30 seconds)

> "A pipeline that only runs when you press Enter is a script. A pipeline that runs every hour, survives Ctrl+C, and emails you when it breaks — that's a **job**. Video 6: we automate dataflow-py with APScheduler."

---

## What we will discuss

1. Why cron exists — and when Python `APScheduler` is enough
2. `BackgroundScheduler` vs blocking scheduler
3. `add_job(run_pipeline_job, 'interval', hours=1)`
4. Wiring `db.writer.run` as the scheduled job
5. Keeping process alive: `while True: time.sleep(1)` loop
6. Graceful shutdown: `SIGINT` / `SIGTERM` → `scheduler.shutdown()`
7. Job failure listener — `on_job_error`
8. Gmail SMTP alerts via `smtplib` (App Password, not account password)
9. Environment variables for SMTP (Video 8 moves these to `.env`)

---

## By the end, viewers will learn

- How to schedule Python functions on an interval
- Foreground long-running processes (required for Docker later)
- Signal handling basics in Python
- Sending alert emails with `smtplib` + `starttls`
- Failure callbacks — who gets notified when jobs die
- Optional vs required SMTP config

---

## Setup required

```bash
cd dataflow-py/video-06-scheduler
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
export RESTCOUNTRIES_API_KEY=your-key-here

# Optional email alerts:
export SMTP_USER=your@gmail.com
export SMTP_PASSWORD=your-gmail-app-password
export ALERT_EMAIL=your@gmail.com

python src/scheduler.py
# Ctrl+C to stop
```

Gmail: enable 2FA → create App Password in Google Account settings.

---

## On-screen demo flow

1. Architecture diagram: scheduler → pipeline → postgres
2. Walk `src/scheduler.py` — job, listener, signal handlers
3. Start scheduler — show "Next run at ..."
4. Optionally shorten interval for demo (mention only — don't commit change)
5. Simulate failure (bad API key) — show error log + email skip/warning
6. Ctrl+C — show graceful shutdown logs

---

## Rough script

### Intro (0:00–2:00)
"Videos 1–5 built a pipeline. Video 6 makes it **run without you**."

"In companies, this might be Airflow, Dagster, or cloud schedulers. The concepts are identical: trigger, retry, alert. APScheduler teaches the concepts locally."

### APScheduler (2:00–10:00)
"`BackgroundScheduler` — jobs run in a thread pool. Main thread stays alive."

"`scheduler.add_job(run_pipeline_job, 'interval', hours=1)` — every hour, run our full writer pipeline."

"`run_pipeline_job` calls `pipeline_run()` from `db.writer`. Non-zero exit → raise `RuntimeError` so the listener fires."

"The `while True: sleep(1)` loop — without it, script exits immediately. Classic beginner bug."

### Signals (10:00–14:00)
"`signal.SIGINT` — Ctrl+C. `SIGTERM` — Docker stop. We set a flag, exit loop, `scheduler.shutdown()`."

"Graceful shutdown matters in containers. Video 10 we'll deploy this."

### Email alerts (14:00–18:00)
"`send_failure_email` uses `smtplib`. Gmail requires App Password — not your normal password."

"If SMTP not configured, we log a warning and skip — pipeline still runs."

### Live demo (18:00–22:00)
```bash
python src/scheduler.py
```
Show next run time. Ctrl+C. Clean exit.

### Wrap (22:00–25:00)
"It runs on a schedule. But does it **work**? Video 7: pytest."

---

## Things to emphasise

- Foreground process = Cloud Run requirement later
- App Password demo (blur on screen)
- Fail loud — raise on non-zero pipeline return

---

## CTA

**Primary:**
> "Run the scheduler for one cycle. Comment **'scheduled'** when you see the job complete."

**Secondary:**
- Link to Gmail App Password setup
- Subscribe for testing episode

**Pinned comment:**
```
python src/scheduler.py
Ctrl+C = graceful shutdown
SMTP optional but recommended
```

---

## Teaser for Video 7

> "Next: pytest, mocks, and coverage. We'll test the ingestor without hitting real APIs — the skill that separates script kiddies from engineers."
