# ADR 0002 — In-memory rate limiter (single-worker constraint)

**Status:** Accepted (2027-01-02)

## Context

`app/limiter.py` configures Flask-Limiter with `storage_uri="memory://"`.

## Decision

Use the in-memory store, and run a single worker (see ADR 0001). The limit
is per-process, which is only equivalent to per-client when there is one
process.

## Consequences

- Behind Render's load balancer, `ProxyFix` must be applied so the real
  client IP is used (`app/__init__.py`); otherwise every request shares the
  proxy IP's bucket and the limit is global.
- Free-tier restarts reset counters. That is accepted behaviour.
- If the deployment ever scales horizontally, move to a shared store
  (`redis://`) and update this ADR.

## Alternatives rejected

- Redis now: adds a dependency and cost the free tier does not need.
- Disabling limiting: the contact form is public and spammable.
