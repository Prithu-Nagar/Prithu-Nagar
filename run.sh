#!/usr/bin/env bash
# Render / Heroku-style entrypoint.
pip install --no-cache-dir -r requirements.txt
gunicorn --bind 0.0.0.0:"${PORT:-5000}" app:app
