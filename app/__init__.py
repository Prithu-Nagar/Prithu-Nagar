"""Flask application factory for the Prithu Nagar portfolio."""
import os
from datetime import datetime

from flask import Flask, render_template
from markupsafe import Markup, escape

from . import content, models

# Repo root (project-layout: templates/ and static/ live next to the app package).
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _timeago(dt: datetime, now: datetime) -> str:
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


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder=os.path.join(_ROOT, "templates"),
        static_folder=os.path.join(_ROOT, "static"),
    )
    app.config.update(
        # Honor the SECRET_KEY env var set on Render; fall back to a
        # dev-only value locally.
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev-change-me-in-production"),
        SQLALCHEMY_DATABASE_URI="sqlite:///portfolio.db",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    models.db.init_app(app)

    from .routes.api import api
    from .routes.pages import pages

    app.register_blueprint(api)
    app.register_blueprint(pages)

    @app.context_processor
    def _ctx():
        return {
            "now": datetime.utcnow(),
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
        return _timeago(dt, datetime.utcnow())

    @app.template_filter("paragraphs")
    def paragraphs(text: str) -> Markup:
        blocks = [escape(p).strip() for p in (text or "").split("\n\n") if p.strip()]
        return Markup("\n".join(f"<p>{b}</p>" for b in blocks))

    @app.template_filter("reading_time")
    def reading_time(text: str) -> int:
        return max(1, len((text or "").split()) // 200)

    @app.errorhandler(404)
    def not_found(_e):
        return render_template("404.html"), 404

    @app.route("/healthz")
    def healthz():
        return {"status": "ok"}

    with app.app_context():
        models.db.create_all()
        models.seed_if_empty()

    return app


# WSGI entrypoint: `gunicorn app:app` imports this package and grabs `app`.
# (The former top-level `app.py` was shadowed by this `app/` package and
# removed; keep the module-level instance here so `app:app` resolves.)
app = create_app()
