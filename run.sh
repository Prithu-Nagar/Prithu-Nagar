#!/usr/bin/env bash
# Render / Heroku-style entrypoint.
pip install --no-cache-dir -r requirements.txt
python app.py
