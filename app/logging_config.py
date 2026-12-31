"""Structured logging for the portfolio service.

One logger ("portfolio") writes JSON lines to stdout, which Render
captures and ships to the log stream. gunicorn already writes access
logs, so werkzeug's per-request logging is silenced in production to
avoid doubling every request line.
"""

import json
import logging
import time

from flask import request

app_logger = logging.getLogger("portfolio")

# Paths whose request lines add noise (asset downloads on every page).
_SKIP_LOG_PREFIXES = ("/static/", "/favicon.ico")


def configure_logging(app) -> None:
    if not app_logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(message)s"))
        app_logger.addHandler(handler)
    app_logger.setLevel(logging.INFO)

    if not app.testing:
        logging.getLogger("werkzeug").setLevel(logging.WARNING)

    @app.before_request
    def _start_timer():
        request_started = time.perf_counter()
        request._t0 = request_started

    @app.after_request
    def _log_request(resp):
        if request.path.startswith(_SKIP_LOG_PREFIXES):
            return resp
        duration_ms = round(
            (time.perf_counter() - getattr(request, "_t0", time.perf_counter())) * 1000,
            2,
        )
        payload = {
            "method": request.method,
            "path": request.path,
            "status": resp.status_code,
            "duration_ms": duration_ms,
            "remote": request.remote_addr or "",
        }
        level = (
            logging.ERROR
            if resp.status_code >= 500
            else (logging.WARNING if resp.status_code >= 400 else logging.INFO)
        )
        app_logger.log(level, json.dumps(payload))
        return resp
