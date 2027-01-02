# Two stages: the builder runs the test suite so a broken commit can
# never be deployed; the runtime image ships code + dependencies only.

FROM python:3.12-slim AS builder
WORKDIR /srv/portfolio

COPY requirements.txt requirements-dev.txt ./
RUN pip install --no-cache-dir -r requirements-dev.txt

COPY app app
COPY tests tests
COPY templates templates
COPY static static
RUN FLASK_CONFIG=testing pytest -q

# ------------------------------------------------------------------
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Non-root: gunicorn must not bind port 80 (privileged), and Render's
# free tier passes the load-balancer port through.
RUN addgroup --system app && adduser --system --ingroup app app

WORKDIR /srv/portfolio
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app app
COPY static static
COPY templates templates
COPY migrations migrations
COPY Procfile run.sh runtime.txt ./

# The SQLite file is created under the instance folder at first boot;
# point it at a writable path the app user owns. On Render, mount a
# disk at /srv/portfolio/instance (or override DATABASE_URL).
RUN mkdir -p /srv/portfolio/instance && chown -R app:app /srv/portfolio

USER app
EXPOSE 5000

# Render's health check hits /health (it probes the database and
# reports 'degraded' when the SQLite file is missing).
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
    CMD python -c "import urllib.request,sys; \
sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=4).status==200 else 1)"

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app", "--workers", "1", "--timeout", "60"]
