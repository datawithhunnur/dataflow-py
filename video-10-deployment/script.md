# Video 10 Script — Deployment: Docker + Google Cloud Run

**Series:** dataflow-py  
**Suggested length:** 30–40 minutes  
**Folder:** `video-10-deployment/`

---

## Hook (first 30 seconds)

> "Ten videos. One pipeline. Ingest, validate, transform, load, log, schedule, test, configure, optimise. Video 10 is the finale: **containerise it, deploy it, and put it on your resume.** This is what 'production-ready' actually means."

**Visual hook:** Local terminal → Docker → Cloud Run URL → Cloud Logging.

---

## What we will discuss

1. Why containers — "works on my machine" → "works everywhere"
2. Multi-stage `Dockerfile` — builder stage + slim runtime
3. Wheel install pattern — smaller images, faster deploys
4. Non-root user `appuser` — security baseline
5. `docker-compose.yml` — `app` + `postgres` services
6. Scheduler as **foreground** CMD — container stays alive
7. Environment variables via `.env` / `env_file`
8. `docker compose up --build` — local production simulation
9. Google Cloud Run deploy with `gcloud run deploy --source .`
10. Setting env vars in Cloud Run (`--set-env-vars`)
11. Viewing logs in Google Cloud Logging
12. Series recap — what you built in 10 videos

---

## By the end, viewers will learn

- How to write a production-style Python Dockerfile
- Multi-stage builds and why they matter
- Running full stack locally with docker-compose
- Deploying a containerised Python service to Cloud Run
- Managing secrets as env vars in cloud (not in image layers)
- How to debug "container exits immediately" (background vs foreground)
- A complete portfolio project narrative for interviews

---

## Setup required

| Requirement | Notes |
|-------------|-------|
| Docker Desktop | Build + compose |
| Google Cloud account | Billing enabled for Cloud Run |
| `gcloud` CLI | Installed + `gcloud auth login` |
| Cloud Run API | Enabled in GCP project |
| `.env` configured | API key, DATABASE_URL (Cloud SQL or external for prod) |

```bash
cd dataflow-py/video-10-deployment
cp .env.example .env
docker compose up --build
```

Cloud Run (example):
```bash
gcloud run deploy dataflow-py --source . --region asia-south1 \
  --set-env-vars "RESTCOUNTRIES_API_KEY=...,DATABASE_URL=..."
```

**Note for recording:** For local demo, postgres in compose is enough. For Cloud Run, mention managed Postgres / Cloud SQL as production follow-up (don't need to fully provision on camera).

---

## On-screen demo flow

1. Series recap montage (30 sec) — folder structure video-01 → video-10
2. Walk `Dockerfile` — builder, runtime, USER appuser, CMD
3. Walk `docker-compose.yml` — app depends_on postgres healthcheck
4. `docker compose up --build` — show logs streaming
5. Verify scheduler "Next run at" in container logs
6. `gcloud` deploy (or pre-recorded if billing concern)
7. Cloud Run console — revision, env vars, logs
8. Resume / interview talking points

---

## Rough script

### Intro (0:00–3:00)
"We started with `requests.get`. We end with a container on Google Cloud."

"Recap in 60 seconds:"
- V1 ingest → V2 validate → V3 transform → V4 Postgres
- V5 logging → V6 scheduler → V7 pytest
- V8 config → V9 async → V10 deploy

"This is **dataflow-py**. Same repo, ten cumulative folders."

### Dockerfile (3:00–12:00)
"Stage one **builder**: install wheels into `/wheels`."

"Stage two **runtime**: python 3.11-slim, copy wheels, pip install offline."

"`USER appuser` — never run production as root. Security interview question answered."

"`CMD python src/scheduler.py` — foreground process. Container stays up. Background daemon = instant exit."

### docker-compose (12:00–18:00)
"Postgres service with healthcheck."

"App service: `build: .`, `env_file: .env`, depends on healthy postgres."

```bash
docker compose up --build
```
"Two containers. Scheduler logs in app container. This is local prod simulation."

### Cloud Run (18:00–28:00)
"Cloud Run: serverless containers. Pay per request — for always-on scheduler, mention min instances or compare to GKE if asked in comments."

```bash
gcloud run deploy dataflow-py --source . --region asia-south1
```

"`--set-env-vars` — same variables as `.env`, never bake secrets into image."

"Cloud Logging — same log format from Video 5, now in GCP console."

### Interview segment (28:00–32:00)
"How to describe this project:"
- Built end-to-end ETL pipeline in Python
- Pydantic validation, SQLAlchemy 2.0, APScheduler
- pytest with mocks, pydantic-settings config
- Async I/O optimisation, Docker, Cloud Run deploy

"That's a data engineering **foundation** project for junior roles."

### Finale (32:00–35:00)
"Series complete. Fork the repo. Extend it — add Airflow, add dbt, add a dashboard. The skeleton is yours."

---

## Things to emphasise

- Foreground CMD for scheduler
- Non-root user
- Secrets in env, not in Dockerfile
- asia-south1 region — relatable for India audience
- Honest note: production would use managed DB, secrets manager, CI/CD

---

## CTA (series finale — strongest)

**Primary CTA:**
> "Deploy it — or run `docker compose up --build` locally — and comment **'dataflow-py complete'**. I'll feature the best GitHub forks in a community post."

**Secondary CTAs:**
- Star the full repo
- Share the playlist with someone in final-year BTech
- Download resume bullet template from description
- Poll: "What series next? Airflow / dbt / Kafka"

**Pinned comment:**
```
🎓 10 videos. 1 pipeline. Portfolio-ready.
Repo: [link]
docker compose up --build
gcloud run deploy ...
Tag me when you ship it.
```

---

## Series closing hook (use as last 15 seconds)

> "Tutorials teach syntax. This series taught **workflow**. Ingest raw, validate hard, transform clean, load idempotent, log everything, schedule reliably, test without mercy, configure properly, profile before optimising, deploy for real. That's dataflow-py. See you in the next series."

---

## Optional bonus content (description / community tab)

- Resume bullet points (copy-paste)
- Architecture diagram PNG
- LinkedIn post template
- "What I'd add in v2" — migrations (Alembic), CI with GitHub Actions, Secret Manager
