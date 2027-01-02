# Contributing to Prithu-Nagar

Thank you for taking an interest in this portfolio. It is a Flask application
with a test suite, so the contribution bar is simple: keep the build green
and the docs honest.

## Getting started

1. Fork the repository and clone your fork.
2. Create a branch: `git checkout -b <area>-<short-description>`
   (for example `blog-tag-filter` or `docs-rate-limits`).
3. Set up the environment as described in the README:

   ```bash
   python -m venv venv
   # Windows: venv\Scripts\activate | macOS/Linux: source venv/bin/activate
   pip install -r requirements-dev.txt
   ```

4. Verify the baseline passes before you start:

   ```bash
   pytest -q
   ```

## Code style

- Follow PEP 8; the codebase uses type hints on public functions and
  small, single-purpose modules.
- Routes live in `app/routes/`; data maps and catalogues live in
  `app/models.py`, `app/projects.py` and `app/content.py`. Keep new content
  in those places so the HTML pages and the JSON API agree.
- Anything that can be read as a fake metric or an unverified claim does not
  get merged. The site's honesty constraints (no invented statistics, no
  public inbox counts, documented reset-on-restart rate limiting) apply to
  new features too.

## Testing

- Add or update tests for the behaviour you touch; the suite in `tests/`
  covers models, pages and the API with Flask's test client.
- Use the existing `client` / `app` fixtures from `tests/conftest.py`;
  they create the app with the `testing` config (in-memory SQLite, CSRF and
  limiter off).
- All tests must pass locally: `pytest -q`.

## Documentation

- Update this README when routes, environment variables, API shapes or
  deployment steps change; keep the Mermaid diagram and folder structure in
  sync.
- Update `CHANGELOG.md` under `[Unreleased]` for user-visible changes.

## Pull requests

1. A focused change with a clear description is preferred over a large one.
2. The PR must pass CI (pytest on Python 3.12 and 3.13).
3. Request review once the description, tests and docs are complete.

By contributing, you agree that your contributions are licensed under the
project's [MIT License](LICENSE).

## Database files

The `instance/` directory (and any `*.db` files) must never be committed.
It is already covered by `.gitignore`; do not force-add it. A CI check
(`git ls-files | grep '\.db$'`) enforces this.
