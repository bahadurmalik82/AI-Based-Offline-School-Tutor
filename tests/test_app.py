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


def _csrf_token(client):
    """The session's current CSRF token, parsed from a real form the
    way a browser would get it (the login page always renders one,
    logged in or not). Fetching fresh each time also picks up the
    token rotation on login/register/password change."""
    body = client.get("/login").data.decode()
    m = re.search(r'name="csrf_token" value="([^"]+)"', body)
    assert m, "login page must carry a csrf_token hidden field"
    return m.group(1)


def _post(client, path, data=None, **kwargs):
    """POST like a browser: fetch a page, take its csrf_token, and
    submit it with the form. Phase 33 tests that check CSRF
    rejection use client.post directly, without a token."""
    data = dict(data or {})
    data.setdefault("csrf_token", _csrf_token(client))
    return client.post(path, data=data, **kwargs)


def _register(client, username="ayesha", role="student", grade="5",
              password="pass1234"):
    data = {"username": username, "full_name": "Ayesha Khan",
            "role": role, "password": password}
    if role == "student":
        data["grade"] = grade
    return _post(client, "/register", data=data, follow_redirects=True)


def _register_teacher(client, username="miss_sara"):
    return _register(client, username=username, role="teacher",
                     password="teachpass1")


def _register_parent(client, username="abu_ayesha"):
    return _register(client, username=username, role="parent",
                     password="parentpass1")


def _answer_all(client, lesson_id=1):
    """Answer every question in a lesson; return the feedback pages."""
    pages = []
    for _ in range(4):
        r = client.get(f"/quiz/{lesson_id}")
        assert r.status_code == 200
        m = re.search(r'name="question_id" value="(\d+)"', r.data.decode())
        assert m, "quiz page must show a question"
        r = _post(client, 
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
    assert db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0] == 240
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 960
    # Phase 2: seed is curriculum only — no users, no demo teacher,
    # no synthetic rows on a fresh database.
    assert db.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0
    assert db.execute(
        "SELECT COUNT(*) FROM answers WHERE is_synthetic = 1"
    ).fetchone()[0] == 0
    assert db.execute(
        "SELECT COUNT(*) FROM answers"
    ).fetchone()[0] == 0
    assert db.execute(
        "SELECT COUNT(DISTINCT subject) FROM lessons"
    ).fetchone()[0] == 14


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
    # Fewer than 10 real answers: the tutor honestly shows no prediction.
    assert not any("chance" in p for p in pages)
    # After 10+ real answers the ML prediction appears.
    _answer_all(c, lesson_id=2)
    _answer_all(c, lesson_id=3)
    pages = _answer_all(c, lesson_id=4)
    assert any("chance" in p for p in pages)  # ML prediction shown
    r = c.get("/quiz/4")  # all answered -> back to lessons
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
    r = _register_teacher(c)
    assert b"Teacher dashboard" in r.data  # teachers land on the dashboard
    r = c.get("/teacher")
    assert b"Weak topics" in r.data and b"How good is the tutor" in r.data
    # No answers yet: no accuracy number, honest "adapting" message.
    assert b"Adapting as you learn" in r.data
    assert b"Synthetic" not in r.data


def test_ml_engine_measures_honestly(client):
    c, db_path = client
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    # Fresh database: no answers at all, so no accuracy number.
    engine = Engine()
    metrics = engine.train(db)
    assert metrics["n_answers"] == 0
    assert metrics["n_real"] == 0
    assert metrics["accuracy"] is None
    assert "Adapting as you learn" in metrics["measured_on"]
    assert "n_synthetic" not in metrics
    assert engine.predict_next_correct(1, 0.6, 2, 1, "Maths") is None
    # 12 real answers from 3 real students (one lesson each).
    _register(c, username="ayesha")
    _answer_all(c, lesson_id=1)
    c.get("/logout")
    _register(c, username="bilal", grade="4")
    _answer_all(c, lesson_id=2)
    c.get("/logout")
    _register(c, username="meena", grade="3")
    _answer_all(c, lesson_id=3)
    engine = Engine()
    metrics = engine.train(db)
    assert metrics["n_answers"] == 12
    assert metrics["n_real"] == 12
    assert metrics["accuracy"] is not None
    assert 0.0 <= metrics["accuracy"] <= 1.0
    assert "12 real answers" in metrics["measured_on"]
    p = engine.predict_next_correct(1, 0.6, 2, 1, "Maths")
    assert p is not None and 0.0 <= p <= 1.0
    assert engine.choose_difficulty(0.6, 2, 1, "Maths", True) in (1, 2, 3)
    groups = engine.group_students(db)
    assert groups
    assert set(groups.values()) <= {"Beginner", "Developing", "Strong"}
    db.close()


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
        r = _post(client, 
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
    r = _post(client, f"/exam/{grade}", data=data, follow_redirects=True)
    assert r.status_code == 200
    return r


def test_all_fourteen_subjects_listed(client):
    c, _ = client
    _register(c)
    r = c.get("/lessons")
    assert r.status_code == 200
    body = r.data.decode()
    for subject in ["Maths", "English", "Science", "Urdu", "Sindhi",
                    "Islamiat", "Social Studies", "Computer", "Life Skills",
                    "Physics", "Chemistry", "Biology", "Pakistan Studies",
                    "Computer Science"]:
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
    assert c.get("/exam/13").status_code == 302  # invalid grade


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
    _register_teacher(c)
    r = c.get(f"/report/{student_id}")
    assert r.status_code == 200
    assert b"Ayesha Khan" in r.data and b"Per-subject accuracy" in r.data


def test_ml_engine_new_subjects(client):
    c, db_path = client
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    from app.ml import SUBJECTS

    assert len(SUBJECTS) == 14
    assert set(SUBJECTS) == {"Maths", "English", "Science", "Urdu", "Sindhi",
                             "Islamiat", "Social Studies", "Computer",
                             "Life Skills", "Physics", "Chemistry", "Biology",
                             "Pakistan Studies", "Computer Science"}
    # No real answers yet: nothing to predict from, nobody to group.
    engine = Engine()
    metrics = engine.train(db)
    assert metrics["n_answers"] == 0 and metrics["accuracy"] is None
    assert "Adapting as you learn" in metrics["measured_on"]
    assert engine.predict_next_correct(1, 0.6, 2, 1, "Maths") is None
    assert engine.group_students(db) == {}
    # 12 real answers from one student: predictions work for all subjects.
    _register(c)
    for lesson_id in (1, 2, 3):
        _answer_all(c, lesson_id=lesson_id)
    engine = Engine()
    metrics = engine.train(db)
    assert metrics["n_answers"] == 12 and metrics["accuracy"] is not None
    for subject in SUBJECTS:
        p = engine.predict_next_correct(1, 0.6, 2, 1, subject)
        assert p is not None and 0.0 <= p <= 1.0
    assert engine.choose_difficulty(0.6, 2, 1, "Urdu", True) in (1, 2, 3)
    # One student is not enough to form K-Means groups (needs 3+).
    assert engine.group_students(db) == {}
    db.close()


def test_lesson_read_aloud_button(client):
    c, _ = client
    _register(c)
    r = c.get("/lesson/1")
    assert b"Listen" in r.data and b"speechSynthesis" in r.data


def test_wrong_password_rejected(client):
    c, _ = client
    _register(c)
    c.get("/logout")
    r = _post(c, "/login", data={"username": "ayesha", "password": "wrong"},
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
    r = _post(client, f"/picture-quiz/{category}/answer",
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
    r = _post(client, f"/story/{slug}/answer", data=data, follow_redirects=True)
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
    r = _post(c, "/story/ali-and-the-lost-goat/answer",
               data={"q_0": "B"}, follow_redirects=True)
    assert r.status_code == 200
    assert "answer every question" in r.data.decode()


# --- Phase 2: real auth + honest data ---

def test_password_minimum_8_and_role_choice(client):
    c, db_path = client
    # 7-character password is rejected.
    r = _post(c, "/register", data={
        "username": "shorty", "full_name": "Short Pass", "role": "student",
        "grade": "3", "password": "pass123"}, follow_redirects=True)
    assert b"at least 8 characters" in r.data
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT COUNT(*) FROM users WHERE username = 'shorty'"
    ).fetchone()[0] == 0
    # Student with an out-of-range grade is rejected.
    r = _post(c, "/register", data={
        "username": "bigclass", "full_name": "Big Class", "role": "student",
        "grade": "13", "password": "pass1234"}, follow_redirects=True)
    assert b"Pick a class from 1 to 12" in r.data
    # Teacher registration needs no grade and lands on the dashboard.
    r = _register_teacher(c)
    assert b"Teacher dashboard" in r.data
    row = db.execute(
        "SELECT role, grade, link_code FROM users WHERE username = 'miss_sara'"
    ).fetchone()
    assert row[0] == "teacher" and row[1] == 0
    assert row[2] and len(row[2]) == 6
    # Parent registration needs no grade and lands on the parent page.
    c.get("/logout")
    r = _register_parent(c)
    assert b"Link my child" in r.data
    row = db.execute(
        "SELECT role, grade, link_code FROM users WHERE username = 'abu_ayesha'"
    ).fetchone()
    assert row[0] == "parent" and row[1] == 0
    assert row[2] and len(row[2]) == 6
    # Passwords are hashed, never stored in plain text.
    hashed = db.execute(
        "SELECT password_hash FROM users WHERE username = 'miss_sara'"
    ).fetchone()[0]
    assert hashed != "teachpass1" and hashed.startswith("scrypt:")
    db.close()


def test_no_demo_teacher_login(client):
    c, _ = client
    r = _post(c, "/login", data={"username": "teacher", "password": "teacher123"},
               follow_redirects=True)
    assert b"Wrong username or password" in r.data


def test_parent_linking_flow(client):
    c, db_path = client
    _register(c)  # student ayesha, grade 5
    db = sqlite3.connect(db_path)
    code = db.execute(
        "SELECT link_code FROM users WHERE username = 'ayesha'"
    ).fetchone()[0]
    assert code and len(code) == 6
    db.close()
    # The student's own progress page shows the code.
    r = c.get("/progress")
    assert code.encode() in r.data
    # Students cannot open the parent page.
    assert c.get("/parent").status_code == 302
    c.get("/logout")
    _register_parent(c)
    # Wrong code is rejected.
    r = _post(c, "/parent", data={"child_username": "ayesha",
                                "link_code": "XXXXXX"},
               follow_redirects=True)
    assert b"does not match" in r.data
    # Unknown child is rejected.
    r = _post(c, "/parent", data={"child_username": "nobody",
                                "link_code": code},
               follow_redirects=True)
    assert b"No student with that username" in r.data
    # Correct username + code links the child.
    r = _post(c, "/parent", data={"child_username": "ayesha",
                                "link_code": code},
               follow_redirects=True)
    assert b"Linked!" in r.data
    r = c.get("/parent")
    assert b"Ayesha Khan" in r.data
    # Linking the same child twice is a no-op with a friendly message.
    r = _post(c, "/parent", data={"child_username": "ayesha",
                                "link_code": code},
               follow_redirects=True)
    assert b"already linked" in r.data
    db = sqlite3.connect(db_path)
    assert db.execute("SELECT COUNT(*) FROM parent_links").fetchone()[0] == 1
    db.close()
    # Parent login lands on the parent page with the child listed.
    c.get("/logout")
    r = _post(c, "/login", data={"username": "abu_ayesha",
                               "password": "parentpass1"},
               follow_redirects=True)
    assert b"My children" in r.data and b"Ayesha Khan" in r.data


def _build_old_style_db(db_path):
    """Hand-craft the rows a pre-Phase-2 database would hold: the demo
    teacher, two synthetic users with synthetic answers and side rows,
    one real student with real answers (plus one stray synthetic-marked
    answer), and one real teacher who must survive the migration."""
    db = sqlite3.connect(db_path)
    pw = "scrypt:32768:8:1$dummy$dummy"
    db.execute(
        "INSERT INTO users (username, password_hash, full_name, role, grade)"
        " VALUES ('teacher', ?, 'Teacher', 'teacher', 0)", (pw,))
    db.execute(
        "INSERT INTO users (username, password_hash, full_name, role, grade)"
        " VALUES ('miss_sara', ?, 'Sara Khan', 'teacher', 0)", (pw,))
    db.execute(
        "INSERT INTO users (username, password_hash, full_name, role, grade)"
        " VALUES ('ayesha', ?, 'Ayesha Khan', 'student', 5)", (pw,))
    ayesha = db.execute(
        "SELECT id FROM users WHERE username = 'ayesha'").fetchone()[0]
    for s in (1, 2):
        cur = db.execute(
            "INSERT INTO users (username, password_hash, full_name, role, grade)"
            " VALUES (?, ?, ?, 'student', ?)",
            (f"synth_{s:02d}", pw, f"Seed Student {s}", 3))
        uid = cur.lastrowid
        for q in range(1, 4 if s == 1 else 3):
            db.execute(
                "INSERT INTO answers (user_id, question_id, subject, difficulty,"
                " correct, accuracy_before, streak_before, level_before,"
                " is_synthetic) VALUES (?, ?, 'Maths', 1, 1, 0.5, 0, 1, 1)",
                (uid, q))
        db.execute(
            "INSERT INTO progress (user_id, total_answered, total_correct)"
            " VALUES (?, 3, 2)", (uid,))
        db.execute(
            "INSERT INTO badges (user_id, badge) VALUES (?, 'First Lesson')",
            (uid,))
        db.execute(
            "INSERT INTO picture_answers (user_id, category, item, correct)"
            " VALUES (?, 'animals', 'cat', 1)", (uid,))
        db.execute(
            "INSERT INTO story_answers (user_id, slug, question_idx, correct)"
            " VALUES (?, 'ali-and-the-lost-goat', 0, 1)", (uid,))
        db.execute(
            "INSERT INTO exam_results (user_id, grade, total, correct, pct)"
            " VALUES (?, 3, 10, 8, 80.0)", (uid,))
    # Real student's real answers (kept) + one stray synthetic answer.
    for q in (1, 2):
        db.execute(
            "INSERT INTO answers (user_id, question_id, subject, difficulty,"
            " correct, accuracy_before, streak_before, level_before,"
            " is_synthetic) VALUES (?, ?, 'Maths', 1, 1, 0.5, 0, 1, 0)",
            (ayesha, q))
    db.execute(
        "INSERT INTO answers (user_id, question_id, subject, difficulty,"
        " correct, accuracy_before, streak_before, level_before,"
        " is_synthetic) VALUES (?, 3, 'Maths', 1, 1, 0.5, 0, 1, 1)",
        (ayesha,))
    db.execute(
        "INSERT INTO progress (user_id, total_answered, total_correct)"
        " VALUES (?, 2, 2)", (ayesha,))
    db.execute(
        "INSERT INTO badges (user_id, badge) VALUES (?, 'Perfect Quiz')",
        (ayesha,))
    db.commit()
    return db


def test_migration_removes_demo_and_synthetic_keeps_real(client):
    _, db_path = client
    db = _build_old_style_db(db_path)
    before_users = db.execute("SELECT COUNT(*) FROM users").fetchone()[0]
    before_answers = db.execute("SELECT COUNT(*) FROM answers").fetchone()[0]
    assert before_users == 5  # demo teacher + real teacher + student + 2 synth
    assert before_answers == 8  # 5 synthetic + 2 real + 1 stray synthetic
    db.close()
    # Starting the app again runs init_db() -> the Phase 2 migration.
    app = create_app({"TESTING": True, "DATABASE": db_path})
    assert app is not None
    db = sqlite3.connect(db_path)
    users = [r[0] for r in db.execute(
        "SELECT username FROM users ORDER BY username").fetchall()]
    assert users == ["ayesha", "miss_sara"]
    assert db.execute(
        "SELECT COUNT(*) FROM users WHERE username GLOB 'synth_*'"
    ).fetchone()[0] == 0
    assert db.execute(
        "SELECT COUNT(*) FROM users WHERE username = 'teacher'"
    ).fetchone()[0] == 0
    # Exactly the 2 real answers survive; every synthetic-marked row is gone.
    assert db.execute("SELECT COUNT(*) FROM answers").fetchone()[0] == 2
    assert db.execute(
        "SELECT COUNT(*) FROM answers WHERE is_synthetic = 1"
    ).fetchone()[0] == 0
    assert db.execute(
        "SELECT COUNT(*) FROM answers WHERE user_id = (SELECT id FROM users"
        " WHERE username = 'ayesha')"
    ).fetchone()[0] == 2
    # Synthetic users' side rows are gone; the real student's stay.
    assert db.execute("SELECT COUNT(*) FROM progress").fetchone()[0] == 1
    assert db.execute("SELECT COUNT(*) FROM badges").fetchone()[0] == 1
    assert db.execute(
        "SELECT badge FROM badges").fetchone()[0] == "Perfect Quiz"
    assert db.execute("SELECT COUNT(*) FROM picture_answers").fetchone()[0] == 0
    assert db.execute("SELECT COUNT(*) FROM story_answers").fetchone()[0] == 0
    assert db.execute("SELECT COUNT(*) FROM exam_results").fetchone()[0] == 0
    # Surviving users got linking codes backfilled.
    assert db.execute(
        "SELECT COUNT(*) FROM users WHERE link_code IS NULL OR link_code = ''"
    ).fetchone()[0] == 0
    db.close()
    # Idempotent: running the migration a second time changes nothing.
    app2 = create_app({"TESTING": True, "DATABASE": db_path})
    assert app2 is not None
    db = sqlite3.connect(db_path)
    assert db.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 2
    assert db.execute("SELECT COUNT(*) FROM answers").fetchone()[0] == 2
    assert db.execute(
        "SELECT COUNT(*) FROM lessons").fetchone()[0] == 240
    db.close()


# --- Phase 3: curriculum Classes 6-12 + board-exam practice ---

def test_phase3_seed_counts_per_class(client):
    _, db_path = client
    db = sqlite3.connect(db_path)
    # 18 lessons / 72 questions per class for 1-8 (Phases 28-29 second
    # lessons); 24 lessons / 96 for 9-12 (Phase 30 third board lesson).
    for grade in range(1, 13):
        n_lessons = db.execute(
            "SELECT COUNT(*) FROM lessons WHERE level = ?", (grade,)
        ).fetchone()[0]
        n_q = db.execute(
            "SELECT COUNT(*) FROM questions q JOIN lessons l"
            " ON l.id = q.lesson_id WHERE l.level = ?", (grade,)
        ).fetchone()[0]
        expect_lessons = 18 if grade <= 8 else 24
        assert n_lessons == expect_lessons, f"class {grade} lessons"
        assert n_q == expect_lessons * 4, f"class {grade} questions"
    # Classes 1-5 band: 90 lessons / 360 questions (Phase 29 doubled it).
    assert db.execute(
        "SELECT COUNT(*) FROM lessons WHERE level <= 5"
    ).fetchone()[0] == 90
    assert db.execute(
        "SELECT COUNT(*) FROM questions q JOIN lessons l"
        " ON l.id = q.lesson_id WHERE l.level <= 5"
    ).fetchone()[0] == 360
    # Bands: 54 + 48 + 48 lessons, 216 + 192 + 192 questions.
    assert db.execute(
        "SELECT COUNT(*) FROM lessons WHERE level BETWEEN 6 AND 8"
    ).fetchone()[0] == 54
    assert db.execute(
        "SELECT COUNT(*) FROM lessons WHERE level BETWEEN 9 AND 10"
    ).fetchone()[0] == 48
    assert db.execute(
        "SELECT COUNT(*) FROM lessons WHERE level BETWEEN 11 AND 12"
    ).fetchone()[0] == 48
    # Every lesson has exactly 4 questions; every question has 4 options
    # and a valid correct letter + explanation.
    assert db.execute(
        "SELECT COUNT(*) FROM (SELECT lesson_id FROM questions"
        " GROUP BY lesson_id HAVING COUNT(*) != 4)"
    ).fetchone()[0] == 0
    assert db.execute(
        "SELECT COUNT(*) FROM questions WHERE correct NOT IN"
        " ('A', 'B', 'C', 'D') OR explanation = ''"
        " OR option_a = '' OR option_b = '' OR option_c = ''"
        " OR option_d = ''"
    ).fetchone()[0] == 0
    # No placeholder text anywhere in the new content.
    for bad in ["TODO", "Lorem", "placeholder", "coming soon"]:
        assert db.execute(
            "SELECT COUNT(*) FROM lessons WHERE body LIKE ?",
            (f"%{bad}%",),
        ).fetchone()[0] == 0
        assert db.execute(
            "SELECT COUNT(*) FROM questions WHERE question LIKE ?",
            (f"%{bad}%",),
        ).fetchone()[0] == 0
    db.close()


def test_phase3_new_lessons_render(client):
    c, db_path = client
    _register(c)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    # Class 9 Physics: Motion & Newton's Laws of Motion.
    row = db.execute(
        "SELECT id FROM lessons WHERE level = 9 AND subject = 'Physics'"
        " AND title LIKE 'Motion%'"
    ).fetchone()
    r = c.get(f"/lesson/{row['id']}")
    assert r.status_code == 200
    assert b"Newton" in r.data and b"F = ma" in r.data
    # Class 11 Chemistry: Stoichiometry & Chemical Bonding.
    row = db.execute(
        "SELECT id FROM lessons WHERE level = 11 AND subject = 'Chemistry'"
    ).fetchone()
    r = c.get(f"/lesson/{row['id']}")
    assert r.status_code == 200
    assert b"mole" in r.data.lower() and b"Avogadro" in r.data
    # Class 12 Biology renders too.
    row = db.execute(
        "SELECT id FROM lessons WHERE level = 12 AND subject = 'Biology'"
    ).fetchone()
    r = c.get(f"/lesson/{row['id']}")
    assert r.status_code == 200
    assert b"Biotechnology" in r.data
    db.close()


def test_phase3_register_grade_12(client):
    c, db_path = client
    r = _register(c, username="inter12", grade="12")
    assert b"Pick a lesson" in r.data
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT grade FROM users WHERE username = 'inter12'"
    ).fetchone()[0] == 12
    db.close()
    # Grade picker on the register page offers 1-12.
    c.get("/logout")
    r = c.get("/register")
    body = r.data.decode()
    for g in range(1, 13):
        assert f'value="{g}"' in body


def test_phase3_exam_for_grades_9_and_12(client):
    c, db_path = client
    _register(c)
    r = _take_exam(c, db_path, grade=9)
    assert b"10 / 10" in r.data and b"100%" in r.data
    r = _take_exam(c, db_path, grade=12)
    assert b"10 / 10" in r.data and b"100%" in r.data
    db = sqlite3.connect(db_path)
    rows = db.execute(
        "SELECT grade, total, correct, pct FROM exam_results ORDER BY grade"
    ).fetchall()
    assert rows == [(9, 10, 10, 100.0), (12, 10, 10, 100.0)]
    db.close()


def test_phase3_certificate_for_higher_class(client):
    c, db_path = client
    _register(c)
    assert c.get("/certificate/10").status_code == 302  # not eligible yet
    _take_exam(c, db_path, grade=10)
    r = c.get("/certificate/10")
    assert r.status_code == 200
    assert b"Certificate of Achievement" in r.data
    assert b"Class 10" in r.data
    assert b"Ayesha Khan" in r.data


def _take_board_prep(client, db_path, grade):
    """Start a board-prep set, answer all 10 correctly, return the page."""
    r = client.get(f"/board-prep/{grade}")
    assert r.status_code == 200
    qids = list(dict.fromkeys(re.findall(r'name="q_(\d+)"', r.data.decode())))
    assert len(qids) == 10, "board prep must have 10 questions"
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    subjects = [
        db.execute(
            "SELECT subject FROM questions WHERE id = ?", (int(qid),)
        ).fetchone()["subject"] for qid in qids
    ]
    data = {}
    for qid in qids:
        data[f"q_{qid}"] = db.execute(
            "SELECT correct FROM questions WHERE id = ?", (int(qid),)
        ).fetchone()["correct"]
    db.close()
    r = _post(client, f"/board-prep/{grade}", data=data, follow_redirects=True)
    assert r.status_code == 200
    return r, subjects


def test_phase3_board_prep_flow(client):
    c, db_path = client
    _register(c)
    # Board prep is only for Classes 9-12.
    assert c.get("/board-prep/5").status_code == 302
    assert c.get("/board-prep/8").status_code == 302
    assert c.get("/board-prep/13").status_code == 302
    # Lessons page links to the board-prep sets.
    r = c.get("/lessons")
    assert b"Board-exam practice" in r.data
    for grade in (9, 10, 11, 12):
        r, subjects = _take_board_prep(c, db_path, grade)
        assert b"10 / 10" in r.data and b"100%" in r.data
        # Mixed-subject: at least 4 different subjects in the set.
        assert len(set(subjects)) >= 4, f"class {grade} set: {subjects}"
    # Practice is not stored as an exam result.
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT COUNT(*) FROM exam_results"
    ).fetchone()[0] == 0
    db.close()


def test_phase3_level_cap_is_12(client):
    c, db_path = client
    _register(c)
    # Answer 120 questions correctly across lessons: level must climb
    # past the old cap of 5 towards 12 (120 correct -> level 12).
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    lesson_ids = [r[0] for r in db.execute(
        "SELECT id FROM lessons ORDER BY id LIMIT 30").fetchall()]
    db.close()
    for lesson_id in lesson_ids:
        _answer_lesson_correctly(c, db_path, lesson_id=lesson_id)
    db = sqlite3.connect(db_path)
    level = db.execute(
        "SELECT level FROM progress WHERE user_id = (SELECT id FROM users"
        " WHERE username = 'ayesha')"
    ).fetchone()[0]
    assert level == 12, f"level should reach 12 after 120 correct, got {level}"
    db.close()


# --- Phase 4: high-tier ML (mastery, SM-2, recommendations, analytics) ---

from datetime import date, timedelta


def _answer_lesson(client, db_path, lesson_id, correct=True):
    """Answer every question in a lesson, all right or all wrong
    (correct letter looked up in the DB). A second pass over the same
    lesson works too: the first GET after a finished pass redirects
    once to clear the session, then serves questions again."""
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    for _ in range(4):
        r = client.get(f"/quiz/{lesson_id}")
        if r.status_code == 302:  # previous pass finished; start fresh
            r = client.get(f"/quiz/{lesson_id}")
        assert r.status_code == 200
        m = re.search(r'name="question_id" value="(\d+)"', r.data.decode())
        assert m, "quiz page must show a question"
        qid = int(m.group(1))
        right = db.execute(
            "SELECT correct FROM questions WHERE id = ?", (qid,)
        ).fetchone()["correct"]
        choice = right if correct else next(
            letter for letter in "ABCD" if letter != right)
        r = _post(client, 
            f"/quiz/{lesson_id}/answer",
            data={"question_id": qid, "choice": choice},
            follow_redirects=True,
        )
        assert r.status_code == 200
    db.close()


def _student_id(db_path, username="ayesha"):
    db = sqlite3.connect(db_path)
    uid = db.execute(
        "SELECT id FROM users WHERE username = ?", (username,)
    ).fetchone()[0]
    db.close()
    return uid


def test_phase4_mastery_bands(client):
    c, db_path = client
    _register(c, grade="1")
    uid = _student_id(db_path)
    from app.ml import compute_mastery

    # No answers yet: every topic is Not started, never a number.
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    m = compute_mastery(db, uid, grade=1)
    assert all(s["band"] == "Not started" and s["n"] == 0
               for s in m["subjects"])
    assert all(lesson["band"] == "Not started"
               for lesson in m["lessons"])
    db.close()
    # 8 correct answers on one Maths lesson (two full passes):
    # recent-weighted accuracy 1.0 with 8 answers -> Mastered.
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    # One perfect pass (4 answers) on an English lesson: Practising,
    # not Mastered — not enough evidence yet.
    _answer_lesson(c, db_path, lesson_id=4, correct=True)
    # One all-wrong pass on a Science lesson: Learning.
    _answer_lesson(c, db_path, lesson_id=7, correct=False)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    m = compute_mastery(db, uid, grade=1)
    maths = next(s for s in m["subjects"] if s["subject"] == "Maths")
    assert maths["mastery"] == 1.0 and maths["n"] == 8
    assert maths["band"] == "Mastered"
    english = next(s for s in m["subjects"] if s["subject"] == "English")
    assert english["mastery"] == 1.0 and english["n"] == 4
    assert english["band"] == "Practising"
    science = next(s for s in m["subjects"] if s["subject"] == "Science")
    assert science["mastery"] == 0.0 and science["n"] == 4
    assert science["band"] == "Learning"
    lesson1 = next(lesson for lesson in m["lessons"]
                   if lesson["lesson_id"] == 1)
    assert lesson1["band"] == "Mastered" and lesson1["n"] == 8
    db.close()
    r = c.get("/progress")
    body = r.data.decode()
    assert "My mastery" in body
    assert "Mastered" in body and "Practising" in body and "Learning" in body


def test_phase4_mastery_weights_recent_answers():
    from app.ml import _recent_weighted_accuracy, mastery_band

    # Same 2 right / 2 wrong, but improving beats fading.
    assert (_recent_weighted_accuracy([0, 0, 1, 1])
            > _recent_weighted_accuracy([1, 1, 0, 0]))
    assert _recent_weighted_accuracy([0, 0, 1, 1]) == 0.7
    assert mastery_band(0.9, 5) == "Mastered"
    assert mastery_band(0.9, 4) == "Practising"  # needs 5+ answers
    assert mastery_band(0.79, 10) == "Practising"
    assert mastery_band(0.4, 10) == "Learning"
    assert mastery_band(None, 0) == "Not started"


def test_phase4_sm2_scheduling(client):
    c, db_path = client
    _register(c)
    uid = _student_id(db_path)
    today = date.today()
    # First correct pass: every question due tomorrow, interval 1,
    # repetitions 1, ease up 2.5 -> 2.6.
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    rows = db.execute(
        "SELECT * FROM reviews WHERE user_id = ?", (uid,)
    ).fetchall()
    assert len(rows) == 4
    for row in rows:
        assert row["interval_days"] == 1 and row["repetitions"] == 1
        assert row["due"] == (today + timedelta(days=1)).isoformat()
        assert row["ease"] == pytest.approx(2.6)
    db.close()
    # Second correct pass: interval grows to 6 days, repetitions 2.
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    rows = db.execute(
        "SELECT * FROM reviews WHERE user_id = ?", (uid,)
    ).fetchall()
    for row in rows:
        assert row["interval_days"] == 6 and row["repetitions"] == 2
        assert row["due"] == (today + timedelta(days=6)).isoformat()
        assert row["ease"] == pytest.approx(2.7)
    db.close()
    # A wrong answer resets that question to tomorrow, repetitions 0,
    # ease down by 0.32 (and never below 1.3).
    _answer_lesson(c, db_path, lesson_id=1, correct=False)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    rows = db.execute(
        "SELECT * FROM reviews WHERE user_id = ?", (uid,)
    ).fetchall()
    for row in rows:
        assert row["interval_days"] == 1 and row["repetitions"] == 0
        assert row["due"] == (today + timedelta(days=1)).isoformat()
        assert row["ease"] == pytest.approx(2.7 - 0.32)
    db.close()


def test_phase4_due_review_and_revise(client):
    c, db_path = client
    _register(c)
    uid = _student_id(db_path)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    # All four reviews are due tomorrow: nothing due today.
    r = c.get("/progress")
    assert "Nothing due for revision today" in r.data.decode()
    assert c.get("/revise").status_code == 302  # nothing due
    # Simulate tomorrow: move one review's due date to yesterday.
    db = sqlite3.connect(db_path)
    yesterday = (date.today() - timedelta(days=1)).isoformat()
    db.execute(
        "UPDATE reviews SET due = ? WHERE user_id = ? AND question_id = 1",
        (yesterday, uid),
    )
    db.commit()
    db.close()
    r = c.get("/progress")
    body = r.data.decode()
    assert "Due today" in body and "Start revision" in body
    # /revise serves the overdue question (question 1).
    r = c.get("/revise")
    assert r.status_code == 200
    m = re.search(r'name="question_id" value="(\d+)"', r.data.decode())
    assert m and int(m.group(1)) == 1
    # Answering it counts as a normal quiz answer and reschedules it.
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    right = db.execute(
        "SELECT correct FROM questions WHERE id = 1"
    ).fetchone()["correct"]
    db.close()
    r = _post(c, "/quiz/1/answer", data={"question_id": "1", "choice": right},
               follow_redirects=True)
    assert r.status_code == 200
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    assert db.execute(
        "SELECT COUNT(*) FROM answers WHERE user_id = ?", (uid,)
    ).fetchone()[0] == 5
    row = db.execute(
        "SELECT * FROM reviews WHERE user_id = ? AND question_id = 1",
        (uid,),
    ).fetchone()
    assert row["repetitions"] == 2 and row["interval_days"] == 6
    db.close()


def test_phase4_recommendations_weakest_first(client):
    c, db_path = client
    _register(c, grade="1")
    uid = _student_id(db_path)
    # Maths all wrong (lessons 1+2), English all right (lessons 4+5).
    _answer_lesson(c, db_path, lesson_id=1, correct=False)
    _answer_lesson(c, db_path, lesson_id=2, correct=False)
    _answer_lesson(c, db_path, lesson_id=4, correct=True)
    _answer_lesson(c, db_path, lesson_id=5, correct=True)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    from app.ml import recommendations

    recs = recommendations(db, uid, grade=1)
    db.close()
    assert recs
    # Weakest topic (Maths, 0%) comes first — not the next lesson,
    # and not the mastered subject.
    assert recs[0]["kind"] == "weak_topic"
    assert "Maths" in recs[0]["label"]
    assert all(r["kind"] in ("review", "weak_topic", "next_lesson")
               for r in recs)
    assert all("English" not in r["label"] or r["kind"] == "next_lesson"
               for r in recs if r["kind"] == "weak_topic")
    # The progress page shows the Maths recommendation before the
    # next-lesson recommendation.
    r = c.get("/progress")
    body = r.data.decode()
    assert "What to study next" in body
    section = body.split("What to study next")[1].split("Due today")[0]
    assert "Maths" in section
    assert section.index("Maths") < section.index("Next lesson")


def test_phase4_analytics(client):
    c, db_path = client
    # Empty state first: no answers at all.
    _register_teacher(c)
    r = c.get("/teacher")
    body = r.data.decode()
    assert "No real answers yet" in body
    assert "Answers per day" in body
    c.get("/logout")
    # Ayesha: weak in Maths (0/4), strong in English (4/4).
    _register(c, username="ayesha", grade="1")
    _answer_lesson(c, db_path, lesson_id=1, correct=False)
    _answer_lesson(c, db_path, lesson_id=4, correct=True)
    c.get("/logout")
    # Bilal: strong in Maths (4/4).
    _register(c, username="bilal", grade="1")
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    c.get("/logout")
    _register_teacher(c, username="sir_ahmed")
    r = c.get("/teacher")
    body = r.data.decode()
    # Weak topics sorted ascending: Maths (4/8 = 50%) before English.
    weak_section = body.split("Weak topics")[1].split("Students")[0]
    assert weak_section.index("Maths") < weak_section.index("English")
    assert "4/8" in weak_section  # sample size shown with the number
    # Per-student mastery summaries with sample sizes.
    assert "0 mastered · 2 in progress" in body  # Ayesha
    assert "0 mastered · 1 in progress" in body  # Bilal
    # Answers per day: all 12 answers happened today.
    assert "12 real answers in the last 14 days" in body
    assert f"{date.today().isoformat()} — 12 answers" in body
    # Direct check of the analytics helper.
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    from app.ml import answers_per_day

    per_day, total = answers_per_day(db, days=14)
    assert total == 12 and len(per_day) == 14
    assert per_day[-1]["date"] == date.today().isoformat()
    assert per_day[-1]["n"] == 12
    assert all(d["n"] == 0 for d in per_day[:-1])
    db.close()


def test_phase4_parent_mastery_summary(client):
    c, db_path = client
    _register(c, grade="1")
    # Two perfect passes on lesson 1: Maths mastered (8 answers, 100%).
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    db = sqlite3.connect(db_path)
    code = db.execute(
        "SELECT link_code FROM users WHERE username = 'ayesha'"
    ).fetchone()[0]
    db.close()
    c.get("/logout")
    _register_parent(c)
    _post(c, "/parent", data={"child_username": "ayesha", "link_code": code},
           follow_redirects=True)
    r = c.get("/parent")
    body = r.data.decode()
    assert "1 subject mastered" in body
    assert "8 answers" in body


# --- Phase 5: search, settings, profile, announcements ---

def test_phase5_search_requires_login(client):
    c, _ = client
    assert c.get("/search?q=Newton").status_code == 302


def test_phase5_search_finds_lesson_and_nothing_for_nonsense(client):
    c, _ = client
    _register(c)
    # Empty query: friendly prompt, no results, no crash.
    r = c.get("/search")
    assert r.status_code == 200
    assert "Type something to search" in r.data.decode()
    # "Newton" finds the Class 9 Physics lesson (title + body match).
    r = c.get("/search?q=Newton")
    body = r.data.decode()
    assert r.status_code == 200
    assert "Newton" in body
    assert "Physics" in body and "Class 9" in body
    assert "/lesson/" in body  # results link to the lesson
    # A story keyword finds the matching story.
    r = c.get("/search?q=goat")
    body = r.data.decode()
    assert "Ali and the Lost Goat" in body
    assert "/story/ali-and-the-lost-goat" in body
    # Nonsense finds nothing, honestly.
    r = c.get("/search?q=zzzzqqqxxy")
    body = r.data.decode()
    assert "Nothing found" in body
    assert "zzzzqqqxxy" in body


def test_phase5_search_question_links_to_quiz(client):
    c, _ = client
    _register(c)
    # "Newton's second law" is a Class 9 Physics question; the result
    # links to that lesson's quiz.
    r = c.get("/search?q=Newton%27s+second+law")
    body = r.data.decode()
    assert r.status_code == 200
    assert "Newton" in body
    assert "/quiz/" in body


def test_phase5_settings_change_persists(client):
    c, db_path = client
    _register(c)  # Ayesha Khan, grade 5, English
    r = c.get("/settings")
    assert r.status_code == 200
    assert b"Ayesha Khan" in r.data
    # Change name + language + class + simple mode.
    r = _post(c, "/settings", data={
        "form": "profile", "full_name": "Ayesha Malik", "grade": "6",
        "lang": "ur", "simple_mode": "on"}, follow_redirects=True)
    assert b"Settings saved" in r.data
    # The settings page now renders in Urdu and shows the new name.
    r = c.get("/settings")
    body = r.data.decode()
    assert "Ayesha Malik" in body
    assert "اسباق" in body  # Lessons in Urdu — language persisted
    # The database holds the new name and class.
    db = sqlite3.connect(db_path)
    row = db.execute(
        "SELECT full_name, grade FROM users WHERE username = 'ayesha'"
    ).fetchone()
    assert row == ("Ayesha Malik", 6)
    db.close()


def test_phase5_settings_validation(client):
    c, db_path = client
    _register(c)
    # Empty name is rejected; bad grade is rejected.
    r = _post(c, "/settings", data={
        "form": "profile", "full_name": "", "grade": "5", "lang": "en"},
        follow_redirects=True)
    assert b"full name" in r.data
    r = _post(c, "/settings", data={
        "form": "profile", "full_name": "Ayesha Khan", "grade": "13",
        "lang": "en"}, follow_redirects=True)
    assert b"Pick a class from 1 to 12" in r.data
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT grade FROM users WHERE username = 'ayesha'"
    ).fetchone()[0] == 5
    db.close()


def test_phase5_password_change(client):
    c, _ = client
    _register(c, password="pass1234")
    # Wrong current password is rejected.
    r = _post(c, "/settings", data={
        "form": "password", "current_password": "nope1234",
        "new_password": "newpass99", "confirm_password": "newpass99"},
        follow_redirects=True)
    assert b"current password is wrong" in r.data
    # Too-short new password is rejected.
    r = _post(c, "/settings", data={
        "form": "password", "current_password": "pass1234",
        "new_password": "short", "confirm_password": "short"},
        follow_redirects=True)
    assert b"at least 8 characters" in r.data
    # Mismatched confirmation is rejected.
    r = _post(c, "/settings", data={
        "form": "password", "current_password": "pass1234",
        "new_password": "newpass99", "confirm_password": "otherpass"},
        follow_redirects=True)
    assert b"do not match" in r.data
    # A good change works, and the old password stops working.
    r = _post(c, "/settings", data={
        "form": "password", "current_password": "pass1234",
        "new_password": "newpass99", "confirm_password": "newpass99"},
        follow_redirects=True)
    assert b"Password changed" in r.data
    c.get("/logout")
    r = _post(c, "/login", data={"username": "ayesha", "password": "pass1234"},
               follow_redirects=True)
    assert b"Wrong username or password" in r.data
    r = _post(c, "/login", data={"username": "ayesha", "password": "newpass99"},
               follow_redirects=True)
    assert b"Welcome back" in r.data


def test_phase5_profile_shows_code_badges_and_stats(client):
    c, db_path = client
    assert c.get("/profile").status_code == 302  # login required
    _register(c)
    db = sqlite3.connect(db_path)
    code = db.execute(
        "SELECT link_code FROM users WHERE username = 'ayesha'"
    ).fetchone()[0]
    db.close()
    # Earn a badge first so the profile has something to show.
    _answer_lesson_correctly(c, db_path, lesson_id=1)
    r = c.get("/profile")
    body = r.data.decode()
    assert r.status_code == 200
    assert "Ayesha Khan" in body and "ayesha" in body
    assert "student" in body and "Class" in body
    assert code in body  # the 6-character parent-linking code
    assert "Perfect Quiz" in body  # badge earned
    assert "Questions answered" in body and "4" in body
    assert "Current streak" in body
    # Sidebar and topbar link to the profile.
    assert "/profile" in body
    # No certificate yet: honest empty state, not a broken link.
    assert "No certificates yet" in body
    # Pass the Class 5 exam: the certificate now appears on the profile.
    _take_exam(c, db_path, grade=5)
    r = c.get("/profile")
    body = r.data.decode()
    assert "Class 5 certificate" in body
    assert "/certificate/5" in body


def test_phase5_announcements_teacher_to_student(client):
    c, db_path = client
    # The announcements table exists on a fresh database.
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT COUNT(*) FROM announcements"
    ).fetchone()[0] == 0
    db.close()
    # A student cannot post an announcement.
    _register(c)
    r = _post(c, "/announce", data={"title": "Sneaky", "body": "I am a student"},
               follow_redirects=True)
    assert "Teacher dashboard" not in r.data.decode()
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT COUNT(*) FROM announcements"
    ).fetchone()[0] == 0
    db.close()
    c.get("/logout")
    # A teacher posts one from the dashboard.
    _register_teacher(c)
    r = c.get("/teacher")
    assert "Post an announcement" in r.data.decode()
    r = _post(c, "/announce", data={
        "title": "Exam on Friday",
        "body": "Bring your books and a pencil."},
        follow_redirects=True)
    assert b"Announcement posted" in r.data
    assert b"Exam on Friday" in r.data  # teacher sees their own post
    db = sqlite3.connect(db_path)
    row = db.execute(
        "SELECT title, body FROM announcements"
    ).fetchone()
    assert row == ("Exam on Friday", "Bring your books and a pencil.")
    db.close()
    # The student sees it on their home page, newest first, with the
    # teacher's name and date.
    c.get("/logout")
    _post(c, "/login", data={"username": "ayesha", "password": "pass1234"},
           follow_redirects=True)
    r = c.get("/")
    body = r.data.decode()
    assert "Latest announcements" in body
    assert "Exam on Friday" in body
    assert "Bring your books and a pencil." in body
    assert "Ayesha Khan" in body  # teacher name (default full_name)
    # A teacher can delete their own announcement.
    c.get("/logout")
    _post(c, "/login", data={"username": "miss_sara", "password": "teachpass1"},
           follow_redirects=True)
    db = sqlite3.connect(db_path)
    ann_id = db.execute(
        "SELECT id FROM announcements").fetchone()[0]
    db.close()
    r = _post(c, f"/announce/{ann_id}/delete", follow_redirects=True)
    assert b"Announcement deleted" in r.data
    db = sqlite3.connect(db_path)
    assert db.execute(
        "SELECT COUNT(*) FROM announcements"
    ).fetchone()[0] == 0
    db.close()


# --- Phase 6: young-learner mode (Classes 1-2) ---

def test_phase6_grade1_gets_young_mode_grade5_does_not(client):
    c, _ = client
    _register(c, username="little", grade="1")
    r = c.get("/")
    body = r.data.decode()
    assert r.status_code == 200
    assert 'class="young-mode"' in body  # auto-on for Class 1
    assert "Tap the picture" in body  # picture quiz is the first action
    c.get("/logout")
    _register(c, username="older", grade="5")
    r = c.get("/")
    body = r.data.decode()
    assert 'class="young-mode"' not in body
    assert "Tap the picture" not in body


def test_phase6_grade2_gets_young_mode_grade3_does_not(client):
    c, _ = client
    _register(c, username="little2", grade="2")
    assert 'class="young-mode"' in c.get("/").data.decode()
    c.get("/logout")
    _register(c, username="older3", grade="3")
    assert 'class="young-mode"' not in c.get("/").data.decode()


def test_phase6_young_mode_toggle_in_settings(client):
    c, db_path = client
    _register(c, grade="5")  # not auto-on for Class 5
    assert 'class="young-mode"' not in c.get("/").data.decode()
    # The settings page offers the toggle.
    r = c.get("/settings")
    assert "Big buttons" in r.data.decode()
    # Turning it on adds the young-mode class everywhere.
    r = _post(c, "/settings", data={
        "form": "profile", "full_name": "Ayesha Khan", "grade": "5",
        "lang": "en", "young_mode": "on"}, follow_redirects=True)
    assert b"Settings saved" in r.data
    assert 'class="young-mode"' in c.get("/").data.decode()
    # Turning it off again removes the class for a Class 5 student.
    _post(c, "/settings", data={
        "form": "profile", "full_name": "Ayesha Khan", "grade": "5",
        "lang": "en"}, follow_redirects=True)
    assert 'class="young-mode"' not in c.get("/").data.decode()
    # A Class 1 student stays in young mode even with the box unticked.
    c.get("/logout")
    _register(c, username="little", grade="1")
    _post(c, "/settings", data={
        "form": "profile", "full_name": "Little One", "grade": "1",
        "lang": "en"}, follow_redirects=True)
    assert 'class="young-mode"' in c.get("/").data.decode()


def test_phase6_readaloud_script_served_and_offline(client):
    c, _ = client
    r = c.get("/static/readaloud.js")
    assert r.status_code == 200
    js = r.data.decode()
    assert "speechSynthesis" in js
    assert "ostSpeak" in js and "ostStop" in js
    # No external URLs, no CDN: only the word "CDN" in a comment is
    # allowed, never an actual address.
    assert "http://" not in js and "https://" not in js
    assert "src=" not in js and "fetch(" not in js
    # Every page loads the script.
    _register(c, grade="1")
    assert b"readaloud.js" in c.get("/").data


def test_phase6_young_mode_listen_buttons(client):
    c, _ = client
    _register(c, username="little", grade="1")
    # Lesson page: young class, big Listen button, big picture icon.
    r = c.get("/lesson/1")
    body = r.data.decode()
    assert 'class="young-mode"' in body
    assert "Listen" in body and "young-hero-icon" in body
    assert "Start Quiz" in body  # one big action, not "Take the quiz"
    assert "All lessons" not in body  # nothing else competing
    # Quiz page: one question, Listen button, four huge options.
    r = c.get("/quiz/1")
    body = r.data.decode()
    assert 'class="young-mode"' in body and "Listen" in body
    assert "Question 1 of" not in body  # progress bar hidden in young mode
    assert body.count('class="option"') == 4
    # Feedback page: Listen button reads the result + explanation.
    m = re.search(r'name="question_id" value="(\d+)"', body)
    assert m, "quiz page must show a question"
    r = _post(c, "/quiz/1/answer",
               data={"question_id": m.group(1), "choice": "A"},
               follow_redirects=True)
    body = r.data.decode()
    assert 'class="young-mode"' in body and "Listen" in body
    assert "Next question" in body
    assert "My progress" not in body  # one big action only


def test_phase6_young_lessons_show_picture_cards(client):
    c, _ = client
    _register(c, username="little", grade="1")
    r = c.get("/lessons")
    body = r.data.decode()
    assert 'class="young-mode"' in body
    assert "young-subject-card" in body
    assert "Board-exam practice" not in body  # not for Class 1-2
    # Subject icons are the cards: Maths, English, Science present.
    assert "🔢" in body and "🔤" in body and "🔬" in body
    # A grade-5 student still gets the full text list + board panel.
    c.get("/logout")
    _register(c, username="older", grade="5")
    r = c.get("/lessons")
    body = r.data.decode()
    assert "young-subject-card" not in body
    assert "Board-exam practice" in body
    assert "Counting &amp; Addition" in body or "Counting" in body


def test_phase6_young_mode_css_big_targets(client):
    c, _ = client
    r = c.get("/static/style.css")
    assert r.status_code == 200
    css = r.data.decode()
    assert "young-mode" in css
    m = re.search(r"body\.young-mode \.btn \{[^}]*min-height:\s*(\d+)px",
                  css)
    assert m and int(m.group(1)) >= 64, "buttons must be >= 64px tall"
    m = re.search(r"body\.young-mode \.option \{[^}]*min-height:\s*(\d+)px",
                  css)
    assert m and int(m.group(1)) >= 64, "quiz options must be >= 64px tall"
    m = re.search(r"body\.young-mode \.btn \{[^}]*font-size:\s*([\d.]+)rem",
                  css)
    assert m and float(m.group(1)) * 16 >= 20, "button text must be >= 20px"
    assert "width: 100%" in css  # full-width buttons on small screens


# --- Phase 16: Mistake Notebook + bookmarks -----------------------------

def _answer_one(client, lesson_id, choice):
    r = client.get(f"/quiz/{lesson_id}")
    m = re.search(r'name="question_id" value="(\d+)"', r.data.decode())
    assert m
    return _post(client, 
        f"/quiz/{lesson_id}/answer",
        data={"question_id": m.group(1), "choice": choice},
        follow_redirects=True,
    ), int(m.group(1))


def test_mistake_notebook_collects_and_clears(client):
    c, db_path = client
    _register(c)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    # Answer the first quiz question deliberately wrong.
    r = c.get("/quiz/1")
    qid = int(re.search(r'name="question_id" value="(\d+)"',
                        r.data.decode()).group(1))
    correct = conn.execute(
        "SELECT correct FROM questions WHERE id=?", (qid,)).fetchone()[0]
    wrong_choice = next(x for x in "ABCD" if x != correct)
    _post(c, "/quiz/1/answer",
           data={"question_id": qid, "choice": wrong_choice},
           follow_redirects=True)
    body = c.get("/mistakes").data.decode()
    assert "Printable worksheet" in body
    assert "Answer key" in c.get("/mistakes/print").data.decode()
    # Answering it correctly removes it from the notebook.
    uid = conn.execute("SELECT id FROM users LIMIT 1").fetchone()[0]
    conn.execute(
        "INSERT INTO answers (user_id, question_id, subject, difficulty,"
        " correct, accuracy_before, streak_before, level_before)"
        " SELECT user_id, question_id, subject, difficulty, 1,"
        " accuracy_before, streak_before, level_before FROM answers"
        " WHERE question_id=? LIMIT 1", (qid,))
    conn.commit()
    from app.ml import mistake_notebook
    assert qid not in [m["question_id"]
                       for m in mistake_notebook(conn, uid)]


def test_bookmarks_toggle_and_list(client):
    c, _ = client
    _register(c)
    r = c.get("/bookmarks")
    assert "No bookmarks yet" in r.data.decode()
    _post(c, "/lesson/1/bookmark", follow_redirects=True)
    r = c.get("/bookmarks")
    assert "Open lesson" in r.data.decode()
    assert "No bookmarks yet" not in r.data.decode()
    # Toggling again removes it; other users never see it.
    _post(c, "/lesson/1/bookmark", follow_redirects=True)
    assert "No bookmarks yet" in c.get("/bookmarks").data.decode()
    c.get("/logout")
    _register(c, username="bilal")
    assert "No bookmarks yet" in c.get("/bookmarks").data.decode()


def test_study_plan_route_and_logic(client):
    from datetime import date, timedelta
    c, db_path = client
    _register(c)
    assert "Tell me your exam date" in c.get("/plan").data.decode()
    exam = date.today() + timedelta(days=5)
    r = _post(c, "/plan", data={"exam_date": exam.isoformat()},
               follow_redirects=True)
    body = r.data.decode()
    assert "5 days" in body and "Today" in body
    # Past dates are rejected, never stored.
    past = (date.today() - timedelta(days=1)).isoformat()
    _post(c, "/plan", data={"exam_date": past}, follow_redirects=True)
    conn = sqlite3.connect(db_path)
    stored = conn.execute("SELECT exam_date FROM users LIMIT 1").fetchone()[0]
    assert stored == exam.isoformat()
    # Logic: last day is revision-only, weak subjects appear.
    from app.ml import study_plan
    conn.row_factory = sqlite3.Row
    uid = conn.execute("SELECT id FROM users LIMIT 1").fetchone()[0]
    p = study_plan(conn, uid, 5, exam)
    assert p["days_left"] == 5 and len(p["days"]) == 5
    assert p["days"][-1]["subjects"] == []
    assert p["days"][0]["subjects"]


def test_phase18_difficulty_adaptation():
    from app.ml import Engine, _recent_weighted_accuracy
    e = Engine()  # cold start: accuracy rule, no model yet
    assert e.choose_difficulty(0.95, 3, 5, "Maths", True) == 3
    assert e.choose_difficulty(0.65, 1, 5, "Maths", True) == 2
    assert e.choose_difficulty(0.30, 0, 5, "Maths", False) == 1
    # Difficulty-weighted mastery: hard-right beats easy-right history.
    easy = _recent_weighted_accuracy([1, 0], [1, 1])
    hard = _recent_weighted_accuracy([1, 0], [3, 1])
    assert hard > easy
    assert _recent_weighted_accuracy([1, 1], [3, 3]) == 1.0
    assert _recent_weighted_accuracy([0, 0], [3, 3]) == 0.0


def test_phase19_security_headers_and_csrf_origin(client):
    c, _ = client
    r = c.get("/")
    assert r.headers["X-Content-Type-Options"] == "nosniff"
    assert r.headers["X-Frame-Options"] == "DENY"
    assert "default-src 'self'" in r.headers["Content-Security-Policy"]
    # Cross-site POST (foreign Origin) is refused; same-site is fine.
    r = _post(c, "/login", data={"username": "x", "password": "y"},
               headers={"Origin": "https://evil.example"})
    assert r.status_code == 403
    r = _post(c, "/login", data={"username": "x", "password": "y"},
               headers={"Origin": "http://localhost"})
    assert r.status_code == 200


def test_phase19_login_throttle(client):
    c, _ = client
    _register(c)
    c.get("/logout")
    for _ in range(8):
        _post(c, "/login", data={"username": "ayesha",
                               "password": "wrong-password"})
    r = _post(c, "/login", data={"username": "ayesha",
                               "password": "secret123"},
               follow_redirects=True)
    assert "Too many wrong tries" in r.data.decode()


def test_phase21_mock_exam_flow_and_analysis(client):
    c, db_path = client
    _register(c, grade="10")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    # Landing page offers the student's own board class.
    body = c.get("/mock").data.decode()
    assert "Start mock" in body and "No mocks yet" in body
    # Non-board grades are refused.
    r = c.get("/mock/5", follow_redirects=True)
    assert "Classes 9, 10, 11 and 12" in r.data.decode()
    # Paper: 20 questions, timer present, balanced across subjects.
    body = c.get("/mock/10").data.decode()
    qids = [int(x) for x in re.findall(r'name="q_(\d+)"', body)]
    qids = list(dict.fromkeys(qids))
    assert len(qids) == 20
    assert 'id="timer-text"' in body and "20 minutes" in body
    subjects = [conn.execute(
        "SELECT subject FROM questions WHERE id=?", (q,)).fetchone()[0]
        for q in qids]
    assert len(set(subjects)) == 8  # every Class 10 board subject
    # Answer half right, leave the rest unanswered (timer ran out).
    data = {}
    for qid in qids[:10]:
        data[f"q_{qid}"] = conn.execute(
            "SELECT correct FROM questions WHERE id=?",
            (qid,)).fetchone()[0]
    r = _post(c, "/mock/10", data=data, follow_redirects=True)
    body = r.data.decode()
    assert "10 / 20" in body and "50%" in body
    assert "Subject analysis" in body and "Work on" in body
    # Result saved with timing; answers recorded as real answers.
    row = conn.execute("SELECT * FROM mock_results").fetchone()
    assert row["total"] == 20 and row["correct"] == 10
    assert row["seconds_allowed"] == 1200
    assert 0 <= row["seconds_used"] <= 1200
    assert conn.execute("SELECT COUNT(*) FROM mock_answers").fetchone()[0] == 20
    assert conn.execute(
        "SELECT COUNT(*) FROM answers WHERE is_synthetic=0"
    ).fetchone()[0] == 20
    # Wrong/unanswered mock questions feed the Mistake Notebook.
    from app.ml import mistake_notebook
    uid = conn.execute("SELECT id FROM users LIMIT 1").fetchone()[0]
    notebook_ids = {m["question_id"] for m in mistake_notebook(conn, uid)}
    assert set(qids[10:]) <= notebook_ids
    # Past mocks listed; another student cannot open this result.
    assert "Analysis" in c.get("/mock").data.decode()
    c.get("/logout")
    _register(c, username="bilal", grade="10")
    r = c.get(f"/mock/result/{row['id']}", follow_redirects=True)
    assert "not yours to open" in r.data.decode()


def test_phase21_mock_breakdown_and_band():
    from app.ml import mock_band, subject_breakdown
    assert mock_band(80) == "Excellent" and mock_band(70) == "Very good"
    assert mock_band(60) == "Pass" and mock_band(59) == "Keep practising"
    rows = [({"subject": "Maths"}, "A", True),
            ({"subject": "Maths"}, "B", False),
            ({"subject": "Physics"}, "A", True)]
    out = subject_breakdown(rows)
    assert out[0]["subject"] == "Maths" and out[0]["pct"] == 50
    assert out[1]["subject"] == "Physics" and out[1]["pct"] == 100


def test_phase22_plan_advances_rest_day_and_tickoff(client):
    from datetime import date, timedelta
    c, db_path = client
    _register(c)  # Class 5
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    uid = conn.execute("SELECT id FROM users LIMIT 1").fetchone()[0]
    # Give Maths two extra lessons so the queue can advance.
    for i, title in enumerate(["Maths Extra One", "Maths Extra Two"]):
        conn.execute(
            "INSERT INTO lessons (subject, level, title, title_urdu, body,"
            " sort_order) VALUES ('Maths', 5, ?, ?, 'body', ?)",
            (title, title, 90 + i))
    conn.commit()
    from app.ml import study_plan
    exam = date.today() + timedelta(days=21)
    p = study_plan(conn, uid, 5, exam)
    maths_titles = [s["lesson_title"] for d in p["days"]
                    for s in d["subjects"] if s["subject"] == "Maths"
                    and s["lesson_title"]]
    # Advances lesson by lesson, never repeats the first lesson.
    assert len(maths_titles) == len(set(maths_titles)) == 3
    # Rest day every seventh day in a 10+ day plan; last day light.
    assert p["days"][6]["is_rest"] and p["days"][6]["subjects"] == []
    assert "Rest day" in p["days"][6]["note"]
    assert p["days"][-1]["subjects"] == []
    # Tick off today's first planned lesson through the route.
    _post(c, "/plan", data={"exam_date": exam.isoformat()},
           follow_redirects=True)
    today_item = p["days"][0]["subjects"][0]
    r = _post(c, "/plan/done",
               data={"plan_date": date.today().isoformat(),
                     "lesson_id": today_item["lesson_id"]},
               follow_redirects=True)
    assert "Plan lesson done" in r.data.decode()
    assert "ticked off" in c.get("/plan").data.decode()
    p2 = study_plan(conn, uid, 5, exam)
    assert p2["adherence_7d"] == 1
    assert p2["days"][0]["subjects"][0]["done"] is True
    # Future days cannot be ticked early.
    future = (date.today() + timedelta(days=2)).isoformat()
    r = _post(c, "/plan/done",
               data={"plan_date": future,
                     "lesson_id": today_item["lesson_id"]},
               follow_redirects=True)
    assert "has not come yet" in r.data.decode()
    # Untick works too.
    _post(c, "/plan/done",
           data={"plan_date": date.today().isoformat(),
                 "lesson_id": today_item["lesson_id"]},
           follow_redirects=True)
    assert study_plan(conn, uid, 5, exam)["adherence_7d"] == 0


def test_phase22_activity_streak(client):
    from datetime import date, timedelta
    c, db_path = client
    _register(c)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    uid = conn.execute("SELECT id FROM users LIMIT 1").fetchone()[0]
    qid = conn.execute("SELECT id FROM questions LIMIT 1").fetchone()[0]
    from app.ml import activity_streak
    assert activity_streak(conn, uid) == {"streak": 0,
                                          "answered_today": 0}
    # Studied yesterday and the day before, not yet today: streak = 2.
    for days_ago in (1, 2):
        when = (date.today() - timedelta(days=days_ago)).isoformat()
        conn.execute(
            "INSERT INTO answers (user_id, question_id, subject,"
            " difficulty, correct, accuracy_before, streak_before,"
            " level_before, answered_at) VALUES (?, ?, 'Maths', 1, 1,"
            " 0.5, 0, 1, ?)", (uid, qid, when + " 10:00:00"))
    conn.commit()
    s = activity_streak(conn, uid)
    assert s["streak"] == 2 and s["answered_today"] == 0
    body = c.get("/").data.decode()
    assert "day study streak" in body and "5 minutes counts" in body


def test_phase23_parent_weekly_summary_and_report(client):
    c, db_path = client
    _register(c, grade="10")
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    child = conn.execute("SELECT * FROM users LIMIT 1").fetchone()
    # Real activity: sit a mock (14 right, 6 unanswered).
    body = c.get("/mock/10").data.decode()
    qids = list(dict.fromkeys(
        int(x) for x in re.findall(r'name="q_(\d+)"', body)))
    data = {f"q_{q}": conn.execute(
        "SELECT correct FROM questions WHERE id=?", (q,)).fetchone()[0]
        for q in qids[:14]}
    _post(c, "/mock/10", data=data, follow_redirects=True)
    from app.ml import weekly_summary
    w = weekly_summary(conn, child["id"], 10)
    assert w["this_week"]["n"] == 20 and w["this_week"]["correct"] == 14
    assert w["this_week"]["pct"] == 70
    assert w["mistakes_open"] == 6
    assert len(w["mocks_7d"]) == 1
    # Parent links and sees the weekly card + printable report.
    c.get("/logout")
    _register_parent(c)
    _post(c, "/parent", data={"child_username": "ayesha",
                            "link_code": child["link_code"]},
           follow_redirects=True)
    body = c.get("/parent").data.decode()
    assert "this week" in body and "20 questions" in body
    assert "Printable weekly report" in body
    body = c.get(f"/parent/report/{child['id']}").data.decode()
    assert "Weekly report" in body and "70% correct" in body
    assert "Mock exams this week" in body
    # An unlinked parent cannot open the report.
    c.get("/logout")
    _register_parent(c, username="other_parent")
    r = c.get(f"/parent/report/{child['id']}", follow_redirects=True)
    assert "not linked to your account" in r.data.decode()


def test_phase24_friendly_404(client):
    c, _ = client
    r = c.get("/no-such-page-here")
    assert r.status_code == 404
    body = r.data.decode()
    assert "Page not found" in body and "Offline School Tutor" in body


def test_phase24_export_my_answers_csv(client):
    c, _ = client
    _register(c)
    _answer_all(c, lesson_id=1)
    r = c.get("/progress/export.csv")
    assert r.status_code == 200
    assert r.mimetype == "text/csv"
    lines = r.data.decode().strip().splitlines()
    assert lines[0] == "answered_at,subject,lesson,question,difficulty,correct"
    assert len(lines) == 5  # header + 4 real answers, nobody else's
    # Another student exports only their own (empty) record.
    c.get("/logout")
    _register(c, username="bilal")
    lines = c.get("/progress/export.csv").data.decode().strip().splitlines()
    assert len(lines) == 1


def test_phase24_teacher_backup_and_restore(client):
    import io
    c, db_path = client
    _register_teacher(c)
    # Backup downloads a real SQLite file.
    r = c.get("/teacher/backup.db")
    assert r.status_code == 200
    assert r.data[:16] == b"SQLite format 3\x00"
    backup = r.data
    # A junk file is refused and changes nothing.
    r = _post(c, "/teacher/restore",
               data={"backup_file": (io.BytesIO(b"not a database"),
                                     "junk.db")},
               content_type="multipart/form-data",
               follow_redirects=True)
    assert "not a tutor backup" in r.data.decode()
    # Restoring the real backup works and keeps a safety copy.
    r = _post(c, "/teacher/restore",
               data={"backup_file": (io.BytesIO(backup), "backup.db")},
               content_type="multipart/form-data",
               follow_redirects=True)
    assert "Backup restored" in r.data.decode()
    import glob
    import os
    assert glob.glob(os.path.join(os.path.dirname(db_path),
                                  "tutor-pre-restore-*.db"))
    # Students cannot back up or restore.
    _register(c, username="ayesha")
    r = c.get("/teacher/backup.db", follow_redirects=True)
    assert "Only teachers" in r.data.decode()


# --- Phase 25: board content depth + idempotent seed upgrade ---

def test_phase25_board_content_doubled_and_seed_idempotent(client):
    c, db_path = client
    _register(c, grade="10")
    _answer_all(c, lesson_id=1)
    db = sqlite3.connect(db_path)
    # Three lessons per subject per board class (Phase 30); 96 q/class.
    for grade in (9, 10, 11, 12):
        rows = db.execute(
            "SELECT subject, COUNT(*) FROM lessons WHERE level = ?"
            " GROUP BY subject", (grade,)).fetchall()
        assert len(rows) == 8 and all(n == 3 for _, n in rows)
    assert db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0] == 240
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 960
    db.close()
    # Restarting (seed runs again) adds nothing and keeps real data.
    app2 = create_app({"TESTING": True, "DATABASE": db_path})
    assert app2 is not None
    db = sqlite3.connect(db_path)
    assert db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0] == 240
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 960
    assert db.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 1
    assert db.execute("SELECT COUNT(*) FROM answers").fetchone()[0] == 4
    # Simulate a pre-Phase-25 database: remove one new board lesson
    # and its questions; the next startup must restore exactly those,
    # still without touching the student's real answers.
    lid = db.execute(
        "SELECT id FROM lessons WHERE level = 10 AND subject = 'Physics'"
        " ORDER BY id DESC LIMIT 1").fetchone()[0]
    db.execute("DELETE FROM questions WHERE lesson_id = ?", (lid,))
    db.execute("DELETE FROM lessons WHERE id = ?", (lid,))
    db.commit()
    db.close()
    create_app({"TESTING": True, "DATABASE": db_path})
    db = sqlite3.connect(db_path)
    assert db.execute("SELECT COUNT(*) FROM lessons").fetchone()[0] == 240
    assert db.execute("SELECT COUNT(*) FROM questions").fetchone()[0] == 960
    assert db.execute("SELECT COUNT(*) FROM answers").fetchone()[0] == 4
    db.close()


# --- Phase 26: mock exam v2 (subject paper, negative marking, trend)
#     + Urdu/Sindhi labels for mock/plan/parent pages ---

def test_phase26_subject_mock_negative_marking_and_trend(client):
    c, db_path = client
    _register(c, grade="10")
    # Start a Physics-only mock with negative marking.
    r = _post(c, "/mock/start", data={"grade": "10", "subject": "Physics",
                                    "negative": "1"},
               follow_redirects=True)
    body = r.data.decode()
    assert "Physics" in body and "Negative marking is ON" in body
    qids = re.findall(r'name="q_(\d+)"', body)
    qids = list(dict.fromkeys(qids))
    assert len(qids) == 10  # subject mock caps at 10 (3 Physics lessons)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    data = {}
    for i, qid in enumerate(qids):
        row = conn.execute(
            "SELECT subject, correct FROM questions WHERE id = ?",
            (qid,)).fetchone()
        assert row["subject"] == "Physics"
        if i < 4:
            data[f"q_{qid}"] = row["correct"]          # 4 correct
        elif i < 6:
            data[f"q_{qid}"] = "A" if row["correct"] != "A" else "B"
        # the rest left blank: no penalty
    r = _post(c, "/mock/10", data=data, follow_redirects=True)
    body = r.data.decode()
    assert "3.5 / 10" in body and "35%" in body
    row = conn.execute("SELECT * FROM mock_results").fetchone()
    assert row["subject"] == "Physics" and row["negative"] == 1
    assert row["score"] == 3.5 and row["correct"] == 4
    # Trend + past list show the subject mock.
    body = c.get("/mock").data.decode()
    assert "My mock trend" in body and "Physics" in body
    assert "Average" in body
    # A subject that is not in the class is refused.
    r = _post(c, "/mock/start", data={"grade": "10", "subject": "Sindhi"},
               follow_redirects=True)
    assert "not in this class" in r.data.decode()
    conn.close()


def test_phase26_urdu_sindhi_labels_mock_plan_parent(client):
    c, _ = client
    _register(c, grade="10")
    c.get("/lang/ur")
    assert "وقت کے ساتھ فرضی امتحان" in c.get("/mock").data.decode()
    assert "امتحان کی تاریخ" in c.get("/plan").data.decode()
    c.get("/lang/sd")
    assert "وقت سان فرضي امتحان" in c.get("/mock").data.decode()
    assert "امتحان جي تاريخ" in c.get("/plan").data.decode()
    c.get("/logout")
    _register_parent(c)
    c.get("/lang/ur")
    assert "میرے بچے" in c.get("/parent").data.decode()
    from app.i18n import LABELS
    assert set(LABELS["en"]) == set(LABELS["ur"]) == set(LABELS["sd"])


# --- Phase 27: teacher class CSV + scheduled announcements ---

def test_phase27_teacher_class_csv_and_scheduled_announcement(client):
    c, db_path = client
    _register(c, username="ayesha", grade="10")
    _answer_all(c, lesson_id=1)
    c.get("/logout")
    _register_teacher(c)
    # Class summary CSV: one row per real student, teacher-only.
    r = c.get("/teacher/class.csv")
    assert r.status_code == 200 and r.mimetype == "text/csv"
    lines = r.data.decode().strip().splitlines()
    assert lines[0].startswith("username,full_name,class,answered")
    assert len(lines) == 2 and "ayesha" in lines[1]
    assert ",4," in lines[1]  # 4 answered
    # Schedule an announcement for tomorrow: hidden from students now,
    # visible to the teacher with a scheduled badge.
    from datetime import datetime, timedelta
    future = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M")
    r = _post(c, "/announce", data={
        "title": "Mock on Friday", "body": "Bring notebooks.",
        "publish_at": future}, follow_redirects=True)
    assert "Announcement scheduled" in r.data.decode()
    assert "scheduled for" in c.get("/teacher").data.decode()
    c.get("/logout")
    _register(c, username="bilal", grade="10")
    assert "Mock on Friday" not in c.get("/").data.decode()
    # Students cannot download the class CSV.
    r = c.get("/teacher/class.csv", follow_redirects=True)
    assert "Only teachers" in r.data.decode()
    # An announcement published now shows on the home page.
    c.get("/logout")
    _register_teacher(c, username="miss_fatima")
    _post(c, "/announce", data={"title": "Welcome back",
                              "body": "Classes resume Monday."},
           follow_redirects=True)
    c.get("/logout")
    _register(c, username="chand", grade="9")
    assert "Welcome back" in c.get("/").data.decode()


# --- Phase 31: ML v2 — forgetting-curve decay + recommendation reasons ---

def _last_answer_date(db_path, uid):
    """Date of the student's latest real answer, as stored (UTC), so
    simulated 'today' values line up with answered_at in any timezone."""
    db = sqlite3.connect(db_path)
    value = db.execute(
        "SELECT MAX(date(answered_at)) FROM answers WHERE user_id = ?",
        (uid,)).fetchone()[0]
    db.close()
    return date.fromisoformat(value)


def test_phase31_no_decay_on_the_same_day(client):
    c, db_path = client
    _register(c, grade="1")
    uid = _student_id(db_path)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    from app.ml import HALF_LIFE_DAYS, compute_mastery, decay_factor

    assert HALF_LIFE_DAYS == 30
    assert decay_factor(0) == 1.0
    assert decay_factor(30) == 0.5
    base = _last_answer_date(db_path, uid)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    m = compute_mastery(db, uid, grade=1, today=base)
    db.close()
    maths = next(s for s in m["subjects"] if s["subject"] == "Maths")
    # Practised today: no decay, effective == raw, still Mastered.
    assert maths["days_since_last_practised"] == 0
    assert maths["raw_mastery"] == 1.0
    assert maths["mastery"] == maths["raw_mastery"] == 1.0
    assert maths["band"] == "Mastered" and maths["fading"] is False
    assert maths["correct"] == 8 and maths["n"] == 8
    # A subject never answered stays honestly empty, decay or not.
    science = next(s for s in m["subjects"] if s["subject"] == "Science")
    assert science["mastery"] is None and science["raw_mastery"] is None
    assert science["days_since_last_practised"] is None
    assert science["band"] == "Not started" and science["fading"] is False


def test_phase31_decay_lowers_mastery_and_drops_band(client):
    c, db_path = client
    _register(c, grade="1")
    uid = _student_id(db_path)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    from app.ml import compute_mastery, student_mastery_summary

    base = _last_answer_date(db_path, uid)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    # 12 days without practice: 1.0 * 0.5 ** (12/30) ~= 0.758, so the
    # band honestly drops Mastered -> Practising and it is fading,
    # while the raw evidence (8/8 right) is still right there.
    m = compute_mastery(db, uid, grade=1, today=base + timedelta(days=12))
    maths = next(s for s in m["subjects"] if s["subject"] == "Maths")
    assert maths["raw_mastery"] == 1.0
    assert maths["mastery"] == pytest.approx(0.5 ** (12 / 30), abs=0.001)
    assert maths["mastery"] < maths["raw_mastery"]
    assert maths["band"] == "Practising" and maths["fading"] is True
    assert maths["days_since_last_practised"] == 12
    assert maths["correct"] == 8 and maths["n"] == 8
    lesson1 = next(lesson for lesson in m["lessons"]
                   if lesson["lesson_id"] == 1)
    assert lesson1["band"] == "Practising" and lesson1["fading"] is True
    # One half-life (30 days): estimated mastery halves.
    m30 = compute_mastery(db, uid, grade=1, today=base + timedelta(days=30))
    maths30 = next(s for s in m30["subjects"] if s["subject"] == "Maths")
    assert maths30["mastery"] == pytest.approx(0.5, abs=0.001)
    assert maths30["band"] == "Practising"
    summary = student_mastery_summary(
        db, uid, grade=1, today=base + timedelta(days=12))
    assert summary["mastered"] == 0 and summary["fading"] == 1
    assert summary["total_answers"] == 8
    db.close()


def test_phase31_recommendation_reasons_weak_review_next(client):
    c, db_path = client
    _register(c, grade="1")
    uid = _student_id(db_path)
    # Maths all wrong (0/4), English all right (4/4, not yet Mastered).
    _answer_lesson(c, db_path, lesson_id=1, correct=False)
    _answer_lesson(c, db_path, lesson_id=4, correct=True)
    base = _last_answer_date(db_path, uid)
    # Make one Maths review due exactly on the simulated today.
    db = sqlite3.connect(db_path)
    db.execute("UPDATE reviews SET due = ? WHERE user_id = ?"
               " AND question_id = 1", (base.isoformat(), uid))
    db.commit()
    db.row_factory = sqlite3.Row
    from app.ml import recommendations

    recs = recommendations(db, uid, grade=1, today=base)
    # Every recommendation carries a non-empty plain-words reason.
    assert recs and all(r["reason"].strip() for r in recs)
    review = next(r for r in recs if r["kind"] == "review")
    assert "Due for revision today" in review["reason"]
    weak = next(r for r in recs if r["kind"] == "weak_topic"
                and "Maths" in r["label"])
    assert weak["reason"] == (
        "You got 0 of 4 Maths questions right — a little practice "
        "here helps most")
    nxt = next(r for r in recs if r["kind"] == "next_lesson")
    assert nxt["reason"] == "Your next new lesson"
    # An overdue review says how long it has been waiting.
    db.execute("UPDATE reviews SET due = ? WHERE user_id = ?"
               " AND question_id = 1",
               ((base - timedelta(days=3)).isoformat(), uid))
    db.commit()
    recs = recommendations(db, uid, grade=1, today=base)
    review = next(r for r in recs if r["kind"] == "review")
    assert "due 3 days ago" in review["reason"]
    db.close()
    # The progress page shows the reasons, not just the labels.
    body = c.get("/progress").data.decode()
    section = body.split("What to study next")[1].split("Due today")[0]
    assert "Why:" in section
    assert "You got 0 of 4 Maths questions right" in section


def test_phase31_fading_recommendation_and_progress_page(client):
    c, db_path = client
    _register(c, grade="1")
    uid = _student_id(db_path)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    _answer_lesson(c, db_path, lesson_id=1, correct=True)
    base = _last_answer_date(db_path, uid)
    db = sqlite3.connect(db_path)
    db.row_factory = sqlite3.Row
    from app.ml import recommendations

    # Same day: mastered, so no fading recommendation.
    recs = recommendations(db, uid, grade=1, today=base)
    assert all(r["kind"] != "fading_topic" for r in recs)
    assert all(r["reason"].strip() for r in recs)
    # 12 days later the lesson is fading. Its SM-2 reviews are due by
    # then, so they come first — and their reason says it is fading.
    recs = recommendations(db, uid, grade=1,
                           today=base + timedelta(days=12))
    assert recs and recs[0]["kind"] == "review"
    assert "Not practised for 12 days — memory fades" in recs[0]["reason"]
    # With a long SM-2 interval (nothing due yet), the fading lesson
    # itself is recommended, with the fading reason.
    db.execute("UPDATE reviews SET due = ? WHERE user_id = ?",
               ((base + timedelta(days=40)).isoformat(), uid))
    db.commit()
    recs = recommendations(db, uid, grade=1,
                           today=base + timedelta(days=12))
    db.close()
    assert recs and all(r["reason"].strip() for r in recs)
    fading = next(r for r in recs if r["kind"] == "fading_topic")
    assert fading["lesson_id"] == 1
    assert fading["reason"] == (
        "Not practised for 12 days — memory fades, revise to keep it "
        "(you got 8 of 8 right here)")
    # Backdate the real answers and the progress page itself shows
    # the fading hint, the last-practised gap and the reason.
    db = sqlite3.connect(db_path)
    db.execute("UPDATE answers SET answered_at ="
               " datetime('now', '-12 days') WHERE user_id = ?", (uid,))
    db.commit()
    db.close()
    body = c.get("/progress").data.decode()
    assert "Fading — revise to keep it" in body
    assert "last practised" in body and "days ago" in body
    assert "Why:" in body and "memory fades" in body
    assert "estimated" in body and "8/8 right" in body


def test_phase32_rtl_for_urdu_sindhi_ltr_for_english(client):
    c, _ = client
    body = c.get("/").data.decode()
    assert '<html lang="en" dir="ltr">' in body
    c.get("/lang/ur")
    body = c.get("/").data.decode()
    assert '<html lang="ur" dir="rtl">' in body
    assert "مواد پر جائیں" in body  # skip link, localised
    c.get("/lang/sd")
    body = c.get("/").data.decode()
    assert '<html lang="sd" dir="rtl">' in body
    c.get("/lang/en")
    body = c.get("/").data.decode()
    assert '<html lang="en" dir="ltr">' in body
    # The lesson's Urdu line is RTL even on an English page, and the
    # English body block is explicitly LTR for RTL UI pages.
    _register(c, grade="5")
    lesson = c.get("/lesson/1").data.decode()
    assert 'class="urdu" dir="rtl" lang="ur"' in lesson
    assert 'id="body-en" dir="ltr" lang="en"' in lesson
    assert 'id="body-ur" dir="rtl"' in lesson


def test_phase32_skip_link_landmarks_and_aria_labels(client):
    c, _ = client
    body = c.get("/").data.decode()
    # Skip link is the first focusable element and points at <main>.
    assert body.index('class="skip-link"') < body.index("<aside")
    assert 'href="#main-content"' in body
    assert "Skip to content" in body
    assert '<main class="container" id="main-content" tabindex="-1">' in body
    assert '<header class="topbar glass">' in body
    assert 'aria-label="Toggle day/night mode"' in body
    assert 'aria-label="Open menu"' in body
    assert 'aria-label="Search lessons"' in body
    assert 'for="topbar-search-q"' in body
    # Login form inputs have associated labels.
    login = c.get("/login").data.decode()
    assert 'for="login-username"' in login and 'id="login-username"' in login
    assert 'for="login-password"' in login and 'id="login-password"' in login
    # Logged in: logout control carries an aria-label.
    _register(c, grade="5")
    body = c.get("/").data.decode()
    assert 'aria-label="Logout"' in body
    # Read-aloud button is labelled, its emoji decorative.
    lesson = c.get("/lesson/1").data.decode()
    assert 'aria-label="Listen to this lesson read aloud"' in lesson


def test_phase32_print_rtl_dark_and_focus_css(client):
    c, _ = client
    css = c.get("/static/style.css").data.decode()
    # Print: chrome hidden, black-on-white, full width, sane breaks.
    assert "@media print" in css
    print_css = css.rsplit("@media print", 1)[1]
    for needle in (".sidebar", ".topbar", ".flash", "button",
                   "background: #fff !important", "color: #000 !important",
                   "max-width: none", "page-break-inside: avoid",
                   "#certificate-card", "@page"):
        assert needle in print_css, needle
    # RTL mirroring + bidi isolation + logical properties.
    assert '[dir="rtl"] .sidebar' in css
    assert '[dir="rtl"] .bar' in css
    assert "unicode-bidi: isolate" in css
    assert "margin-inline-start: auto" in css
    assert "border-inline-start" in css
    # Accessibility: skip link, visible focus, 44px targets.
    assert ".skip-link:focus-visible" in css
    assert "outline: 3px solid var(--focus)" in css
    assert "min-height: 44px" in css
    # Dark theme: readable muted/badge/Urdu colours via variables.
    assert "--ink-soft: #aebfd3" in css
    assert "--badge-gold-ink: #fcd34d" in css
    assert "--urdu: #c4b5fd" in css


def test_phase33_csrf_missing_token_rejected(client):
    c, db_path = client
    # Login and register are not exempt: no token, no entry — even
    # with otherwise-valid data, and the reply is the friendly 403
    # page, never a traceback.
    r = c.post("/login", data={"username": "ayesha",
                               "password": "pass1234"})
    assert r.status_code == 403
    assert b"That form could not be sent" in r.data
    assert b"Traceback" not in r.data
    r = c.post("/register", data={
        "username": "ayesha", "full_name": "Ayesha Khan",
        "role": "student", "grade": "5", "password": "pass1234"})
    assert r.status_code == 403
    db = sqlite3.connect(db_path)
    assert db.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0
    # An authenticated action without a token is refused too, and
    # nothing changes behind the scenes.
    _register(c)
    r = c.post("/lesson/1/bookmark")
    assert r.status_code == 403
    assert db.execute(
        "SELECT COUNT(*) FROM bookmarks").fetchone()[0] == 0
    db.close()


def test_phase33_csrf_wrong_token_rejected(client):
    c, _ = client
    _register(c)
    c.get("/logout")
    # A made-up token on login is refused even with the right
    # password; the real token (via _post) still works.
    r = c.post("/login", data={"username": "ayesha",
                               "password": "pass1234",
                               "csrf_token": "not-the-real-token"})
    assert r.status_code == 403
    assert b"That form could not be sent" in r.data
    r = _post(c, "/login", data={"username": "ayesha",
                                 "password": "pass1234"},
              follow_redirects=True)
    assert b"Welcome back" in r.data
    # Wrong token on an authenticated action is refused as well.
    r = c.post("/settings", data={
        "form": "profile", "full_name": "Hacked Name", "grade": "5",
        "lang": "en", "csrf_token": "not-the-real-token"})
    assert r.status_code == 403
    assert b"Hacked Name" not in c.get("/settings").data


def test_phase33_csrf_normal_flow_and_rotation(client):
    c, _ = client
    # Register -> quiz works end to end with real tokens.
    _register(c)
    pages = _answer_all(c, lesson_id=1)
    assert any("Correct" in p or "Not quite" in p for p in pages)
    # The token rotates on login: the pre-login token is dead after.
    c.get("/logout")
    pre_login = _csrf_token(c)
    r = _post(c, "/login", data={"username": "ayesha",
                                 "password": "pass1234"},
              follow_redirects=True)
    assert b"Welcome back" in r.data
    post_login = _csrf_token(c)
    assert post_login != pre_login
    r = c.post("/lesson/1/bookmark",
               data={"csrf_token": pre_login})
    assert r.status_code == 403
    r = _post(c, "/lesson/1/bookmark", follow_redirects=True)
    assert r.status_code == 200
    # Every POST form in every template carries the hidden field.
    import pathlib
    templates = pathlib.Path(__file__).parent.parent / "app" / "templates"
    post_forms = 0
    for path in sorted(templates.glob("*.html")):
        text = path.read_text()
        for form in re.findall(
                r'<form\b[^>]*method="post"[^>]*>(.*?)</form>',
                text, flags=re.S | re.I):
            post_forms += 1
            assert 'name="csrf_token"' in form, path.name
    assert post_forms == 19


def test_phase33_password_change_wrong_current_refused(client):
    c, _ = client
    _register(c, password="pass1234")
    # The settings page asks for the current password, labelled.
    body = c.get("/settings").data.decode()
    assert 'for="settings-current-password"' in body
    assert 'name="current_password"' in body
    r = _post(c, "/settings", data={
        "form": "password", "current_password": "wrongpass1",
        "new_password": "newpass99", "confirm_password": "newpass99"},
        follow_redirects=True)
    assert b"current password is wrong" in r.data
    # Password unchanged: the old one still logs in, the attempted
    # new one does not.
    c.get("/logout")
    r = _post(c, "/login", data={"username": "ayesha",
                                 "password": "newpass99"},
              follow_redirects=True)
    assert b"Wrong username or password" in r.data
    r = _post(c, "/login", data={"username": "ayesha",
                                 "password": "pass1234"},
              follow_redirects=True)
    assert b"Welcome back" in r.data


def test_phase33_password_change_correct_current_works(client):
    c, _ = client
    _register(c, password="pass1234")
    r = _post(c, "/settings", data={
        "form": "password", "current_password": "pass1234",
        "new_password": "newpass99", "confirm_password": "newpass99"},
        follow_redirects=True)
    assert b"Password changed" in r.data
    c.get("/logout")
    r = _post(c, "/login", data={"username": "ayesha",
                                 "password": "pass1234"},
              follow_redirects=True)
    assert b"Wrong username or password" in r.data
    r = _post(c, "/login", data={"username": "ayesha",
                                 "password": "newpass99"},
              follow_redirects=True)
    assert b"Welcome back" in r.data
