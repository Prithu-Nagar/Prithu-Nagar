# ADR 0003 — Idempotent seed-on-boot instead of seed-if-empty

**Status:** Accepted (2027-01-02)

## Context

`create_app()` runs `db.create_all()` plus a seeding routine on every boot.
Previously it used `seed_if_empty()`, which returns early if any row exists —
so a user's edits or a deleted post were never reconciled, and newly added
seeded posts never appeared on an existing instance.

## Decision

Use `seed_missing_posts()`, an upsert that inserts any missing slugs and
never overwrites existing rows. It is idempotent and safe on every boot.

## Consequences

- Fresh volumes are populated; existing user edits survive redeploys.
- Adding a new post to `_SEEDED_POSTS` appears automatically on any
  instance, including ones with pre-existing rows.
- Seeded content is authoritative only for rows that do not exist yet; an
  intentional delete of a seeded slug will be re-created. If that ever
  matters, move posts out of seed data into a migration.

## Alternatives rejected

- `seed_if_empty`: one-way, no recovery for new posts.
- No seeding: empty SQLite volume looks broken on first deploy.
