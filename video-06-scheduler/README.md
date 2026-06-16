# dataflow-py — Video 6: Scheduler

## What this video covers
- APScheduler `BackgroundScheduler` for periodic jobs
- Running the full pipeline on a 1-hour interval
- Graceful shutdown with signal handling (`SIGINT`, `SIGTERM`)
- Failure alerting via Gmail SMTP using `smtplib`
- Job failure callbacks

## New files introduced in this video
- `src/scheduler.py`

## New concepts introduced in this video
- APScheduler and cron-style scheduling
- Signal handling for graceful shutdown
- SMTP email alerting with `smtplib`
- Job failure callbacks
- Long-running foreground processes

## How to run
```bash
cd dataflow-py/video-06-scheduler
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
docker compose up -d
export RESTCOUNTRIES_API_KEY=your-key-here
python src/scheduler.py
```
Press `Ctrl+C` for graceful shutdown.

## Prerequisites
- Completed Videos 1–5
- Docker + PostgreSQL running
- REST Countries API key for live runs
- Gmail App Password (optional, for failure alerts)

## Common errors and fixes
1. **Scheduler stops immediately** — The script exits right after starting. Fix: add a `while True: time.sleep(1)` loop to keep the process alive.
2. **Gmail auth error** — SMTP login fails. Fix: use a Gmail App Password (not your account password) and ensure 2FA is enabled on your Google account.
3. **Jobs not firing** — Scheduled jobs never run. Fix: verify the interval is set correctly and the scheduler `start()` method was called.

## What's coming in the next video
You'll write pytest tests with mocking to verify every pipeline component works correctly.
