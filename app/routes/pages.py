"""HTML page routes."""


import re

from flask import (
    Blueprint,
    Response,
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
)

from .. import models
from ..content import live_deployments
from ..limiter import limiter
from ..projects import PROJECTS, featured_projects, get_project, project_count

pages = Blueprint("pages", __name__)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]{2,}$")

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
        "live_deployments": live_deployments(),
    }
    return render_template(
        "index.html",
        projects=featured_projects(),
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
    if project is None or (
        not project.get("case") and not project.get("case_redirect")
    ):
        abort(404)
    return render_template("project.html", project=project, active="projects")


@pages.route("/blog")
def blog():
    q = models.Post.query.order_by(models.Post.created_at.desc())
    tag = request.args.get("tag", "").strip()
    posts = q.all()
    if tag:
        # Tags live in the POST_TAGS data map (no DB column), so filtering
        # happens here in Python — the same zero-migration pattern as
        # categories. Unknown tags simply show an empty list.
        posts = [p for p in posts if tag in p.tags]
    all_tags = sorted({t for p in models.Post.query.all() for t in p.tags})
    return render_template(
        "blog.html",
        posts=posts,
        all_tags=all_tags,
        active="blog",
        active_tag=tag or None,
    )


@pages.route("/blog/<slug>")
def post(slug):
    p = models.Post.query.filter_by(slug=slug).first_or_404()
    return render_template("post.html", post=p, active="blog")


@pages.route("/about")
def about():
    return render_template("about.html", active="about")


@pages.route("/skills")
def skills():
    return render_template("skills.html", active="skills")


@pages.route("/experience")
def experience():
    return render_template("experience.html", active="experience")


_RESUME_FILE = "Prithu_Nagar_Resume.pdf"


@pages.route("/resume")
def resume():
    """Serve the canonical resume PDF so pages can link /resume instead of a
    static filename (one file, one source of truth)."""
    return send_from_directory(
        current_app.static_folder,
        _RESUME_FILE,
        as_attachment=True,
        download_name="Prithu_Nagar_Resume.pdf",
        mimetype="application/pdf",
    )


@pages.route("/contact", methods=["GET", "POST"])
@limiter.limit("10 per hour", methods=["POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        message = request.form.get("enquiry", "").strip()
        is_project = "project" in request.form

        # Honeypot: a real user never fills a hidden field; bots do. Reject
        # with 400 so the bot learns nothing useful and the request is not
        # persisted.
        if request.form.get("website", "").strip():
            return render_template("contact.html", active="contact", errors=[]), 400

        errors = []
        if not name or len(name) > 120:
            errors.append("Please tell me your name (up to 120 characters).")
        if not EMAIL_RE.fullmatch(email) or len(email) > 200:
            errors.append("Please provide a valid email address so I can reply.")
        if len(phone) > 40:
            errors.append("Please keep the phone number short (40 characters max).")
        if not message:
            errors.append("Please write a short message.")
        elif len(message) > 5000:
            errors.append("Please keep the message under 5,000 characters.")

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
        f"{base}/about",
        f"{base}/skills",
        f"{base}/experience",
        f"{base}/projects",
        *[
            f"{base}/projects/{p['id']}"
            for p in PROJECTS
            if p.get("case") or p.get("case_redirect")
        ],
        f"{base}/blog",
        *[f"{base}/blog/{s}" for s in slugs],
        f"{base}/contact",
        f"{base}/health",
    ]
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(
            f"<url><loc>{u}</loc><changefreq>weekly</changefreq></url>" for u in urls
        )
        + "</urlset>"
    )
    return Response(xml, mimetype="application/xml")
