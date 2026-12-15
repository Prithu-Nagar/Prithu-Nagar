"""SQLAlchemy models for the portfolio (blog + contact inbox)."""
from datetime import datetime, timedelta

from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


# Editorial categories for the Technical Writing section, keyed by post
# slug. Kept as data (not a DB column) so a fresh deploy needs no
# migration and a redeploy of updated articles keeps working.
POST_CATEGORIES = {
    "authoritative-multiplayer-flask": "Backend Engineering",
    "local-first-voice-pipeline": "Applied GenAI",
    "backend-roadmap-lessons": "Engineering Lessons",
    "flask-portfolio-redesign": "Backend Engineering",
}


class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False, index=True)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    # Editorial category for the Technical Writing section, assigned by slug
    # so no schema migration is needed on deployed instances (their SQLite
    # file was created with the original table shape; db.create_all() does
    # not add columns to existing tables).
    @property
    def category(self) -> str:
        return POST_CATEGORIES.get(self.slug, "Engineering Notes")

    def to_dict(self):
        return {
            "title": self.title,
            "slug": self.slug,
            "category": self.category,
            "url": f"/blog/{self.slug}",
            "created_at": self.created_at.isoformat() + "Z",
        }


class ContactMessage(db.Model):
    __tablename__ = "contact_messages"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(40), default="")
    is_project = db.Column(db.Boolean, default=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


_NOW = datetime.utcnow()

_SEEDED_POSTS = [
    {
        "title": "What 63 Days on a Backend Roadmap Actually Taught Me",
        "slug": "backend-roadmap-lessons",
        "created_at": _NOW - timedelta(days=63),
        "content": (
            "The day-by-day log in my backend roadmap repo has crossed sixty entries, and the "
            "biggest shift is simple: build first, read second. Every scoped project — the Task "
            "Manager REST API with JWT, the URL shortener where I compared Django/DRF against "
            "FastAPI, the expense tracker wired to Redis — forced real decisions: where auth "
            "lives, how an API gets versioned, what actually deserves a cache.\n\n"
            "The RAG and agent prototype was the hardest, because retrieval quality is a "
            "judgment call, not a test you can green. What I'm keeping: CI from day one, and "
            "the rule that a repo stays readable only while its build stays green."
        ),
    },
    {
        "title": "Building a Voice Pipeline That Doesn't Spy on You",
        "slug": "local-first-voice-pipeline",
        "created_at": _NOW - timedelta(days=42),
        "content": (
            "AURA's whole design is 'your machine is the backend.' Speech-to-text runs in the "
            "browser via the Web Speech API, pyttsx3 speaks replies locally, psutil reads "
            "CPU/RAM/disk/battery, and every note lands in a SQLite file on disk. No accounts, "
            "no cloud, no API keys to leak.\n\n"
            "The hard part wasn't speech — it was intent routing. The same word 'remind' can "
            "mean a timed note, a category search, or recalling something saved last week. "
            "Solving that meant giving memory a category layer with search and recall instead "
            "of one flat log, and keeping the fallback path (text-only mode) first-class so "
            "the assistant never dead-ends on a misheard command."
        ),
    },
    {
        "title": "Authoritative Multiplayer in Plain Flask",
        "slug": "authoritative-multiplayer-flask",
        "created_at": _NOW - timedelta(days=21),
        "content": (
            "My arcade project ships Hangman, Word Jumble and Rock Paper Scissors with solo "
            "play and live multiplayer rooms — on plain Flask, no websockets framework.\n\n"
            "The key decision is that the server owns the state. A room holds the real game; "
            "the browser is a renderer. Every move is validated against server-side state, so a "
            "client can't declare itself the winner of RPS or submit a 'guessed' word it "
            "cheated from the page source. Identity is session-based — you get a room code, "
            "you play, nobody makes an account.\n\n"
            "It deploys as a gunicorn web service on Render with a /healthz endpoint, which is "
            "mostly about making the free-tier restarts and cold starts honest: the platform "
            "knows when the app is actually up."
        ),
    },
    {
        "title": "This Portfolio Is Now a Flask App",
        "slug": "flask-portfolio-redesign",
        "created_at": _NOW - timedelta(days=2),
        "content": (
            "This site used to be five static HTML files and one CSS sheet. It's now a small "
            "Flask application: SQLite via SQLAlchemy, a JSON API at /api/posts, /api/projects "
            "and /api/stats, a blog backed by real rows in a database, and a contact form that "
            "actually persists instead of pretending to send email.\n\n"
            "There's a /healthz endpoint, a light/dark theme that remembers your choice, and "
            "the same gunicorn + Procfile deploy story as my arcade project — it goes up on "
            "Render as a web service. Blog and contact data live in a SQLite file that seeds "
            "itself on first boot, so even a fresh deploy volume comes up populated."
        ),
    },
]


def seed_if_empty() -> None:
    """Populate the blog on first boot so deploys with an empty volume still look alive."""
    if Post.query.count() > 0:
        return
    for p in _SEEDED_POSTS:
        db.session.add(Post(**p))
    db.session.commit()
