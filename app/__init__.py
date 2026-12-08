"""Offline School Tutor — a simple offline ML tutor for village students.

Runs fully offline: Flask + SQLite + scikit-learn, no internet needed.
"""
import os

from flask import Flask

from .database import init_db
from .routes import bp


def create_app(test_config=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY", "offline-tutor-dev-key-change-me"
    )
    app.config["DATABASE"] = os.path.join(
        app.instance_path, "tutor.db"
    )
    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)
    app.register_blueprint(bp)
    with app.app_context():
        init_db()
    return app
