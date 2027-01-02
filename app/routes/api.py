
"""JSON API for the portfolio — the 'it's a real backend' part."""

from flask import Blueprint, jsonify

from .. import models
from ..content import live_deployments
from ..limiter import limiter
from ..projects import PROJECTS, project_count

api = Blueprint("api", __name__, url_prefix="/api")

# Hand-written endpoint catalogue, kept with the routes it describes.
# This is the source of /api/docs — a JSON mirror of the API contract,
# including the limits and error shape that the routes themselves never
# advertise.
_DOCS = {
    "endpoints": [
        {
            "method": "GET",
            "path": "/api/posts",
            "description": "All blog posts, newest first.",
            "item_shape": {
                "title": "str",
                "slug": "str",
                "category": "str",
                "tags": "list[str]",
                "url": "str",
                "created_at": "ISO-8601 (UTC, 'Z')",
            },
            "rate_limit": "60 per hour",
        },
        {
            "method": "GET",
            "path": "/api/posts/<slug>",
            "description": "A single post by slug. 404 with a JSON error body for unknown slugs.",
            "rate_limit": "60 per hour",
        },
        {
            "method": "GET",
            "path": "/api/projects",
            "description": "The project list shown on the Projects page (ids, links, case-page flags).",
            "rate_limit": "60 per hour",
        },
        {
            "method": "GET",
            "path": "/api/stats",
            "description": "Honest counters: project count, post count, live deployments, stack.",
            "rate_limit": "30 per hour",
        },
        {
            "method": "GET",
            "path": "/api/docs",
            "description": "This document.",
            "rate_limit": "none",
        },
    ],
    "errors": {
        "shape": {"error": "str", "path": "str (404s only)"},
        "note": "Requests to /api/* that hit 404/500 get JSON; every other "
        "path renders the HTML error page.",
    },
    "rate_limiting": {
        "store": "in-memory, per client IP (behind Render's load balancer "
        "the X-Forwarded-For client is trusted via ProxyFix)",
        "on_exceed": "HTTP 429",
        "honesty_note": "Counters reset on restart; the service runs a "
        "single worker, so the limit is per process.",
    },
    "content_discovered": {
        "posts": "the 6 seeded articles; categories and tags are editorial "
        "data shipped in the code, not a database column",
        "projects": "defined in app/projects.py — the single source of "
        "truth for project links and case pages",
    },
}


@api.get("/docs")
def docs():
    """Machine-readable API documentation: what exists, what it returns,
    and the limits a client will actually hit."""
    return jsonify(_DOCS)


@api.get("/posts")
@limiter.limit("60 per hour")
def list_posts():
    rows = models.Post.query.order_by(models.Post.created_at.desc()).all()
    return jsonify([p.to_dict() for p in rows])


@api.get("/posts/<slug>")
@limiter.limit("60 per hour")
def get_post(slug):
    p = models.Post.query.filter_by(slug=slug).first_or_404()
    return jsonify(p.to_dict())


@api.get("/projects")
@limiter.limit("60 per hour")
def list_projects():
    return jsonify(PROJECTS)


@api.get("/stats")
@limiter.limit("30 per hour")
def stats():
    # No inbox message counts here — that number is deliberately kept
    # off public surfaces (see the homepage stats block for the same rule).
    return jsonify(
        {
            "projects": project_count(),
            "posts": models.Post.query.count(),
            "live_deployments": live_deployments(),
            "stack": ["Flask", "SQLAlchemy", "SQLite"],
        }
    )
