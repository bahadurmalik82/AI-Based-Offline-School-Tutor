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
    assert db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0] == 45
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 180
    assert db.execute(
        "SELECT COUNT(*) FROM answers WHERE is_synthetic = 1"
    ).fetchone()[0] == 320
    assert db.execute(
        "SELECT COUNT(DISTINCT subject) FROM lessons"
    ).fetchone()[0] == 9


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


def _answer_lesson_correctly(client, db_path, lesson_id=1):
    """Answer every question in a lesson correctly (looked up in the DB)."""
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    for _ in range(4):
        r = client.get(f"/quiz/{lesson_id}")
        assert r.status_code == 200
        m = re.search(r'name="question_id" value="(\d+)"', r.data.decode())
        assert m, "quiz page must show a question"
        qid = int(m.group(1))
        correct = db.execute(
            "SELECT correct FROM questions WHERE id = ?", (qid,)
        ).fetchone()["correct"]
        r = client.post(
            f"/quiz/{lesson_id}/answer",
            data={"question_id": qid, "choice": correct},
            follow_redirects=True,
        )
        assert r.status_code == 200
    db.close()


def _take_exam(client, db_path, grade=5):
    """Start the exam, answer all 10 correctly, return the result page."""
    r = client.get(f"/exam/{grade}")
    assert r.status_code == 200
    qids = list(dict.fromkeys(re.findall(r'name="q_(\d+)"', r.data.decode())))
    assert len(qids) == 10, "exam must have 10 questions"
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    data = {}
    for qid in qids:
        data[f"q_{qid}"] = db.execute(
            "SELECT correct FROM questions WHERE id = ?", (int(qid),)
        ).fetchone()["correct"]
    db.close()
    r = client.post(f"/exam/{grade}", data=data, follow_redirects=True)
    assert r.status_code == 200
    return r


def test_all_nine_subjects_listed(client):
    c, _ = client
    _register(c)
    r = c.get("/lessons")
    assert r.status_code == 200
    body = r.data.decode()
    for subject in ["Maths", "English", "Science", "Urdu", "Sindhi",
                    "Islamiat", "Social Studies", "Computer", "Life Skills"]:
        assert subject in body
    r = c.get("/")
    for subject in ["Maths", "Urdu", "Sindhi", "Computer", "Life Skills"]:
        assert subject in r.data.decode()


def test_exam_flow_and_result_stored(client):
    c, db_path = client
    _register(c)
    r = _take_exam(c, db_path, grade=5)
    assert b"10 / 10" in r.data and b"100%" in r.data
    db = sqlite3.connect(db_path)
    row = db.execute(
        "SELECT grade, total, correct, pct FROM exam_results"
    ).fetchone()
    assert row == (5, 10, 10, 100.0)
    assert c.get("/exam/9").status_code == 302  # invalid grade


def test_badge_awarded_on_perfect_quiz(client):
    c, db_path = client
    _register(c)
    _answer_lesson_correctly(c, db_path, lesson_id=1)
    r = c.get("/progress")
    assert b"Perfect Quiz" in r.data and b"First Lesson" in r.data
    db = sqlite3.connect(db_path)
    badges = [row[0] for row in db.execute(
        "SELECT badge FROM badges").fetchall()]
    assert "Perfect Quiz" in badges and "First Lesson" in badges


def test_certificate_after_passed_exam(client):
    c, db_path = client
    _register(c)
    assert c.get("/certificate/5").status_code == 302  # not eligible yet
    _take_exam(c, db_path, grade=5)
    r = c.get("/certificate/5")
    assert r.status_code == 200
    assert b"Certificate of Achievement" in r.data
    assert b"Ayesha Khan" in r.data


def test_revision_section_on_progress(client):
    c, _ = client
    _register(c)
    _answer_all(c, lesson_id=1)  # always "B": 3 right, 1 wrong
    r = c.get("/progress")
    body = r.data.decode()
    assert "Daily revision" in body and "Revise" in body
    assert "Maths" in body  # weakest subject shown


def test_language_switch_changes_nav(client):
    c, _ = client
    _register(c)
    r = c.get("/lang/ur", follow_redirects=True)
    assert "اسباق" in r.data.decode()  # Lessons in Urdu
    r = c.get("/lang/sd", follow_redirects=True)
    assert "سبق" in r.data.decode()  # Lessons in Sindhi
    r = c.get("/lang/en", follow_redirects=True)
    assert b"Lessons" in r.data


def test_practice_page_loads(client):
    c, _ = client
    assert c.get("/practice").status_code == 302  # login required
    _register(c)
    r = c.get("/practice")
    assert r.status_code == 200
    assert b"Writing practice" in r.data
    assert b"trace-canvas" in r.data and b"Clear" in r.data


def test_report_is_teacher_only(client):
    c, db_path = client
    _register(c)
    db = sqlite3.connect(db_path)
    student_id = db.execute(
        "SELECT id FROM users WHERE username = 'ayesha'"
    ).fetchone()[0]
    db.close()
    assert c.get(f"/report/{student_id}").status_code == 302  # student blocked
    c.get("/logout")
    c.post("/login", data={"username": "teacher", "password": "teacher123"},
           follow_redirects=True)
    r = c.get(f"/report/{student_id}")
    assert r.status_code == 200
    assert b"Ayesha Khan" in r.data and b"Per-subject accuracy" in r.data


def test_ml_engine_new_subjects(client):
    _, db_path = client
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    from app.ml import SUBJECTS

    assert len(SUBJECTS) == 9
    assert set(SUBJECTS) == {"Maths", "English", "Science", "Urdu", "Sindhi",
                             "Islamiat", "Social Studies", "Computer",
                             "Life Skills"}
    engine = Engine()
    metrics = engine.train(db)
    assert metrics["n_answers"] == 320 and metrics["accuracy"] is not None
    for subject in SUBJECTS:
        p = engine.predict_next_correct(1, 0.6, 2, 1, subject)
        assert p is not None and 0.0 <= p <= 1.0
    assert engine.choose_difficulty(0.6, 2, 1, "Urdu", True) in (1, 2, 3)
    assert engine.group_students(db)


def test_lesson_read_aloud_button(client):
    c, _ = client
    _register(c)
    r = c.get("/lesson/1")
    assert b"Listen" in r.data and b"speechSynthesis" in r.data


def test_wrong_password_rejected(client):
    c, _ = client
    _register(c)
    c.get("/logout")
    r = c.post("/login", data={"username": "ayesha", "password": "wrong"},
               follow_redirects=True)
    assert b"Wrong username or password" in r.data


# --- Phase 11: picture quizzes ---

def test_picture_quiz_pages_load(client):
    c, _ = client
    assert c.get("/pictures").status_code == 302  # login required
    _register(c)
    r = c.get("/pictures")
    assert r.status_code == 200
    body = r.data.decode()
    for word in ["Animals", "Fruits", "Shapes", "Colours", "Numbers"]:
        assert word in body
    r = c.get("/picture-quiz/animals")
    assert r.status_code == 200
    body = r.data.decode()
    assert "Hear the word" in body and "<svg" in body
    assert body.count('name="choice"') == 4  # four big picture buttons
    assert c.get("/picture-quiz/planets").status_code == 302  # bad category


def test_picture_items_complete():
    from app.pictures import CATEGORIES, PICTURE_ITEMS

    assert set(CATEGORIES) == {"animals", "fruits", "shapes", "colours", "numbers"}
    for cat in CATEGORIES.values():
        assert len(cat["items"]) >= 4  # need 4 options per round
        for key in cat["items"]:
            item = PICTURE_ITEMS[key]
            assert item["name"] and item["urdu"]
            assert item["svg"].strip().startswith("<svg")
            assert "http" not in item["svg"]  # offline: no external art


def _play_picture_round(client, category="animals", correct=True):
    """Play one round; return the feedback page body."""
    r = client.get(f"/picture-quiz/{category}")
    assert r.status_code == 200
    body = r.data.decode()
    m = re.search(r'var targetWord = "([^"]+)"', body)
    assert m, "round must speak a target word"
    options = re.findall(r'name="choice" value="([^"]+)"', body)
    assert len(options) == 4
    from app.pictures import PICTURE_ITEMS
    target = next(k for k, v in PICTURE_ITEMS.items()
                  if v["name"] == m.group(1))
    assert target in options
    pick = target if correct else next(o for o in options if o != target)
    r = client.post(f"/picture-quiz/{category}/answer",
                    data={"choice": pick}, follow_redirects=True)
    assert r.status_code == 200
    return r.data.decode()


def test_picture_quiz_answer_counts_toward_progress(client):
    c, db_path = client
    _register(c)
    body = _play_picture_round(c, "animals", correct=True)
    assert "Correct" in body
    body = _play_picture_round(c, "numbers", correct=False)
    assert "Not quite" in body
    db = sqlite3.connect(db_path)
    row = db.execute(
        "SELECT total_answered, total_correct FROM progress"
        " WHERE user_id = (SELECT id FROM users WHERE username = 'ayesha')"
    ).fetchone()
    assert row == (2, 1)  # picture answers count like quiz answers
    pic = db.execute(
        "SELECT COUNT(*), SUM(correct) FROM picture_answers"
    ).fetchone()
    assert pic == (2, 1)
    r = c.get("/progress")
    assert "Picture quiz correct" in r.data.decode()
    db.close()


# --- Phase 12: story mode ---

def test_stories_data_complete():
    from app.stories import BY_SLUG, STORIES

    assert len(STORIES) == 5
    assert sorted(s["grade"] for s in STORIES) == [1, 2, 3, 4, 5]
    for s in STORIES:
        assert s["slug"] and s["title"] and s["title_urdu"]
        assert s["moral"] and s["urdu_line"] and s["sindhi_line"]
        assert len(s["paragraphs"]) >= 3
        assert len(s["questions"]) == 3
        for q in s["questions"]:
            assert len(q["options"]) == 4
            assert q["correct"] in "ABCD"
            assert q["explanation"]
        assert "http" not in " ".join(s["paragraphs"])  # offline: no links
    assert len(BY_SLUG) == 5


def test_story_pages_load(client):
    c, _ = client
    assert c.get("/stories").status_code == 302  # login required
    _register(c)
    r = c.get("/stories")
    assert r.status_code == 200
    body = r.data.decode()
    for title in ["Ali and the Lost Goat", "Sara and the Clean Well",
                  "Bilal and the Broken Bridge", "Meena and the Little Seed",
                  "Ayesha and the Village Library"]:
        assert title in body
    r = c.get("/story/meena-and-the-little-seed")
    assert r.status_code == 200
    body = r.data.decode()
    assert "Meena" in body and "Listen" in body and "speechSynthesis" in body
    assert body.count('type="radio"') == 12  # 3 questions x 4 options
    assert c.get("/story/no-such-story").status_code == 302  # bad slug


def _answer_story(client, slug, correct=True):
    """Answer a story's 3 questions; return the feedback page body."""
    from app.stories import BY_SLUG
    story = BY_SLUG[slug]
    data = {}
    for i, q in enumerate(story["questions"]):
        letters = ["A", "B", "C", "D"]
        if correct:
            data[f"q_{i}"] = q["correct"]
        else:
            data[f"q_{i}"] = next(l for l in letters if l != q["correct"])
    r = client.post(f"/story/{slug}/answer", data=data, follow_redirects=True)
    assert r.status_code == 200
    return r.data.decode()


def test_story_quiz_counts_toward_progress_and_badge(client):
    c, db_path = client
    _register(c)
    body = _answer_story(c, "ali-and-the-lost-goat", correct=True)
    assert "3/3" in body and "Story Reader" in body
    body = _answer_story(c, "sara-and-the-clean-well", correct=False)
    assert "0/3" in body
    db = sqlite3.connect(db_path)
    row = db.execute(
        "SELECT total_answered, total_correct FROM progress"
        " WHERE user_id = (SELECT id FROM users WHERE username = 'ayesha')"
    ).fetchone()
    assert row == (6, 3)  # story answers count like quiz answers
    rows = db.execute(
        "SELECT COUNT(*), SUM(correct) FROM story_answers"
    ).fetchone()
    assert rows == (6, 3)
    badges = [r[0] for r in db.execute("SELECT badge FROM badges").fetchall()]
    assert "Story Reader" in badges
    db.close()
    r = c.get("/progress")
    body = r.data.decode()
    assert "Story quiz correct" in body and "Story Reader" in body
    r = c.get("/")
    assert "Stories" in r.data.decode()


def test_story_quiz_needs_all_answers(client):
    c, _ = client
    _register(c)
    r = c.post("/story/ali-and-the-lost-goat/answer",
               data={"q_0": "B"}, follow_redirects=True)
    assert r.status_code == 200
    assert "answer every question" in r.data.decode()
