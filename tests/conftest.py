"""Shared fixtures for the portfolio test suite.

Every test app is built with the testing config: in-memory SQLite
(shared through a StaticPool so all connections see the same data),
CSRF disabled (forms and the contact POST are exercised without real
tokens), and rate limiting off so tests never trip the limiter.
"""

import pytest

from app import create_app


@pytest.fixture(scope="session")
def app():
    application = create_app("testing")
    yield application


@pytest.fixture()
def client(app):
    with app.test_client() as test_client:
        yield test_client
