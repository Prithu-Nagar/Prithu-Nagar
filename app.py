"""Entrypoint: `python app.py` for local dev, `flask --app app run` also works.

Deploy runs this through gunicorn (see Procfile / runtime.txt).
"""
from app import create_app

app = create_app()


if __name__ == "__main__":
    app.run(debug=True, port=5000)
