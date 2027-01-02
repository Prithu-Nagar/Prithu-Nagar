"""Integration tests for the JSON API: shape, content, and error handling."""

from app.models import POST_TAGS


def test_api_posts_is_a_list_with_tags(client):
    r = client.get("/api/posts")
    assert r.status_code == 200
    posts = r.get_json()
    assert isinstance(posts, list)
    assert len(posts) == len(POST_TAGS)
    first = posts[0]
    assert set(first) == {"title", "slug", "category", "tags", "url", "created_at"}
    assert first["created_at"].endswith("Z")
    # newest first
    timestamps = [p["created_at"] for p in posts]
    assert timestamps == sorted(timestamps, reverse=True)


def test_api_post_detail(client):
    r = client.get("/api/posts/understanding-jwt")
    assert r.status_code == 200
    body = r.get_json()
    assert body["slug"] == "understanding-jwt"
    assert body["tags"]
    assert body["category"]


def test_api_post_unknown_slug_404_json(client):
    r = client.get("/api/posts/does-not-exist")
    assert r.status_code == 404
    assert r.is_json


def test_api_projects_shape(client):
    r = client.get("/api/projects")
    assert r.status_code == 200
    projects = r.get_json()
    assert isinstance(projects, list)
    assert any(p["id"] == "arcade" for p in projects)


def test_api_stats_shape(client):
    r = client.get("/api/stats")
    assert r.status_code == 200
    body = r.get_json()
    assert body["projects"] >= 1
    assert body["posts"] >= 1
    assert body["live_deployments"] >= 1
    assert "Flask" in body["stack"]


def test_api_404_is_json_error(client):
    r = client.get("/api/posts/does-not-exist")
    assert r.status_code == 404
    assert r.is_json
    assert "error" in r.get_json()


def test_api_docs_lists_every_endpoint(client):
    r = client.get("/api/docs")
    assert r.status_code == 200
    docs = r.get_json()
    paths = {e["path"] for e in docs["endpoints"]}
    assert paths == {
        "/api/posts",
        "/api/posts/<slug>",
        "/api/projects",
        "/api/stats",
        "/api/docs",
    }
    assert docs["rate_limiting"]["on_exceed"] == "HTTP 429"
