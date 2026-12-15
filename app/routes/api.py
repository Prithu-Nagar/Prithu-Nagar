"""JSON API for the portfolio — the 'it's a real backend' part."""
from flask import Blueprint, jsonify

from .. import models
from ..projects import PROJECTS, project_count

api = Blueprint("api", __name__, url_prefix="/api")


@api.get("/posts")
def list_posts():
    rows = models.Post.query.order_by(models.Post.created_at.desc()).all()
    return jsonify([p.to_dict() for p in rows])


@api.get("/posts/<slug>")
def get_post(slug):
    p = models.Post.query.filter_by(slug=slug).first_or_404()
    return jsonify(p.to_dict())


@api.get("/projects")
def list_projects():
    return jsonify(PROJECTS)


@api.get("/stats")
def stats():
    # No inbox message counts here — that number is deliberately kept
    # off public surfaces (see the homepage stats block for the same rule).
    return jsonify(
        {
            "projects": project_count(),
            "posts": models.Post.query.count(),
            "live_deployments": 1,
            "stack": ["Flask", "SQLAlchemy", "SQLite"],
        }
    )
