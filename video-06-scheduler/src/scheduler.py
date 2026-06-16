"""Video 06 — Scheduler.

Runs the full pipeline every hour using APScheduler BackgroundScheduler.

This video introduces:
- BackgroundScheduler
- Graceful shutdown via signal handling
- Failure alerts via Gmail SMTP (smtplib)

Environment variables (no dotenv yet; added in Video 08):
- SMTP_HOST (default: smtp.gmail.com)
- SMTP_PORT (default: 587)
- SMTP_USER (required for alerts)
- SMTP_PASSWORD (Gmail App Password; required for alerts)
- ALERT_EMAIL (where to send alerts; required for alerts)

Run:
    python src/scheduler.py
"""

from __future__ import annotations

import logging
import os
import signal
import smtplib
import time
from email.message import EmailMessage

from apscheduler.schedulers.background import BackgroundScheduler

from logger import setup_logging
from db.writer import run as pipeline_run


log = logging.getLogger(__name__)


def send_failure_email(*, subject: str, body: str) -> None:
    host = os.getenv("SMTP_HOST", "smtp.gmail.com")
    port = int(os.getenv("SMTP_PORT", "587"))
    user = os.getenv("SMTP_USER")
    password = os.getenv("SMTP_PASSWORD")
    to_email = os.getenv("ALERT_EMAIL")

    if not user or not password or not to_email:
        log.warning("SMTP alerting not configured; skipping email")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_email
    msg.set_content(body)

    with smtplib.SMTP(host, port, timeout=30) as server:
        server.starttls()
        server.login(user, password)
        server.send_message(msg)


def run_pipeline_job() -> None:
    log.info("Pipeline job started")
    rc = pipeline_run()
    if rc != 0:
        raise RuntimeError(f"Pipeline returned non-zero exit code: {rc}")
    log.info("Pipeline job finished successfully")


def on_job_error(event) -> None:  # APScheduler event object
    log.error("Scheduled job failed", exc_info=getattr(event, "exception", None))
    ex = getattr(event, "exception", None)
    send_failure_email(
        subject="dataflow-py pipeline failed",
        body=f"Scheduled pipeline run failed.\n\nException: {ex!r}\n",
    )


def run() -> int:
    setup_logging(level=logging.INFO)

    scheduler = BackgroundScheduler()
    job = scheduler.add_job(run_pipeline_job, "interval", hours=1, id="dataflow_pipeline")
    scheduler.add_listener(on_job_error)
    scheduler.start()

    log.info("Scheduler started. Next run at %s", job.next_run_time)

    stop = {"requested": False}

    def _handle_signal(signum, _frame) -> None:
        stop["requested"] = True
        log.info("Received signal %s, shutting down...", signum)

    signal.signal(signal.SIGINT, _handle_signal)
    signal.signal(signal.SIGTERM, _handle_signal)

    try:
        while not stop["requested"]:
            time.sleep(1)
    finally:
        scheduler.shutdown(wait=False)
        log.info("Scheduler stopped")

    return 0


if __name__ == "__main__":
    raise SystemExit(run())
