"""HTML page routes."""
from flask import Blueprint, Response, abort, flash, redirect, render_template, request

from .. import content, models
from ..projects import PROJECTS, get_project, project_count

pages = Blueprint("pages", __name__)

ROBOTS_TXT = """\
User-agent: *
Allow: /
Disallow: /api/stats

Sitemap: https://prithu-nagar.onrender.com/sitemap.xml
"""


@pages.route("/")
def index():
    posts = models.Post.query.order_by(models.Post.created_at.desc()).limit(4).all()
    stats = {
        "projects": project_count(),
        "posts": models.Post.query.count(),
        "live_deployments": 1,
    }
    return render_template(
        "index.html",
        projects=content.featured_projects(),
        all_projects=PROJECTS,
        posts=posts,
        stats=stats,
        active="home",
    )


@pages.route("/projects")
def projects_page():
    return render_template("projects.html", projects=PROJECTS, active="projects")


@pages.route("/projects/<slug>")
def project_detail(slug):
    project = get_project(slug)
    if project is None or (not project.get("case") and not project.get("case_redirect")):
        abort(404)
    return render_template("project.html", project=project, active="projects")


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
            return render_template("contact.html", active="contact", errors=errors)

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
        kind = " (project collaboration)" if is_project else ""
        flash(
            f"Thanks, {name} — your message{kind} is saved. I'll reply to {email}.",
            "ok",
        )
        return redirect(request.url)

    return render_template("contact.html", active="contact")


@pages.route("/robots.txt")
def robots_txt():
    return Response(ROBOTS_TXT, mimetype="text/plain")


@pages.route("/sitemap.xml")
def sitemap():
    base = "https://prithu-nagar.onrender.com"
    slugs = [p.slug for p in models.Post.query.all()]
    urls = [
        f"{base}/",
        f"{base}/projects",
        *[f"{base}/projects/{p['id']}" for p in PROJECTS if p.get("case") or p.get("case_redirect")],
        f"{base}/blog",
        *[f"{base}/blog/{s}" for s in slugs],
        f"{base}/contact",
        f"{base}/health",
    ]
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(
            f"<url><loc>{u}</loc>"
            f"<changefreq>weekly</changefreq></url>"
            for u in urls
        )
        + "</urlset>"
    )
    return Response(xml, mimetype="application/xml")
