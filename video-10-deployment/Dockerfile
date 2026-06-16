## Video 10 — Deployment
##
## Multi-stage Docker build with:
## - Small runtime image
## - Non-root user
## - Deterministic dependency install from requirements.txt

FROM python:3.11-slim AS builder

WORKDIR /app

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

COPY requirements.txt .

# Build wheels in builder to keep runtime small
RUN python -m pip install --upgrade pip && \
    python -m pip wheel --wheel-dir /wheels -r requirements.txt


FROM python:3.11-slim AS runtime

WORKDIR /app

ENV PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_NO_CACHE_DIR=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Non-root user
RUN useradd --create-home --shell /usr/sbin/nologin appuser

COPY --from=builder /wheels /wheels
COPY requirements.txt .
RUN python -m pip install --no-index --find-links=/wheels -r requirements.txt && \
    rm -rf /wheels

COPY src ./src
COPY data ./data

RUN chown -R appuser:appuser /app
USER appuser

# Scheduler runs in the foreground; logs go to stdout/stderr for Cloud Logging
CMD ["python", "src/scheduler.py"]
