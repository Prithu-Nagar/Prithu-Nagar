"""Flask application factory for the Prithu Nagar portfolio."""

import os
from datetime import UTC, datetime

from flask import Flask, jsonify, render_template, request
from flask_migrate import Migrate  # type: ignore[import-untyped]
from markupsafe import Markup, escape
from sqlalchemy import text

from . import content, models
from .config import pick
from .limiter import limiter

# Repo root (project-layout: templates/ and static/ live next to the app package).
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _timeago(dt: datetime, now: datetime) -> str:
    # SQLite round-trips datetimes without tzinfo; treat naive values as UTC.
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    s = max(0, int((now - dt).total_seconds()))
    if s < 60:
        return "just now"
    m = s // 60
    if m < 60:
        return f"{m} min ago"
    h = m // 60
    if h < 24:
        return f"{h} hour{'s' if h > 1 else ''} ago"
    d = h // 24
    if d < 30:
        return f"{d} day{'s' if d > 1 else ''} ago"
    mo = d // 30
    if mo < 12:
        return f"{mo} month{'s' if mo > 1 else ''} ago"
    y = mo // 12
    return f"{y} year{'s' if y > 1 else ''} ago"


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(
        __name__,
        template_folder=os.path.join(_ROOT, "templates"),
        static_folder=os.path.join(_ROOT, "static"),
    )
    cfg = pick(config_name)
    app.config.from_object(cfg)
    # Honor the SECRET_KEY env var set on Render; fall back to a
    # dev-only value locally.
    app.config.setdefault(
        "SECRET_KEY", os.environ.get("SECRET_KEY", "dev-change-me-in-production")
    )
    # Fail fast in production if SECRET_KEY is missing or the dev default.
    if (config_name or os.environ.get("FLASK_CONFIG", "development")) == "production":
        sk = app.config.get("SECRET_KEY", "")
        if not sk or sk == "dev-change-me-in-production":
            raise RuntimeError("SECRET_KEY must be set in production")
    # Fail fast in production: a missing or default SECRET_KEY makes every
    # CSRF token and session cookie forgeable.
    if (config_name or os.environ.get("FLASK_CONFIG", "development")) == "production":
        sk = app.config.get("SECRET_KEY", "")
        if not sk or sk == "dev-change-me-in-production":
            raise RuntimeError("SECRET_KEY must be set in production")

    models.db.init_app(app)
    limiter.init_app(app)
    Migrate(app, models.db)

    # Render (and most PaaS hosts) terminate TLS at a proxy and forward
    # the client address in X-Forwarded-For. Without ProxyFix every request
    # looks like it comes from the proxy's IP, so rate limiting collapses
    # into a single bucket and IP-based logging is wrong.
    from werkzeug.middleware.proxy_fix import ProxyFix  # type: ignore[import-untyped]

    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1)  # type: ignore[assignment]

    # CSRF protection for the contact form. The TestingConfig disables
    # validation so the test client can post forms directly; the global
    # ``csrf_token`` function still renders a hidden field.
    from flask_wtf.csrf import CSRFProtect  # type: ignore[import-untyped]

    CSRFProtect(app)

    from .logging_config import configure_logging
    from .routes.api import api
    from .routes.pages import pages

    app.register_blueprint(api)
    app.register_blueprint(pages)

    # JSON error responses for API routes so unknown API paths never
    # render HTML error pages.
    @app.errorhandler(404)
    def not_found(_e):
        if request.path.startswith("/api"):
            return jsonify({"error": "not found", "path": request.path}), 404
        return render_template("404.html"), 404

    @app.context_processor
    def _ctx():
        return {
            "now": datetime.now(UTC),
            "github": "https://github.com/Prithu-Nagar",
            "linkedin": "https://in.linkedin.com/in/prithu-nagar",
            "x": "https://x.com/prithu_nagar",
            "linktree": "https://linktr.ee/prithunagar",
            "site_base": "https://prithu-nagar.onrender.com",
            "exp": content.EXPERIENCE,
            "edu": content.EDUCATION,
            "certs": content.CERTIFICATIONS,
            "skill_groups": content.SKILL_GROUPS,
            "highlights": content.HIGHLIGHTS,
            "about_paras": content.ABOUT,
        }

    @app.template_filter("timeago")
    def timeago(dt: datetime) -> str:
        return _timeago(dt, datetime.now(UTC))

    @app.template_filter("paragraphs")
    def paragraphs(text: str) -> Markup:
        blocks = [escape(p).strip() for p in (text or "").split("\n\n") if p.strip()]
        return Markup("\n".join(f"<p>{b}</p>" for b in blocks))

    @app.template_filter("reading_time")
    def reading_time(text: str) -> int:
        return max(1, len((text or "").split()) // 200)

    @app.after_request
    def _security_headers(response):
        # Conservative defaults; everything the app serves is same-origin,
        # so no external origins are needed for scripts or styles.
        response.headers.setdefault(
            "Content-Security-Policy",
            (
                "default-src 'self'; "
                "img-src 'self' data:; "
                "style-src 'self' 'unsafe-inline'; "
                "font-src 'self'; "
                "connect-src 'self'; "
                "base-uri 'self'; "
                "form-action 'self'"
            ),
        )
        response.headers.setdefault("X-Frame-Options", "SAMEORIGIN")
        response.headers.setdefault("X-Content-Type-Options", "nosniff")
        response.headers.setdefault(
            "Strict-Transport-Security", "max-age=31536000; includeSubDomains"
        )
        response.headers.setdefault(
            "Referrer-Policy", "strict-origin-when-cross-origin"
        )
        return response

    @app.route("/health")
    def health():
        # Liveness plus a cheap read-only check that the database is
        # reachable, so orchestrators can distinguish "process up" from
        # "process up but broken".
        try:
            models.db.session.execute(text("SELECT 1"))
            return {"status": "ok", "database": True}
        except Exception:  # noqa: BLE001 - health check must never 500 the app
            return {"status": "error", "database": False}, 503

    with app.app_context():
        models.db.create_all()
        models.seed_missing_posts()

    # Structured JSON request logging (Render captures stdout).
    configure_logging(app)

    # Friendly 500 page for unexpected errors.
    @app.errorhandler(500)
    def server_error(_e):
        return render_template("500.html"), 500

    return app


# WSGI entrypoint: `gunicorn app:app` imports this package and grabs `app`.
# (The former top-level `app.py` was shadowed by this `app/` package and
# removed; keep the module-level instance here so `app:app` resolves.)
app = create_app()
