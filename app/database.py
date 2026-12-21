"""SQLite storage for the Offline School Tutor.

All data lives in one local file (instance/tutor.db). Nothing leaves the
machine. The database file is git-ignored — every install starts fresh
and seeds its own lessons and questions. There are no demo accounts and
no synthetic seed data: every user and every answer is real.
"""
import secrets
import sqlite3

from flask import current_app, g

# Short codes parents use to link to a child's account. Unambiguous
# characters only (no 0/O, 1/I) so a code read off a screen is easy to type.
LINK_CODE_ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
LINK_CODE_LENGTH = 6

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'student',
    grade INTEGER NOT NULL DEFAULT 3,
    link_code TEXT,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS parent_links (
    parent_id INTEGER NOT NULL REFERENCES users(id),
    child_id INTEGER NOT NULL REFERENCES users(id),
    linked_at TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (parent_id, child_id)
);

CREATE TABLE IF NOT EXISTS lessons (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    subject TEXT NOT NULL,
    level INTEGER NOT NULL,
    title TEXT NOT NULL,
    title_urdu TEXT NOT NULL,
    body TEXT NOT NULL,
    sort_order INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    lesson_id INTEGER NOT NULL REFERENCES lessons(id),
    subject TEXT NOT NULL,
    difficulty INTEGER NOT NULL,
    question TEXT NOT NULL,
    option_a TEXT NOT NULL,
    option_b TEXT NOT NULL,
    option_c TEXT NOT NULL,
    option_d TEXT NOT NULL,
    correct TEXT NOT NULL,
    explanation TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    question_id INTEGER NOT NULL REFERENCES questions(id),
    subject TEXT NOT NULL,
    difficulty INTEGER NOT NULL,
    correct INTEGER NOT NULL,
    accuracy_before REAL NOT NULL,
    streak_before INTEGER NOT NULL,
    level_before INTEGER NOT NULL,
    is_synthetic INTEGER NOT NULL DEFAULT 0,
    answered_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS progress (
    user_id INTEGER PRIMARY KEY REFERENCES users(id),
    total_answered INTEGER NOT NULL DEFAULT 0,
    total_correct INTEGER NOT NULL DEFAULT 0,
    streak INTEGER NOT NULL DEFAULT 0,
    best_streak INTEGER NOT NULL DEFAULT 0,
    level INTEGER NOT NULL DEFAULT 1,
    stars INTEGER NOT NULL DEFAULT 0,
    last_active TEXT
);

CREATE TABLE IF NOT EXISTS reviews (
    user_id INTEGER NOT NULL REFERENCES users(id),
    question_id INTEGER NOT NULL REFERENCES questions(id),
    ease REAL NOT NULL DEFAULT 2.5,
    interval_days INTEGER NOT NULL DEFAULT 1,
    repetitions INTEGER NOT NULL DEFAULT 0,
    due TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (user_id, question_id)
);

CREATE TABLE IF NOT EXISTS badges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    badge TEXT NOT NULL,
    awarded_at TEXT NOT NULL DEFAULT (datetime('now')),
    UNIQUE(user_id, badge)
);

CREATE TABLE IF NOT EXISTS exam_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    grade INTEGER NOT NULL,
    total INTEGER NOT NULL,
    correct INTEGER NOT NULL,
    pct REAL NOT NULL,
    taken_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS picture_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    category TEXT NOT NULL,
    item TEXT NOT NULL,
    correct INTEGER NOT NULL,
    answered_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS story_answers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    slug TEXT NOT NULL,
    question_idx INTEGER NOT NULL,
    correct INTEGER NOT NULL,
    answered_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS bookmarks (
    user_id INTEGER NOT NULL REFERENCES users(id),
    lesson_id INTEGER NOT NULL REFERENCES lessons(id),
    created_at TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (user_id, lesson_id)
);

CREATE INDEX IF NOT EXISTS idx_answers_user_q ON answers(user_id, question_id);
CREATE INDEX IF NOT EXISTS idx_answers_user_time ON answers(user_id, answered_at);
CREATE INDEX IF NOT EXISTS idx_questions_lesson ON questions(lesson_id);
CREATE INDEX IF NOT EXISTS idx_lessons_level ON lessons(level, subject, sort_order);

CREATE TABLE IF NOT EXISTS login_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    success INTEGER NOT NULL DEFAULT 0,
    attempted_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_login_attempts_user
    ON login_attempts(username, attempted_at);

CREATE TABLE IF NOT EXISTS mock_results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id),
    grade INTEGER NOT NULL,
    total INTEGER NOT NULL,
    correct INTEGER NOT NULL,
    pct REAL NOT NULL,
    seconds_used INTEGER NOT NULL DEFAULT 0,
    seconds_allowed INTEGER NOT NULL DEFAULT 0,
    subject TEXT NOT NULL DEFAULT 'All subjects',
    negative INTEGER NOT NULL DEFAULT 0,
    score REAL,
    taken_at TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE INDEX IF NOT EXISTS idx_mock_results_user
    ON mock_results(user_id, taken_at);

CREATE TABLE IF NOT EXISTS mock_answers (
    result_id INTEGER NOT NULL REFERENCES mock_results(id),
    question_id INTEGER NOT NULL REFERENCES questions(id),
    choice TEXT NOT NULL DEFAULT '',
    correct INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (result_id, question_id)
);

CREATE TABLE IF NOT EXISTS plan_done (
    user_id INTEGER NOT NULL REFERENCES users(id),
    plan_date TEXT NOT NULL,
    lesson_id INTEGER NOT NULL REFERENCES lessons(id),
    done_at TEXT NOT NULL DEFAULT (datetime('now')),
    PRIMARY KEY (user_id, plan_date, lesson_id)
);

CREATE TABLE IF NOT EXISTS announcements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    teacher_id INTEGER NOT NULL REFERENCES users(id),
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    publish_at TEXT,
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
);
"""


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def generate_link_code(db):
    """A fresh, unique 6-character linking code for one user."""
    while True:
        code = "".join(
            secrets.choice(LINK_CODE_ALPHABET) for _ in range(LINK_CODE_LENGTH)
        )
        exists = db.execute(
            "SELECT id FROM users WHERE link_code = ?", (code,)
        ).fetchone()
        if not exists:
            return code


def _migrate_link_codes(db):
    """Add users.link_code to pre-Phase-2 databases and give every
    existing user without one a code. Safe to run on every startup."""
    cols = [r[1] for r in db.execute("PRAGMA table_info(users)").fetchall()]
    if cols and "link_code" not in cols:
        db.execute("ALTER TABLE users ADD COLUMN link_code TEXT")
    for row in db.execute(
        "SELECT id FROM users WHERE link_code IS NULL OR link_code = ''"
    ).fetchall():
        db.execute(
            "UPDATE users SET link_code = ? WHERE id = ?",
            (generate_link_code(db), row["id"]),
        )


def _migrate_remove_demo_and_synthetic(db):
    """Phase 2 cleanup for databases created before real auth existed:
    delete the demo teacher account (username 'teacher', full name
    'Teacher', grade 0 — and only that exact account), every synthetic
    seed user (username starting 'synth_') and every answer marked
    synthetic, together with their progress/badges/picture/story/exam
    rows and parent links. Real users and their real answers are kept.
    Idempotent: re-running it on an already-clean database removes
    nothing."""
    doomed = [
        r["id"]
        for r in db.execute(
            "SELECT id FROM users WHERE username GLOB 'synth_*'"
            " OR (username = 'teacher' AND full_name = 'Teacher'"
            " AND grade = 0)"
        ).fetchall()
    ]
    for user_id in doomed:
        for table in ("answers", "progress", "badges", "picture_answers",
                      "story_answers", "exam_results"):
            db.execute(f"DELETE FROM {table} WHERE user_id = ?", (user_id,))
        db.execute(
            "DELETE FROM parent_links WHERE parent_id = ? OR child_id = ?",
            (user_id, user_id),
        )
        db.execute("DELETE FROM users WHERE id = ?", (user_id,))
    # Any synthetic answer whose user is already gone (or was never a
    # synth_ user) is removed too.
    db.execute("DELETE FROM answers WHERE is_synthetic = 1")


def init_db():
    db = get_db()
    db.executescript(SCHEMA)
    # Safe migration for databases created before progress.last_active
    # existed: add the column only if it is missing (fresh DBs already
    # have it from the schema above).
    cols = [r[1] for r in db.execute("PRAGMA table_info(progress)").fetchall()]
    if cols and "last_active" not in cols:
        db.execute("ALTER TABLE progress ADD COLUMN last_active TEXT")
    ucols = [r[1] for r in db.execute("PRAGMA table_info(users)").fetchall()]
    if ucols and "exam_date" not in ucols:
        db.execute("ALTER TABLE users ADD COLUMN exam_date TEXT")
    # Phase 26/28 columns for older databases (mock subject/negative
    # marking/score, scheduled announcements). Safe on every startup.
    mcols = [r[1] for r in db.execute(
        "PRAGMA table_info(mock_results)").fetchall()]
    if mcols and "subject" not in mcols:
        db.execute("ALTER TABLE mock_results ADD COLUMN subject TEXT"
                   " NOT NULL DEFAULT 'All subjects'")
    if mcols and "negative" not in mcols:
        db.execute("ALTER TABLE mock_results ADD COLUMN negative"
                   " INTEGER NOT NULL DEFAULT 0")
    if mcols and "score" not in mcols:
        db.execute("ALTER TABLE mock_results ADD COLUMN score REAL")
    db.execute("UPDATE mock_results SET score = correct"
               " WHERE score IS NULL")
    acols = [r[1] for r in db.execute(
        "PRAGMA table_info(announcements)").fetchall()]
    if acols and "publish_at" not in acols:
        db.execute("ALTER TABLE announcements ADD COLUMN publish_at TEXT")
    db.execute("UPDATE announcements SET publish_at = created_at"
               " WHERE publish_at IS NULL")
    _migrate_link_codes(db)
    _migrate_remove_demo_and_synthetic(db)
    db.commit()
    from .seed import seed_all

    seed_all(db)
