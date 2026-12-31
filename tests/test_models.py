"""Unit tests for the models layer: seeding, the data-mapped tags and
categories, and the Post serialisation."""

from datetime import UTC, datetime, timedelta

import pytest

from app import create_app
from app.models import POST_TAGS, Post, db, seed_missing_posts


@pytest.fixture()
def app():
    return create_app("testing")


@pytest.fixture()
def post(app):
    p = Post(
        title="Unit test post",
        slug="unit-test-post",
        created_at=datetime.now(UTC) - timedelta(days=1),
        content="Body text.",
    )
    with app.app_context():
        db.session.add(p)
        db.session.commit()
    return p


def test_seed_populates_all_builtin_posts(app):
    with app.app_context():
        assert Post.query.count() == len(POST_TAGS)
        # Idempotent: re-running never duplicates slugs.
        seed_missing_posts()
        seed_missing_posts()
        assert Post.query.count() == len(POST_TAGS)
        assert len({p.slug for p in Post.query.all()}) == len(POST_TAGS)


def test_seed_is_upsert_not_reset(app):
    """A user-authored post must survive a re-seed."""
    with app.app_context():
        db.session.add(Post(title="Mine", slug="my-own-post", content="x"))
        db.session.commit()
        seed_missing_posts()
        assert Post.query.filter_by(slug="my-own-post").first() is not None
        assert Post.query.count() == len(POST_TAGS) + 1


def test_seed_fills_gaps_without_touching_others(app):
    with app.app_context():
        Post.query.delete()
        db.session.commit()
        db.session.add(Post(title="Partial", slug="flask-vs-fastapi", content="edited"))
        db.session.commit()
        seed_missing_posts()
        # The pre-existing slug is kept as-is...
        edited = Post.query.filter_by(slug="flask-vs-fastapi").one()
        assert edited.content == "edited"
        # ...and the rest of the built-in set is restored.
        assert Post.query.count() == len(POST_TAGS)


def test_tags_and_category_are_data_mapped(post, app):
    with app.app_context():
        p = Post.query.filter_by(slug="flask-vs-fastapi").one()
        assert p.tags == POST_TAGS["flask-vs-fastapi"]
        assert p.category == "Backend Engineering"


def test_unknown_slug_has_no_tags(post, app):
    with app.app_context():
        p = Post.query.filter_by(slug="unit-test-post").one()
        assert p.tags == []


def test_to_dict_shape(post, app):
    with app.app_context():
        p = Post.query.filter_by(slug="flask-vs-fastapi").one()
        d = p.to_dict()
        assert set(d) == {"title", "slug", "category", "tags", "url", "created_at"}
        assert d["url"] == "/blog/flask-vs-fastapi"
        assert d["tags"]
