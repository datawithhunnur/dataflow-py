# dataflow-py — Video 10: Deployment

## What this video covers
- Writing a production Dockerfile with multi-stage build
- Running as a non-root container user
- docker-compose with both app and postgres services
- Deploying to Google Cloud Run via `gcloud` CLI
- Setting environment variables in Cloud Run
- Viewing logs in Google Cloud Logging

## New files introduced in this video
- `Dockerfile`

## New concepts introduced in this video
- Docker multi-stage builds
- Non-root container users for security
- Google Cloud Run serverless deployment
- `gcloud` CLI for deployment
- Google Cloud Logging for production observability
- Production environment variable management

## How to run
```bash
cd dataflow-py/video-10-deployment
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up --build
```

Cloud Run deploy:
```bash
gcloud run deploy dataflow-py --source . --region asia-south1 \
  --set-env-vars "RESTCOUNTRIES_API_KEY=...,DATABASE_URL=..."
```

## Prerequisites
- Completed Videos 1–9
- Docker and Docker Compose
- Google Cloud account + `gcloud` CLI (for Cloud Run deploy)

## Common errors and fixes
1. **Container exits immediately** — The app container stops right after starting. Fix: the scheduler must run as a foreground process, not a background daemon.
2. **Env vars missing in Cloud Run** — Pipeline fails with config errors in production. Fix: set variables via `--set-env-vars` flag or the Cloud Run console.
3. **Permission denied in container** — Non-root user cannot write files. Fix: ensure the Dockerfile sets correct ownership on writable directories.

## What's coming in the next video
Congratulations — you've built a production-style data pipeline from scratch. Put it on your resume and keep iterating!
