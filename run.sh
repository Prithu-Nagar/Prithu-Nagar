#!/usr/bin/env bash
# Render / Heroku-style entrypoint.
# Dependencies are installed at build time (see Dockerfile) — not on every
# boot — so restarts stay fast and don't depend on PyPI being reachable.
exec gunicorn --bind 0.0.0.0:"${PORT:-5000}" app:app
