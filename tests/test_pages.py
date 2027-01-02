"""Integration tests: the full request cycle through every public route.

Uses the session app from conftest (testing config, in-memory SQLite,
CSRF off), which is what production behaviour minus the limiter is
closest to.
"""

from app import models
from app.models import ContactMessage


def test_home_page(client):
    r = client.get("/")
    assert r.status_code == 200
    assert b"Prithu" in r.data


def test_all_main_pages_render(client):
    for path in (
        "/",
        "/about",
        "/skills",
        "/experience",
        "/projects",
        "/blog",
        "/contact",
    ):
        assert client.get(path).status_code == 200, path


def test_project_case_pages(client):
    for slug in ("arcade", "roadmap", "aura"):
        r = client.get(f"/projects/{slug}")
        assert r.status_code == 200, slug
        # No screenshot assets exist yet, so the optional block must not render.
        assert b"project-screens" not in r.data


def test_project_detail_404s_for_non_case(client):
    assert client.get("/projects/iiit-h").status_code == 404
    assert client.get("/projects/no-such-project").status_code == 404


def test_blog_tag_filter(client):
    r = client.get("/blog")
    assert b"tag-filter" in r.data

    fl = client.get("/blog?tag=Flask")
    assert fl.status_code == 200
    assert b"understanding-jwt" not in fl.data  # 'Flask' is not one of its tags

    none = client.get("/blog?tag=no-such-tag")
    assert none.status_code == 200
    assert b"blog-item" not in none.data


def test_post_page(client):
    r = client.get("/blog/understanding-jwt")
    assert r.status_code == 200
    assert b"Understanding JWT" in r.data


def test_unknown_post_404(client):
    r = client.get("/blog/does-not-exist")
    assert r.status_code == 404


def test_resume_download(client):
    r = client.get("/resume")
    assert r.status_code == 200
    assert r.headers["Content-Type"] == "application/pdf"
    assert "Prithu_Nagar_Resume.pdf" in r.headers["Content-Disposition"]
    assert len(r.data) > 10_000  # the real PDF, not an error page


def test_sitemap_lists_pages_and_posts(client):
    r = client.get("/sitemap.xml")
    assert r.status_code == 200
    assert r.headers["Content-Type"].startswith("application/xml")
    for loc in ("/about", "/skills", "/experience", "/projects", "/blog", "/contact"):
        assert f"onrender.com{loc}" in r.data.decode()


def test_robots_txt(client):
    r = client.get("/robots.txt")
    assert r.status_code == 200
    assert "Sitemap: https://prithu-nagar.onrender.com/sitemap.xml" in r.data.decode()


def test_unknown_html_route_404(client):
    r = client.get("/no-such-page")
    assert r.status_code == 404
    assert b"Not found" in r.data or b"404" in r.data


def test_unknown_api_route_returns_json_404(client):
    r = client.get("/api/nope")
    assert r.status_code == 404
    assert r.is_json
    assert r.get_json()["error"] == "not found"


def test_security_headers_present(client):
    h = client.get("/about").headers
    assert "default-src 'self'" in h["Content-Security-Policy"]
    assert h["X-Frame-Options"] == "SAMEORIGIN"
    assert h["X-Content-Type-Options"] == "nosniff"
    assert "strict-origin-when-cross-origin" in h["Referrer-Policy"]


def test_health_ok(client):
    r = client.get("/health")
    assert r.status_code == 200
    body = r.get_json()
    assert body["status"] == "ok"
    assert body["database"] is True


def test_contact_post_persists_message(client, app):
    r = client.post(
        "/contact",
        data={
            "name": "Test Visitor",
            "email": "test@example.com",
            "enquiry": "Hello, nice portfolio.",
        },
        follow_redirects=True,
    )
    assert r.status_code == 200
    assert b"Thanks, Test Visitor" in r.data
    with app.app_context():
        assert ContactMessage.query.count() >= 1
        latest = ContactMessage.query.order_by(ContactMessage.created_at.desc()).first()
        assert latest.email == "test@example.com"


def test_contact_validation_rejects_bad_input(client, app):
    r = client.post(
        "/contact",
        data={
            "name": "",
            "email": "not-an-email",
            "enquiry": "",
        },
        follow_redirects=True,
    )
    assert r.status_code == 200
    assert b"valid email address" in r.data
    with app.app_context():
        # Nothing should have been persisted by the invalid submission.
        assert ContactMessage.query.filter_by(email="not-an-email").first() is None


def test_contact_honeypot_rejected_and_not_persisted(client, app):
    """A filled honeypot must be rejected (400) and must not create a row."""
    with app.app_context():
        before = models.ContactMessage.query.count()
    r = client.post(
        "/contact",
        data={
            "name": "Bot",
            "email": "bot@example.com",
            "enquiry": "spam",
            "website": "http://spam.example",
        },
    )
    assert r.status_code == 400
    with app.app_context():
        after = models.ContactMessage.query.count()
    assert after == before
