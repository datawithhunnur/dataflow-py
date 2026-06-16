"""Schedules the full pipeline to run hourly using APScheduler BackgroundScheduler.

Handles graceful shutdown via signal handling and failure alerting via Gmail SMTP.
"""
