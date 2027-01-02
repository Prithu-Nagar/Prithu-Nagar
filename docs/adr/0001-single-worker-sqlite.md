# ADR 0001 — Single gunicorn worker with SQLite

**Status:** Accepted (2027-01-02)

## Context

The portfolio is a personal site with a contact form and a small blog. It
deploys on Render's free tier, which allows a limited budget and short
restarts.

## Decision

Run one gunicorn worker and keep state in a local SQLite file
(`sqlite:///portfolio.db` relative to the instance folder).

## Consequences

- **In-memory rate limiting is correct** because all requests for a process
  hit the same worker; with multiple workers they would each keep their own
  counters and the effective limit would be multiplied.
- **Writes are single-threaded per process.** That is fine at this traffic
  level; the contact form is low-frequency.
- **Deploy with one worker.** Changing `--workers` in `Procfile`, the
  Dockerfile or `run.sh` without also switching the limiter to Redis
  silently increases the real rate limit. If you ever need more workers,
  use a shared store (`RATELIMIT_STORAGE_URL=redis://...`) and reconsider
  SQLite for writes.

## Alternatives rejected

- Postgres: more infrastructure than a static-ish personal blog needs.
- Multiple workers: breaks the in-memory limiter model documented above.
