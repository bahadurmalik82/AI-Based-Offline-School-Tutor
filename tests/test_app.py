"""End-to-end tests for the Offline School Tutor.

Run:  venv/bin/python -m pytest -q
"""
import re
import sqlite3

import pytest

from app import create_app
from app.ml import Engine


@pytest.fixture()
def client(tmp_path):
    db_path = str(tmp_path / "tutor.db")
    app = create_app({"TESTING": True, "DATABASE": db_path})
    with app.test_client() as c:
        yield c, db_path


def _register(client, username="ayesha"):
    return client.post(
        "/register",
        data={"username": username, "full_name": "Ayesha Khan",
              "grade": "5", "password": "pass123"},
        follow_redirects=True,
    )


def _answer_all(client, lesson_id=1):
    """Answer every question in a lesson; return the feedback pages."""
    pages = []
    for _ in range(4):
        r = client.get(f"/quiz/{lesson_id}")
        assert r.status_code == 200
        m = re.search(r'name="question_id" value="(\d+)"', r.data.decode())
        assert m, "quiz page must show a question"
        r = client.post(
            f"/quiz/{lesson_id}/answer",
            data={"question_id": m.group(1), "choice": "B"},
            follow_redirects=True,
        )
        assert r.status_code == 200
        pages.append(r.data.decode())
    return pages


def test_home_and_auth_pages_load(client):
    c, _ = client
    for path in ["/", "/login", "/register"]:
        assert c.get(path).status_code == 200
    assert b"Offline School Tutor" in c.get("/").data


def test_seed_data_counts(client):
    _, db_path = client
    db = sqlite3.connect(db_path)
    assert db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0] == 9
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 36
    assert db.execute(
        "SELECT COUNT(*) FROM answers WHERE is_synthetic = 1"
    ).fetchone()[0] == 320


def test_register_login_and_lessons(client):
    c, _ = client
    assert c.get("/lessons").status_code == 302  # login required
    r = _register(c)
    assert b"Pick a lesson" in r.data
    r = c.get("/lesson/1")
    assert r.status_code == 200 and b"Counting" in r.data
    r = c.get("/lessons")
    assert b"Maths" in r.data and b"English" in r.data and b"Science" in r.data


def test_quiz_flow_and_feedback(client):
    c, _ = client
    _register(c)
    pages = _answer_all(c, lesson_id=1)
    assert any("Correct" in p or "Not quite" in p for p in pages)
    assert any("chance" in p for p in pages)  # ML prediction shown
    r = c.get("/quiz/1")  # all answered -> back to lessons
    assert r.status_code == 302


def test_progress_updates(client):
    c, _ = client
    _register(c)
    _answer_all(c, lesson_id=1)
    r = c.get("/progress")
    assert r.status_code == 200
    assert b"Questions answered" in r.data
    assert b"4" in r.data


def test_teacher_dashboard_access(client):
    c, _ = client
    _register(c)
    assert c.get("/teacher").status_code == 302  # students blocked
    c.get("/logout")
    r = c.post("/login", data={"username": "teacher", "password": "teacher123"},
               follow_redirects=True)
    assert b"Teacher dashboard" in r.data
    r = c.get("/teacher")
    assert b"Weak topics" in r.data and b"How good is the tutor" in r.data


def test_ml_engine_measures_honestly(client):
    _, db_path = client
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    engine = Engine()
    metrics = engine.train(db)
    assert metrics["n_answers"] == 320
    assert metrics["n_synthetic"] == 320
    assert metrics["n_real"] == 0
    assert metrics["accuracy"] is not None
    assert 0.0 <= metrics["accuracy"] <= 1.0
    assert "held-out" in metrics["measured_on"]
    p = engine.predict_next_correct(1, 0.6, 2, 1, "Maths")
    assert p is not None and 0.0 <= p <= 1.0
    assert engine.choose_difficulty(0.6, 2, 1, "Maths", True) in (1, 2, 3)
    groups = engine.group_students(db)
    assert groups
    assert set(groups.values()) <= {"Beginner", "Developing", "Strong"}


def test_wrong_password_rejected(client):
    c, _ = client
    _register(c)
    c.get("/logout")
    r = c.post("/login", data={"username": "ayesha", "password": "wrong"},
               follow_redirects=True)
    assert b"Wrong username or password" in r.data
