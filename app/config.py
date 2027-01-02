"""Configuration objects for the portfolio app.

Selected at startup by ``create_app(name)`` or the ``FLASK_CONFIG``
environment variable (defaults to development). Production sets
``SECRET_KEY`` and optionally ``DATABASE_URL`` on Render.
"""

import os
from typing import ClassVar

from sqlalchemy.pool import StaticPool


class BaseConfig:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-change-me-in-production")
    # Relative SQLite URIs resolve to the Flask instance folder. A
    # production deploy may point DATABASE_URL at a different store.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL") or "sqlite:///portfolio.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # No CSRF token expiry window — the form can sit open for a while.
    WTF_CSRF_TIME_LIMIT = None


class DevelopmentConfig(BaseConfig):
    DEBUG = True


class TestingConfig(BaseConfig):
    TESTING = True
    SECRET_KEY = "testing-secret-key"
    # In-memory SQLite: every pooled connection shares one database
    # instance, and Flask's test client may cross threads.
    SQLALCHEMY_DATABASE_URI = "sqlite://"
    SQLALCHEMY_ENGINE_OPTIONS: ClassVar[dict] = {
        "poolclass": StaticPool,
        "connect_args": {"check_same_thread": False},
    }
    # Tests exercise the contact form and API without real tokens or
    # waiting out a rate window.
    WTF_CSRF_ENABLED = False


class ProductionConfig(BaseConfig):
    DEBUG = False
    SECRET_KEY = os.environ.get("SECRET_KEY", "")


_CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}


def pick(name: str | None = None):
    name = (name or os.environ.get("FLASK_CONFIG", "development") or "development")
    return _CONFIGS.get(name, _CONFIGS["development"])
