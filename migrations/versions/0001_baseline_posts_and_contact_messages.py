"""Baseline: posts and contact_messages

Hand-written revision that mirrors the schema db.create_all() builds
from the models. New databases get their tables from this migration;
deployments that already created the tables (or that ship after an
empty autogenerate) get stamped instead, which is why the upgrade()
below is a no-op for them.

Revision ID: 0001
Revises:

"""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "0001"
down_revision = None
branch_labels = None
depends_on = None


def _tables_exist() -> bool:
    """Stamp, not rebuild, if the database already has our tables."""
    bind = op.get_bind()
    names = set(sa.inspect(bind).get_table_names())
    return "posts" in names and "contact_messages" in names


def upgrade():
    if _tables_exist():
        return
    op.create_table(
        "posts",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("slug", sa.String(length=200), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )
    op.create_index(op.f("ix_posts_slug"), "posts", ["slug"], unique=True)
    op.create_table(
        "contact_messages",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("name", sa.String(length=120), nullable=False),
        sa.Column("email", sa.String(length=200), nullable=False),
        sa.Column("phone", sa.String(length=40), nullable=True),
        sa.Column("is_project", sa.Boolean(), nullable=True),
        sa.Column("message", sa.Text(), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )


def downgrade():
    op.drop_table("contact_messages")
    op.drop_index(op.f("ix_posts_slug"), table_name="posts")
    op.drop_table("posts")
