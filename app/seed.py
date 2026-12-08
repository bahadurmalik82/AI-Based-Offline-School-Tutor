"""Seed data: demo teacher account. Lessons, questions and synthetic
practice answers are added in Phase 2 (see seed_all in this module).
"""
from werkzeug.security import generate_password_hash


def seed_all(db):
    row = db.execute(
        "SELECT id FROM users WHERE username = ?", ("teacher",)
    ).fetchone()
    if row is None:
        db.execute(
            "INSERT INTO users (username, password_hash, full_name, role, grade)"
            " VALUES (?, ?, ?, 'teacher', 0)",
            ("teacher", generate_password_hash("teacher123"), "Teacher"),
        )
        db.commit()
