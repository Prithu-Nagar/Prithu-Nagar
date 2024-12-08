"""HTML page routes."""
from flask import Blueprint, flash, redirect, render_template, request

from .. import models
from ..projects import PROJECTS, project_count

pages = Blueprint("pages", __name__)


@pages.route("/")
def index():
    posts = models.Post.query.order_by(models.Post.created_at.desc()).limit(4).all()
    stats = {
        "projects": project_count(),
        "posts": models.Post.query.count(),
        "messages": models.ContactMessage.query.count(),
        "live_deployments": 1,
    }
    return render_template(
        "index.html", projects=PROJECTS, posts=posts, stats=stats, active="home"
    )


@pages.route("/projects")
def projects_page():
    return render_template("projects.html", projects=PROJECTS, active="projects")


@pages.route("/blog")
def blog():
    posts = models.Post.query.order_by(models.Post.created_at.desc()).all()
    return render_template("blog.html", posts=posts, active="blog")


@pages.route("/blog/<slug>")
def post(slug):
    p = models.Post.query.filter_by(slug=slug).first_or_404()
    return render_template("post.html", post=p, active="blog")


@pages.route("/contact", methods=["GET", "POST"])
def contact():
    total = models.ContactMessage.query.count()

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        message = request.form.get("enquiry", "").strip()
        is_project = "project" in request.form

        errors = []
        if not name:
            errors.append("Please tell me your name.")
        if "@" not in email or "." not in email:
            errors.append("Please provide a valid email address so I can reply.")
        if not message:
            errors.append("Please write a short message.")

        if errors:
            for e in errors:
                flash(e, "error")
            return render_template(
                "contact.html", active="contact", errors=errors, total=total
            )

        models.db.session.add(
            models.ContactMessage(
                name=name,
                email=email,
                phone=phone,
                is_project=is_project,
                message=message,
            )
        )
        models.db.session.commit()
        total += 1
        kind = " (project collaboration)" if is_project else ""
        flash(
            f"Thanks, {name} — your message{kind} is saved. I'll reply to {email}.",
            "ok",
        )
        return redirect(request.url)

    return render_template("contact.html", active="contact", total=total)
