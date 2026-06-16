"""Video 06 — Scheduler (refactored to use config in Video 08).

Run:
    cp .env.example .env
    # fill values
    python src/scheduler.py
"""

from __future__ import annotations

import logging
import signal
import smtplib
import time
from email.message import EmailMessage

from apscheduler.schedulers.background import BackgroundScheduler

from config import get_settings
from db.writer import run as pipeline_run
from logger import setup_logging


log = logging.getLogger(__name__)


def send_failure_email(*, subject: str, body: str) -> None:
    s = get_settings()
    if not s.smtp_user or not s.smtp_password or not s.alert_email:
        log.warning("SMTP alerting not configured; skipping email")
        return

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = s.smtp_user
    msg["To"] = s.alert_email
    msg.set_content(body)

    with smtplib.SMTP(s.smtp_host, s.smtp_port, timeout=30) as server:
        server.starttls()
        server.login(s.smtp_user, s.smtp_password)
        server.send_message(msg)


def run_pipeline_job() -> None:
    log.info("Pipeline job started")
    rc = pipeline_run()
    if rc != 0:
        raise RuntimeError(f"Pipeline returned non-zero exit code: {rc}")
    log.info("Pipeline job finished successfully")


def on_job_error(event) -> None:
    ex = getattr(event, "exception", None)
    log.error("Scheduled job failed: %r", ex)
    send_failure_email(
        subject="dataflow-py pipeline failed",
        body=f"Scheduled pipeline run failed.\n\nException: {ex!r}\n",
    )


def run() -> int:
    s = get_settings()
    setup_logging(level=getattr(logging, s.log_level.upper(), logging.INFO))

    scheduler = BackgroundScheduler()
    job = scheduler.add_job(
        run_pipeline_job,
        "interval",
        hours=s.scheduler_interval_hours,
        id="dataflow_pipeline",
    )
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
