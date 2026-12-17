# Prithu Nagar — Portfolio

A **dynamic Flask portfolio** — not a static site. Blog and contact messages live in
SQLite (Flask-SQLAlchemy), the project catalog and editorial content (experience,
education, skills, highlights) ship as a JSON API and static Python data, and the
whole thing ships as a gunicorn web service.

## What's inside

| Route | What it does |
|---|---|
| `/` | Hero, stats, experience timeline, featured project cards, engineering highlights, skill groups, education & certifications, latest posts, contact CTA |
| `/projects` | Full detail cards for all four projects |
| `/projects/<slug>` | Technical case-study pages for the three projects that have one (AURA, Arcade, Backend Engineer Roadmap); 404 for the others |
| `/blog` · `/blog/<slug>` | Technical Writing — posts are rows in the database, seeded on first boot (nav label is "Writing") |
| `/contact` | "Let's Talk Engineering" form; validates and persists to the DB, confirms only after the save succeeds. No public inbox counts. |
| `/api/posts` · `/api/projects` · `/api/stats` | JSON API — `/api/stats` returns project/post counts and stack only; it deliberately does not expose message counts |
| `/robots.txt` · `/sitemap.xml` | Crawler rules (disallows `/api/stats`) and a sitemap generated from static pages, post slugs and case-study URLs |
| `/health` | Service health endpoint (used by Render) |

### The four project cards on the site

- **[AURA](https://github.com/Prithu-Nagar/AURA)** *(private)* — local-first voice AI assistant (Web Speech API + pyttsx3 + psutil + SQLite memory).
- **[Arcade Games](https://github.com/Prithu-Nagar/Arcade_Games)** *(private repo, public deploy)* — Flask browser arcade with multiplayer rooms. Live: <https://python-arcade-games.onrender.com/>
- **[Backend Engineer Roadmap](https://github.com/Prithu-Nagar/backend-engineer-roadmap)** *(public)* — day-by-day DSA→GenAI roadmap with 8 scoped projects and CI.
- **[IIIT-Hyderabad PG Projects](https://www.mygreatlearning.com/eportfolio/prithu-nagar)** *(e-portfolio)* and (https://www.mygreatlearning.com/eportfolio/prithu-nagar2)** *(e-portfolio-2)* — 10 graded course deliverables across two phases (OOP, DSA, DB, Flask/MySQL, H2O ML + Docker batch serving, Vagrant/AWS, MongoDB, MLflow), linked to the public learner e-portfolios.

Private repos are badged as private on the site; links work for anyone with access.

## Run locally

```bash
python -m venv venv
# Windows: venv\Scripts\activate   |   Linux/mac: source venv/bin/activate
pip install -r requirements.txt
flask --app app run      # dev server on :5000
```

> The WSGI entrypoint lives in the `app` package (`app/__init__.py`), which
> exposes the module-level `app` instance that gunicorn (`app:app`) loads.
> Note: for the Flask CLI the target is just `app` (the package), **not**
> `app.app` — `app.app` would be read as a submodule path (`app/app.py`).

The SQLite database is created and seeded automatically in `instance/portfolio.db`
on first run (gitignored).

The "Download CV" button links to `static/Prithu_Nagar-Resume.pdf`, the current
resume. Regenerate it any time the CV data changes, keeping the same file name.

## Deploy (Render)

Add a **Web Service**:

- Root Directory: `projects/Prithu-Nagar` *(if deployed from the monorepo)* —
  or the standalone `Prithu-Nagar` repo root
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn --bind 0.0.0.0:$PORT app:app`
- Env var: `SECRET_KEY` (long random string; the app falls back to a dev value
  locally but expects this in production)
- (Repo ships `Procfile`, `runtime.txt` and `run.sh` for one-click style deploys too.)

**Live:** <https://prithu-nagar.onrender.com>

- **Keep it always awake:** Render's free instance sleeps after ~15 min of
  idle. A UptimeRobot monitor pings `/health` every 5 min, so the portfolio
  loads instantly instead of hitting a 20–45 s cold start. (Upgrading to a
  paid Render instance would remove sleeps entirely.)

## Layout

```
app/            Flask app factory, models, project catalog, editorial content, blueprints
  projects.py   static project catalog (cards, sub-projects, case-study data) shared by HTML + API
  content.py    experience, education, certifications, skill groups, highlights, about copy
  routes/       pages.py (HTML routes incl. case studies, robots.txt, sitemap.xml) + api.py (JSON API)
  __init__.py   also exposes the module-level `app` WSGI instance gunicorn loads (`app:app`)
templates/      Jinja2 (base with theme toggle, one file per page, macros.html for cards, project.html for case studies)
static/         style.css (dark + light themes), app.js (theme, reveal, counters, status),
                prithu.jpeg, Prithu_Nagar-Resume.pdf (the live resume — regenerate when CV data changes)
```
