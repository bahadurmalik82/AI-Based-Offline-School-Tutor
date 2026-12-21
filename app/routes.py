"""Routes: auth, lessons, quiz, progress. Teacher dashboard (Phase 4)
and the ML adaptive engine (Phase 3) plug in here.
"""
import csv
import io
import os
import random
import re
import shutil
import sqlite3
import tempfile
import time
from datetime import date, timedelta
from functools import wraps

from flask import (
    Blueprint, Response, current_app, flash, g, redirect,
    render_template, request, send_file, session, url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from .csrf import rotate_csrf_token
from .database import close_db, generate_link_code, get_db, init_db
from .i18n import LANG_NAMES, SUBJECT_BLURBS, SUBJECT_ICONS, SUBJECTS, get_labels
from .ml import (
    activity_streak, answers_per_day, compute_mastery, due_reviews,
    get_engine,
    mistake_notebook, mock_band, recommendations, schedule_review,
    study_plan, student_mastery_summary, subject_breakdown,
    weekly_summary,
)
from .pictures import CATEGORIES, PICTURE_ITEMS, pick_round
from .stories import BY_SLUG, STORIES, get_story

bp = Blueprint("main", __name__)


@bp.context_processor
def inject_ui():
    lang = session.get("lang", "en")
    return {
        "t": get_labels(lang),
        "lang": lang,
        "lang_names": LANG_NAMES,
        "subject_icons": SUBJECT_ICONS,
        "subject_blurbs": SUBJECT_BLURBS,
        "all_subjects": SUBJECTS,
        "simple_mode": session.get("simple_mode", False),
        "young_mode": _is_young_mode(),
    }


def _is_young_mode():
    """Young-learner mode: automatically ON for students in Class 1 or
    2 (grade is stored in the session at login/register), and ON for
    anyone who ticked it in Settings (session['young_mode'])."""
    if session.get("young_mode"):
        return True
    if session.get("role") != "student":
        return False
    try:
        grade = int(session.get("grade") or 0)
    except (TypeError, ValueError):
        return False
    return grade in (1, 2)


@bp.route("/lang/<code>")
def set_lang(code):
    if code in LANG_NAMES:
        session["lang"] = code
    return redirect(request.referrer or url_for("main.home"))


@bp.route("/simple")
def toggle_simple():
    session["simple_mode"] = not session.get("simple_mode", False)
    return redirect(request.referrer or url_for("main.home"))


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.")
            return redirect(url_for("main.login"))
        return view(*args, **kwargs)

    return wrapped


def teacher_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if session.get("role") != "teacher":
            flash("Only teachers can open the dashboard.")
            return redirect(url_for("main.home"))
        return view(*args, **kwargs)

    return wrapped


def parent_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if session.get("role") != "parent":
            flash("Only parents can open that page.")
            return redirect(url_for("main.home"))
        return view(*args, **kwargs)

    return wrapped


@bp.route("/")
def home():
    announcements = []
    dash = None
    if "user_id" in session:
        db = get_db()
        uid = session["user_id"]
        user = db.execute("SELECT grade, exam_date FROM users WHERE id = ?",
                          (uid,)).fetchone()
        days_left = None
        if user and user["exam_date"]:
            try:
                days_left = (date.fromisoformat(user["exam_date"])
                             - date.today()).days
            except ValueError:
                days_left = None
        dash = {
            "mistakes": len(mistake_notebook(db, uid)),
            "bookmarks": db.execute(
                "SELECT COUNT(*) c FROM bookmarks WHERE user_id = ?",
                (uid,)).fetchone()["c"],
            "due": len(due_reviews(db, uid, limit=100)),
            "days_left": days_left,
        }
        dash.update(activity_streak(db, uid))
        announcements = get_db().execute(
            "SELECT a.id, a.title, a.body, a.created_at,"
            " u.full_name AS teacher_name FROM announcements a"
            " JOIN users u ON u.id = a.teacher_id"
            " WHERE a.publish_at IS NULL"
            " OR a.publish_at <= datetime('now', 'localtime')"
            " ORDER BY a.publish_at DESC, a.id DESC LIMIT 5"
        ).fetchall()
    return render_template("home.html", announcements=announcements,
                           dash=dash)


def _latest_announcements(db, limit=5):
    """Newest announcements with the posting teacher's name."""
    return db.execute(
        "SELECT a.id, a.title, a.body, a.created_at,"
        " u.full_name AS teacher_name FROM announcements a"
        " JOIN users u ON u.id = a.teacher_id"
        " WHERE a.publish_at IS NULL"
        " OR a.publish_at <= datetime('now', 'localtime')"
        " ORDER BY a.publish_at DESC, a.id DESC LIMIT ?",
        (limit,),
    ).fetchall()


def _snippet(text, query, radius=50):
    """A short slice of text around the first match of query, with
    ellipses when the text was cut. Case-insensitive, offline."""
    idx = text.lower().find(query.lower())
    if idx < 0:
        return text[: radius * 2] + ("…" if len(text) > radius * 2 else "")
    start = max(0, idx - radius)
    end = min(len(text), idx + len(query) + radius)
    return (
        ("…" if start > 0 else "")
        + text[start:end]
        + ("…" if end < len(text) else "")
    )


@bp.route("/search")
@login_required
def search():
    """Site search: lessons (title + body), quiz questions and story
    titles/bodies — plain case-insensitive substring match in SQL
    (LIKE) and in Python for the stories, which live in code, not
    the database. Fully offline."""
    q = request.args.get("q", "").strip()
    lessons = questions = stories = []
    if q:
        like = f"%{q}%"
        db = get_db()
        lessons = db.execute(
            "SELECT * FROM lessons WHERE title LIKE ? OR body LIKE ?"
            " ORDER BY level, subject LIMIT 20",
            (like, like),
        ).fetchall()
        questions = db.execute(
            "SELECT q.*, l.id AS lesson_id, l.title AS lesson_title,"
            " l.subject AS lesson_subject FROM questions q"
            " JOIN lessons l ON l.id = q.lesson_id"
            " WHERE q.question LIKE ? ORDER BY q.lesson_id LIMIT 20",
            (like,),
        ).fetchall()
        for s in STORIES:
            hay = " ".join([s["title"], s["moral"]] + s["paragraphs"])
            if q.lower() in hay.lower():
                stories.append(s)
    return render_template(
        "search.html", q=q, lessons=lessons, questions=questions,
        stories=stories, snippet=_snippet,
    )


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        full_name = request.form.get("full_name", "").strip()
        role = request.form.get("role", "student")
        password = request.form.get("password", "")
        db = get_db()
        if role not in ("student", "teacher", "parent"):
            role = "student"
        grade = 0
        if role == "student":
            try:
                grade = int(request.form.get("grade", "3"))
            except ValueError:
                grade = 0
        if not re.fullmatch(r"[a-z0-9_]{3,30}", username) \
                or not full_name or len(full_name) > 80 \
                or len(password) < 8:
            flash("Username: 3-30 letters, numbers or _. "
                  "Password needs at least 8 characters.")
        elif role == "student" and grade not in range(1, 13):
            flash("Pick a class from 1 to 12.")
        elif db.execute(
            "SELECT id FROM users WHERE username = ?", (username,)
        ).fetchone():
            flash("That username is already taken — pick another one.")
        else:
            cur = db.execute(
                "INSERT INTO users (username, password_hash, full_name, role,"
                " grade, link_code) VALUES (?, ?, ?, ?, ?, ?)",
                (username, generate_password_hash(password), full_name,
                 role, grade, generate_link_code(db)),
            )
            if role == "student":
                db.execute(
                    "INSERT INTO progress (user_id) VALUES (?)", (cur.lastrowid,)
                )
            db.commit()
            session.clear()  # fresh session id after privilege change
            rotate_csrf_token()  # pre-login token is now useless
            session["user_id"] = cur.lastrowid
            session["username"] = username
            session["role"] = role
            session["grade"] = grade
            flash(f"Welcome, {full_name}! 🎉")
            if role == "teacher":
                return redirect(url_for("main.teacher"))
            if role == "parent":
                return redirect(url_for("main.parent_children"))
            flash("Pick a lesson to start.")
            return redirect(url_for("main.lessons"))
    return render_template("register.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        db = get_db()
        # Brute-force throttle: 8 failed tries in 15 minutes locks the
        # username briefly (shared classroom laptops included).
        failures = db.execute(
            "SELECT COUNT(*) c FROM login_attempts WHERE username = ?"
            " AND success = 0"
            " AND attempted_at >= datetime('now', '-15 minutes')",
            (username,),
        ).fetchone()["c"]
        if failures >= 8:
            flash("Too many wrong tries — wait 15 minutes and try again.")
            return render_template("login.html")
        user = db.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            db.execute(
                "INSERT INTO login_attempts (username, success)"
                " VALUES (?, 1)", (username,))
            db.commit()
            lang = session.get("lang")
            session.clear()  # fresh session id after privilege change
            rotate_csrf_token()  # pre-login token is now useless
            if lang:
                session["lang"] = lang
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            session["grade"] = user["grade"]
            flash(f"Welcome back, {user['full_name']}!")
            if user["role"] == "teacher":
                return redirect(url_for("main.teacher"))
            if user["role"] == "parent":
                return redirect(url_for("main.parent_children"))
            return redirect(url_for("main.lessons"))
        db.execute(
            "INSERT INTO login_attempts (username, success) VALUES (?, 0)",
            (username,))
        db.commit()
        flash("Wrong username or password — try again.")
    return render_template("login.html")


@bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out. See you soon!")
    return redirect(url_for("main.home"))


@bp.route("/settings", methods=["GET", "POST"])
@login_required
def settings():
    """One page for account settings: full name, class (students),
    display language, day/night theme and low-literacy simple mode,
    plus a change-password form. Name and class live in the database;
    language and simple mode live in the session (like the header
    toggles); the theme lives in the browser's localStorage, exactly
    like the topbar day/night button."""
    db = get_db()
    user = db.execute(
        "SELECT * FROM users WHERE id = ?", (session["user_id"],)
    ).fetchone()
    if request.method == "POST":
        form = request.form.get("form", "profile")
        if form == "password":
            current = request.form.get("current_password", "")
            new = request.form.get("new_password", "")
            confirm = request.form.get("confirm_password", "")
            if not check_password_hash(user["password_hash"], current):
                flash("Your current password is wrong — try again.")
            elif len(new) < 8:
                flash("The new password needs at least 8 characters.")
            elif confirm and confirm != new:
                flash("The new passwords do not match.")
            else:
                db.execute(
                    "UPDATE users SET password_hash = ? WHERE id = ?",
                    (generate_password_hash(new), user["id"]),
                )
                db.commit()
                rotate_csrf_token()
                flash("Password changed ✓")
            return redirect(url_for("main.settings"))
        # Profile form.
        full_name = request.form.get("full_name", "").strip()
        lang = request.form.get("lang", session.get("lang", "en"))
        if not full_name:
            flash("Please write your full name.")
            return redirect(url_for("main.settings"))
        if lang not in LANG_NAMES:
            lang = "en"
        grade = user["grade"]
        if user["role"] == "student":
            try:
                grade = int(request.form.get("grade", grade))
            except ValueError:
                grade = user["grade"]
            if grade not in range(1, 13):
                flash("Pick a class from 1 to 12.")
                return redirect(url_for("main.settings"))
        db.execute(
            "UPDATE users SET full_name = ?, grade = ? WHERE id = ?",
            (full_name, grade, user["id"]),
        )
        db.commit()
        session["lang"] = lang
        session["simple_mode"] = request.form.get("simple_mode") == "on"
        session["young_mode"] = request.form.get("young_mode") == "on"
        session["grade"] = grade
        flash("Settings saved ✓")
        return redirect(url_for("main.settings"))
    return render_template("settings.html", user=user)


def _certificates_earned(db, user_id):
    """Every class (1-12) this student has earned a certificate for:
    passed that class's exam (60%+) or finished all its lessons.
    Same rules as the certificate page itself."""
    earned = []
    for grade in range(1, 13):
        best = db.execute(
            "SELECT MAX(pct) m FROM exam_results"
            " WHERE user_id = ? AND grade = ?",
            (user_id, grade),
        ).fetchone()["m"]
        if (best is not None and best >= 60) or _class_finished(
            db, user_id, grade
        ):
            earned.append(grade)
    return earned


@bp.route("/profile")
@login_required
def profile():
    db = get_db()
    user_id = session["user_id"]
    user = db.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    prog = _progress_row(db, user_id)
    accuracy = (
        round(100 * prog["total_correct"] / prog["total_answered"])
        if prog["total_answered"]
        else 0
    )
    badges = db.execute(
        "SELECT badge, awarded_at FROM badges WHERE user_id = ?"
        " ORDER BY awarded_at",
        (user_id,),
    ).fetchall()
    certificates = (
        _certificates_earned(db, user_id) if user["role"] == "student"
        else []
    )
    return render_template(
        "profile.html", user=user, prog=prog, accuracy=accuracy,
        badges=badges, certificates=certificates,
    )


@bp.route("/announce", methods=["POST"])
@login_required
@teacher_required
def announce():
    """Teachers post an announcement for their students. Students and
    parents can only read announcements, never post them."""
    title = request.form.get("title", "").strip()
    body = request.form.get("body", "").strip()
    publish_at = request.form.get("publish_at", "").strip()
    if not title or not body:
        flash("Please write both a title and a message.")
        return redirect(url_for("main.teacher"))
    if publish_at:
        # datetime-local sends YYYY-MM-DDTHH:MM (teacher's local time).
        try:
            from datetime import datetime as _dt
            publish_at = _dt.fromisoformat(publish_at).strftime(
                "%Y-%m-%d %H:%M:%S")
        except ValueError:
            flash("That publish date/time was not understood — "
                  "nothing was posted.")
            return redirect(url_for("main.teacher"))
    else:
        from datetime import datetime as _dt
        publish_at = _dt.now().strftime("%Y-%m-%d %H:%M:%S")
    db = get_db()
    db.execute(
        "INSERT INTO announcements (teacher_id, title, body, publish_at)"
        " VALUES (?, ?, ?, ?)",
        (session["user_id"], title, body, publish_at),
    )
    db.commit()
    from datetime import datetime as _dt
    if publish_at > _dt.now().strftime("%Y-%m-%d %H:%M:%S"):
        flash(f"Announcement scheduled ✓ Students will see it from "
              f"{publish_at[:16]}.")
    else:
        flash("Announcement posted ✓")
    return redirect(url_for("main.teacher"))


@bp.route("/announce/<int:announcement_id>/delete", methods=["POST"])
@login_required
@teacher_required
def delete_announcement(announcement_id):
    """A teacher can delete only their own announcement."""
    db = get_db()
    row = db.execute(
        "DELETE FROM announcements WHERE id = ? AND teacher_id = ?",
        (announcement_id, session["user_id"]),
    )
    db.commit()
    if row.rowcount:
        flash("Announcement deleted.")
    else:
        flash("That announcement is not yours to delete.")
    return redirect(url_for("main.teacher"))


@bp.route("/parent", methods=["GET", "POST"])
@login_required
@parent_required
def parent_children():
    """A parent's linked children: link a child with their username +
    linking code, and see each linked child's progress at a glance.
    A parent may link more than one child; a child may have more than
    one parent. (The full parent dashboard comes in a later phase.)"""
    db = get_db()
    parent_id = session["user_id"]
    if request.method == "POST":
        child_username = request.form.get("child_username", "").strip().lower()
        code = request.form.get("link_code", "").strip().upper()
        child = db.execute(
            "SELECT * FROM users WHERE username = ? AND role = 'student'",
            (child_username,),
        ).fetchone()
        if child is None:
            flash("No student with that username — check the spelling.")
        elif not child["link_code"] or child["link_code"] != code:
            flash("That linking code does not match — ask your child to"
                  " check the code on their progress page.")
        elif db.execute(
            "SELECT 1 FROM parent_links WHERE parent_id = ? AND child_id = ?",
            (parent_id, child["id"]),
        ).fetchone():
            flash(f"{child['full_name']} is already linked to you.")
        else:
            db.execute(
                "INSERT INTO parent_links (parent_id, child_id) VALUES (?, ?)",
                (parent_id, child["id"]),
            )
            db.commit()
            flash(f"Linked! You can now follow {child['full_name']}'s progress.")
        return redirect(url_for("main.parent_children"))
    children = db.execute(
        "SELECT u.id, u.full_name, u.username, u.grade,"
        " COALESCE(p.total_answered, 0) answered,"
        " COALESCE(p.total_correct, 0) correct,"
        " COALESCE(p.streak, 0) streak, COALESCE(p.level, 1) level"
        " FROM parent_links pl JOIN users u ON u.id = pl.child_id"
        " LEFT JOIN progress p ON p.user_id = u.id"
        " WHERE pl.parent_id = ? ORDER BY u.full_name",
        (parent_id,),
    ).fetchall()
    # Phase 4: per-child mastery summary (real answers only).
    mastery_by_id = {
        c["id"]: student_mastery_summary(db, c["id"], c["grade"])
        for c in children
    }
    weekly_by_id = {
        c["id"]: weekly_summary(db, c["id"], c["grade"])
        for c in children
    }
    return render_template("parent.html", children=children,
                           mastery=mastery_by_id, weekly=weekly_by_id)


@bp.route("/parent/report/<int:child_id>")
@login_required
@parent_required
def parent_report(child_id):
    """Printable weekly report for one linked child. A parent can
    only open reports for children linked to their own account."""
    db = get_db()
    linked = db.execute(
        "SELECT 1 FROM parent_links WHERE parent_id = ? AND child_id = ?",
        (session["user_id"], child_id),
    ).fetchone()
    if linked is None:
        flash("That child is not linked to your account.")
        return redirect(url_for("main.parent_children"))
    child = db.execute(
        "SELECT * FROM users WHERE id = ? AND role = 'student'",
        (child_id,),
    ).fetchone()
    if child is None:
        flash("Student not found.")
        return redirect(url_for("main.parent_children"))
    per_subject = db.execute(
        "SELECT subject, COUNT(*) n, SUM(correct) c,"
        " ROUND(100.0*SUM(correct)/COUNT(*)) pct FROM answers"
        " WHERE user_id = ? AND is_synthetic = 0 GROUP BY subject"
        " ORDER BY pct ASC",
        (child_id,),
    ).fetchall()
    badges = db.execute(
        "SELECT badge, awarded_at FROM badges WHERE user_id = ?"
        " ORDER BY awarded_at",
        (child_id,),
    ).fetchall()
    return render_template(
        "parent_report.html", child=child,
        weekly=weekly_summary(db, child_id, child["grade"]),
        per_subject=per_subject, badges=badges,
        prog=_progress_row(db, child_id),
        today=date.today().strftime("%d %B %Y"),
    )


@bp.route("/practice")
@login_required
def practice():
    return render_template("practice.html")


@bp.route("/pictures")
@login_required
def pictures():
    """Picture-quiz home: pick a category (animals, fruits, shapes,
    colours, numbers). No reading needed — the tutor says the word."""
    return render_template("pictures.html", categories=CATEGORIES)


@bp.route("/picture-quiz/<category>")
@login_required
def picture_quiz(category):
    if category not in CATEGORIES:
        flash("Pick a picture category first.")
        return redirect(url_for("main.pictures"))
    # A fresh round each visit; the target lives in the session so a
    # refresh cannot change the question mid-round.
    if session.get("pq_category") != category or not session.get("pq_target"):
        target, options = pick_round(category)
        session["pq_category"] = category
        session["pq_target"] = target
        session["pq_options"] = options
    target = session["pq_target"]
    options = session["pq_options"]
    return render_template(
        "picture_quiz.html", category=category,
        title=CATEGORIES[category]["title"],
        target=PICTURE_ITEMS[target], options=[PICTURE_ITEMS[k] for k in options],
        option_keys=options,
    )


def _bump_progress(db, user_id, is_correct):
    """Count one answer (text quiz or picture quiz) towards the
    student's progress totals: answered, correct, streak, level, stars.
    Same maths as the text-quiz route, so picture answers count exactly
    like quiz answers for progress and accuracy."""
    prog = _progress_row(db, user_id)
    new_streak = prog["streak"] + 1 if is_correct else 0
    new_total = prog["total_answered"] + 1
    new_correct = prog["total_correct"] + is_correct
    db.execute(
        "UPDATE progress SET total_answered=?, total_correct=?, streak=?,"
        " best_streak=MAX(best_streak, ?), level=?, stars=? WHERE user_id=?",
        (new_total, new_correct, new_streak, new_streak,
         min(12, 1 + new_correct // 10), new_correct // 5, user_id),
    )
    return new_streak


@bp.route("/picture-quiz/<category>/answer", methods=["POST"])
@login_required
def picture_answer(category):
    if category not in CATEGORIES:
        flash("Pick a picture category first.")
        return redirect(url_for("main.pictures"))
    target = session.get("pq_target")
    choice = request.form.get("choice", "")
    if session.get("pq_category") != category or not target or choice not in PICTURE_ITEMS:
        flash("Please start the picture quiz again.")
        return redirect(url_for("main.picture_quiz", category=category))
    user_id = session["user_id"]
    db = get_db()
    is_correct = 1 if choice == target else 0
    db.execute(
        "INSERT INTO picture_answers (user_id, category, item, correct)"
        " VALUES (?, ?, ?, ?)",
        (user_id, category, target, is_correct),
    )
    new_streak = _bump_progress(db, user_id, is_correct)
    db.commit()
    _touch_activity(db, user_id)
    db.commit()
    session.pop("pq_target", None)
    session.pop("pq_options", None)
    session.pop("pq_category", None)
    return render_template(
        "picture_feedback.html", category=category,
        title=CATEGORIES[category]["title"],
        target=PICTURE_ITEMS[target], choice=PICTURE_ITEMS[choice],
        is_correct=is_correct, streak=new_streak,
    )


@bp.route("/stories")
@login_required
def stories():
    """Story Mode home: one original moral story per class (1–5)."""
    return render_template("stories.html", stories=STORIES)


@bp.route("/story/<slug>")
@login_required
def story(slug):
    s = get_story(slug)
    if s is None:
        flash("Story not found.")
        return redirect(url_for("main.stories"))
    return render_template("story.html", story=s)


@bp.route("/story/<slug>/answer", methods=["POST"])
@login_required
def story_answer(slug):
    s = get_story(slug)
    if s is None:
        flash("Story not found.")
        return redirect(url_for("main.stories"))
    user_id = session["user_id"]
    db = get_db()
    correct = 0
    results = []
    for i, q in enumerate(s["questions"]):
        choice = request.form.get(f"q_{i}", "")
        if choice not in ("A", "B", "C", "D"):
            flash("Please answer every question first.")
            return redirect(url_for("main.story", slug=slug))
        ok = 1 if choice == q["correct"] else 0
        correct += ok
        db.execute(
            "INSERT INTO story_answers (user_id, slug, question_idx, correct)"
            " VALUES (?, ?, ?, ?)",
            (user_id, slug, i, ok),
        )
        # Each story question counts towards progress exactly like a
        # quiz answer, so finishing a story moves stars and streak.
        _bump_progress(db, user_id, ok)
        results.append((q, choice, ok))
    db.commit()
    _touch_activity(db, user_id)
    db.commit()
    _award_badge(db, user_id, "Story Reader")
    db.commit()
    return render_template(
        "story_feedback.html", story=s, correct=correct,
        total=len(s["questions"]), results=results,
    )


@bp.route("/lessons")
@login_required
def lessons():
    db = get_db()
    rows = db.execute(
        "SELECT * FROM lessons ORDER BY subject, sort_order"
    ).fetchall()
    by_subject = {}
    for r in rows:
        by_subject.setdefault(r["subject"], []).append(r)
    return render_template("lessons.html", by_subject=by_subject)


@bp.route("/lesson/<int:lesson_id>")
@login_required
def lesson(lesson_id):
    db = get_db()
    row = db.execute(
        "SELECT * FROM lessons WHERE id = ?", (lesson_id,)
    ).fetchone()
    if row is None:
        flash("Lesson not found.")
        return redirect(url_for("main.lessons"))
    n_q = db.execute(
        "SELECT COUNT(*) c FROM questions WHERE lesson_id = ?", (lesson_id,)
    ).fetchone()["c"]
    bookmarked = db.execute(
        "SELECT 1 FROM bookmarks WHERE user_id = ? AND lesson_id = ?",
        (session["user_id"], lesson_id),
    ).fetchone() is not None
    return render_template(
        "lesson.html", lesson=row, n_q=n_q, bookmarked=bookmarked
    )


def _award_badge(db, user_id, badge):
    """Idempotent: the UNIQUE(user_id, badge) keeps it to one award."""
    db.execute(
        "INSERT OR IGNORE INTO badges (user_id, badge) VALUES (?, ?)",
        (user_id, badge),
    )


def _touch_activity(db, user_id):
    db.execute(
        "UPDATE progress SET last_active = ? WHERE user_id = ?",
        (date.today().isoformat(), user_id),
    )


def _lesson_done(db, user_id, lesson_id):
    total = db.execute(
        "SELECT COUNT(*) c FROM questions WHERE lesson_id = ?", (lesson_id,)
    ).fetchone()["c"]
    done = db.execute(
        "SELECT COUNT(DISTINCT a.question_id) c FROM answers a"
        " JOIN questions q ON q.id = a.question_id"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 AND q.lesson_id = ?",
        (user_id, lesson_id),
    ).fetchone()["c"]
    return total > 0 and done >= total


def _lesson_all_correct(db, user_id, lesson_id):
    row = db.execute(
        "SELECT COUNT(*) n, SUM(a.correct) c FROM answers a"
        " JOIN questions q ON q.id = a.question_id"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 AND q.lesson_id = ?",
        (user_id, lesson_id),
    ).fetchone()
    return row["n"] > 0 and row["c"] == row["n"]


def _class_finished(db, user_id, grade):
    lessons = db.execute(
        "SELECT id FROM lessons WHERE level = ?", (grade,)
    ).fetchall()
    return bool(lessons) and all(
        _lesson_done(db, user_id, l["id"]) for l in lessons
    )


def _check_badges(db, user_id, lesson_id=None):
    """Award badges automatically after each quiz answer."""
    if lesson_id is not None and _lesson_done(db, user_id, lesson_id):
        _award_badge(db, user_id, "First Lesson")
        if _lesson_all_correct(db, user_id, lesson_id):
            _award_badge(db, user_id, "Perfect Quiz")
    user = db.execute(
        "SELECT grade FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    if user and _class_finished(db, user_id, user["grade"]):
        _award_badge(db, user_id, "Class Finished")
    active_days = db.execute(
        "SELECT COUNT(DISTINCT date(answered_at)) c FROM answers"
        " WHERE user_id = ? AND is_synthetic = 0"
        " AND date(answered_at) >= date('now', '-6 days')",
        (user_id,),
    ).fetchone()["c"]
    if active_days >= 7:
        _award_badge(db, user_id, "7-Day Streak")
    db.commit()


def _progress_row(db, user_id):
    row = db.execute(
        "SELECT * FROM progress WHERE user_id = ?", (user_id,)
    ).fetchone()
    if row is None:
        db.execute("INSERT INTO progress (user_id) VALUES (?)", (user_id,))
        db.commit()
        row = db.execute(
            "SELECT * FROM progress WHERE user_id = ?", (user_id,)
        ).fetchone()
    return row


def _next_question(db, lesson_id, user_id):
    """Next question, picked by the ML engine: the Decision Tree chooses
    a difficulty from the student's recent accuracy and streak, then we
    serve an unanswered question at that difficulty (falling back to any
    unanswered question in the lesson)."""
    answered = session.get("quiz_answered", [])
    prog = _progress_row(db, user_id)
    lesson = db.execute(
        "SELECT * FROM lessons WHERE id = ?", (lesson_id,)
    ).fetchone()
    # Adapt to THIS subject, not the student's global average: a child
    # strong in Maths but weak in English needs easy English questions.
    recent = db.execute(
        "SELECT correct, difficulty FROM answers WHERE user_id = ?"
        " AND subject = ? AND is_synthetic = 0 ORDER BY id DESC LIMIT 10",
        (user_id, lesson["subject"]),
    ).fetchall()
    if recent:
        acc = sum(r["correct"] for r in recent) / len(recent)
        current_difficulty = recent[0]["difficulty"]
    else:
        acc = (
            prog["total_correct"] / prog["total_answered"]
            if prog["total_answered"] else 0.5
        )
        current_difficulty = None
    engine = get_engine(db)
    want = engine.choose_difficulty(
        acc, prog["streak"], lesson["level"], lesson["subject"],
        last_correct=prog["streak"] > 0,
        current_difficulty=current_difficulty,
    )
    rows = db.execute(
        "SELECT * FROM questions WHERE lesson_id = ? ORDER BY id", (lesson_id,)
    ).fetchall()
    pool = [r for r in rows if r["id"] not in answered]
    if not pool:
        return None
    at_level = [r for r in pool if r["difficulty"] == want]
    return (at_level or pool)[0]


@bp.route("/quiz/<int:lesson_id>")
@login_required
def quiz(lesson_id):
    db = get_db()
    lesson = db.execute(
        "SELECT * FROM lessons WHERE id = ?", (lesson_id,)
    ).fetchone()
    if lesson is None:
        return redirect(url_for("main.lessons"))
    if session.get("quiz_lesson") != lesson_id:
        session["quiz_lesson"] = lesson_id
        session["quiz_answered"] = []
    q = _next_question(db, lesson_id, session["user_id"])
    if q is None:
        session.pop("quiz_answered", None)
        flash("Lesson complete! 🎉 Great work — pick another lesson.")
        return redirect(url_for("main.lessons"))
    total = db.execute(
        "SELECT COUNT(*) c FROM questions WHERE lesson_id = ?", (lesson_id,)
    ).fetchone()["c"]
    done = len(session.get("quiz_answered", []))
    return render_template(
        "quiz.html", lesson=lesson, q=q, done=done, total=total
    )


@bp.route("/quiz/<int:lesson_id>/answer", methods=["POST"])
@login_required
def answer(lesson_id):
    db = get_db()
    q = db.execute(
        "SELECT * FROM questions WHERE id = ?", (request.form.get("question_id"),)
    ).fetchone()
    choice = request.form.get("choice", "")
    if q is None or choice not in ("A", "B", "C", "D"):
        flash("Please pick an answer first.")
        return redirect(url_for("main.quiz", lesson_id=lesson_id))
    user_id = session["user_id"]
    prog = _progress_row(db, user_id)
    acc_before = (
        prog["total_correct"] / prog["total_answered"]
        if prog["total_answered"]
        else 0.5
    )
    is_correct = 1 if choice == q["correct"] else 0
    db.execute(
        "INSERT INTO answers (user_id, question_id, subject, difficulty, correct,"
        " accuracy_before, streak_before, level_before, is_synthetic)"
        " VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)",
        (user_id, q["id"], q["subject"], q["difficulty"], is_correct,
         round(acc_before, 3), prog["streak"], prog["level"]),
    )
    # Phase 4: SM-2 spaced repetition — schedule this question's next
    # review from whether it was just answered right or wrong.
    schedule_review(db, user_id, q["id"], bool(is_correct))
    new_streak = prog["streak"] + 1 if is_correct else 0
    new_total = prog["total_answered"] + 1
    new_correct = prog["total_correct"] + is_correct
    db.execute(
        "UPDATE progress SET total_answered=?, total_correct=?, streak=?,"
        " best_streak=MAX(best_streak, ?), level=?, stars=? WHERE user_id=?",
        (new_total, new_correct, new_streak, new_streak,
         min(12, 1 + new_correct // 10), new_correct // 5, user_id),
    )
    db.commit()
    _touch_activity(db, user_id)
    db.commit()
    _check_badges(db, user_id, lesson_id)
    answered = session.get("quiz_answered", [])
    answered.append(q["id"])
    session["quiz_answered"] = answered
    lesson = db.execute(
        "SELECT * FROM lessons WHERE id = ?", (lesson_id,)
    ).fetchone()
    p_next = get_engine(db).predict_next_correct(
        q["difficulty"],
        new_correct / new_total,
        new_streak,
        min(12, 1 + new_correct // 10),
        lesson["subject"],
    )
    return render_template(
        "feedback.html", q=q, choice=choice, is_correct=is_correct,
        lesson_id=lesson_id, streak=new_streak, p_next=p_next,
    )


@bp.route("/progress")
@login_required
def progress():
    db = get_db()
    user_id = session["user_id"]
    prog = _progress_row(db, user_id)
    per_subject = db.execute(
        "SELECT subject, COUNT(*) n, SUM(correct) c FROM answers"
        " WHERE user_id = ? AND is_synthetic = 0 GROUP BY subject",
        (user_id,),
    ).fetchall()
    accuracy = (
        round(100 * prog["total_correct"] / prog["total_answered"])
        if prog["total_answered"]
        else 0
    )
    # Daily revision: weakest subjects first, plus the questions most
    # recently answered wrong, each linked back to its lesson.
    weak_topics = sorted(
        per_subject,
        key=lambda r: (r["c"] / r["n"] if r["n"] else 1),
    )
    wrong_recent = db.execute(
        "SELECT q.question, l.id AS lesson_id, l.title, l.subject"
        " FROM answers a JOIN questions q ON q.id = a.question_id"
        " JOIN lessons l ON l.id = q.lesson_id"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 AND a.correct = 0"
        " ORDER BY a.id DESC LIMIT 5",
        (user_id,),
    ).fetchall()
    badges = db.execute(
        "SELECT badge, awarded_at FROM badges WHERE user_id = ? ORDER BY awarded_at",
        (user_id,),
    ).fetchall()
    exams = db.execute(
        "SELECT grade, total, correct, pct, taken_at FROM exam_results"
        " WHERE user_id = ? ORDER BY taken_at DESC",
        (user_id,),
    ).fetchall()
    pic_stats = db.execute(
        "SELECT COUNT(*) n, COALESCE(SUM(correct), 0) c FROM picture_answers"
        " WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    story_stats = db.execute(
        "SELECT COUNT(*) n, COALESCE(SUM(correct), 0) c,"
        " COUNT(DISTINCT slug) finished FROM story_answers"
        " WHERE user_id = ?",
        (user_id,),
    ).fetchone()
    user = db.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    # Phase 4: knowledge tracing, due spaced-repetition reviews and
    # recommendations — all from this student's own real answers.
    mastery = compute_mastery(db, user_id, user["grade"])
    due = due_reviews(db, user_id)
    recs = recommendations(db, user_id, user["grade"])
    return render_template(
        "progress.html", prog=prog, per_subject=per_subject, accuracy=accuracy,
        weak_topics=weak_topics, wrong_recent=wrong_recent, badges=badges,
        exams=exams, grade=user["grade"], pic_stats=pic_stats,
        story_stats=story_stats, link_code=user["link_code"],
        role=user["role"], mastery=mastery, due_reviews=due, recs=recs,
    )


@bp.route("/revise")
@login_required
def revise():
    """Spaced-repetition revision: serve the most overdue due question
    as a normal quiz question. Answering it goes through the usual
    answer route, so it counts exactly like a quiz answer and updates
    its own SM-2 schedule."""
    db = get_db()
    user_id = session["user_id"]
    due = due_reviews(db, user_id, limit=1)
    if not due:
        flash("Nothing due for revision today — come back tomorrow! 🎉")
        return redirect(url_for("main.progress"))
    row = due[0]
    lesson = db.execute(
        "SELECT * FROM lessons WHERE id = ?", (row["lesson_id"],)
    ).fetchone()
    question = db.execute(
        "SELECT * FROM questions WHERE id = ?", (row["question_id"],)
    ).fetchone()
    if lesson is None or question is None:
        flash("That revision question is gone — pick a lesson instead.")
        return redirect(url_for("main.lessons"))
    return render_template(
        "quiz.html", lesson=lesson, q=question, done=0, total=1,
    )


@bp.route("/mistakes")
@login_required
def mistakes():
    """Mistake Notebook: every question whose latest answer was wrong,
    with the right answer and explanation, plus a retry link. Fixing a
    mistake (answering it right in its lesson quiz) removes it here."""
    rows = mistake_notebook(get_db(), session["user_id"])
    return render_template("mistakes.html", mistakes=rows)


@bp.route("/mistakes/print")
@login_required
def mistakes_print():
    """Printable worksheet of the Mistake Notebook — questions and
    options only, answers on a separate key at the end, so a teacher or
    parent can print it (or copy it by hand) for offline practice."""
    rows = mistake_notebook(get_db(), session["user_id"])
    user = get_db().execute(
        "SELECT full_name, grade FROM users WHERE id = ?",
        (session["user_id"],),
    ).fetchone()
    return render_template("mistakes_print.html", mistakes=rows, user=user)


@bp.route("/bookmarks")
@login_required
def bookmarks():
    rows = get_db().execute(
        "SELECT l.*, b.created_at FROM bookmarks b"
        " JOIN lessons l ON l.id = b.lesson_id"
        " WHERE b.user_id = ? ORDER BY b.created_at DESC",
        (session["user_id"],),
    ).fetchall()
    return render_template("bookmarks.html", lessons=rows)


@bp.route("/lesson/<int:lesson_id>/bookmark", methods=["POST"])
@login_required
def toggle_bookmark(lesson_id):
    db = get_db()
    if db.execute(
        "SELECT id FROM lessons WHERE id = ?", (lesson_id,)
    ).fetchone() is None:
        flash("Lesson not found.")
        return redirect(url_for("main.lessons"))
    existing = db.execute(
        "SELECT 1 FROM bookmarks WHERE user_id = ? AND lesson_id = ?",
        (session["user_id"], lesson_id),
    ).fetchone()
    if existing:
        db.execute(
            "DELETE FROM bookmarks WHERE user_id = ? AND lesson_id = ?",
            (session["user_id"], lesson_id),
        )
        flash("Bookmark removed.")
    else:
        db.execute(
            "INSERT OR IGNORE INTO bookmarks (user_id, lesson_id)"
            " VALUES (?, ?)",
            (session["user_id"], lesson_id),
        )
        flash("⭐ Lesson saved to your bookmarks.")
    db.commit()
    return redirect(request.referrer or url_for("main.lesson",
                                                lesson_id=lesson_id))


@bp.route("/plan", methods=["GET", "POST"])
@login_required
def plan():
    """Exam countdown + study plan: the student sets their exam date
    once; the plan spreads their weakest subjects across the days
    left. No date set -> a friendly form, never an invented date."""
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE id = ?",
                      (session["user_id"],)).fetchone()
    if request.method == "POST":
        raw = request.form.get("exam_date", "").strip()
        if not raw:
            db.execute("UPDATE users SET exam_date = NULL WHERE id = ?",
                       (session["user_id"],))
            db.commit()
            flash("Exam date cleared.")
            return redirect(url_for("main.plan"))
        try:
            exam = date.fromisoformat(raw)
        except ValueError:
            flash("That date does not look right — pick it from the calendar.")
            return redirect(url_for("main.plan"))
        if exam < date.today():
            flash("That date has already passed — pick your next exam date.")
            return redirect(url_for("main.plan"))
        if exam > date.today() + timedelta(days=366):
            flash("That is more than a year away — check the year.")
            return redirect(url_for("main.plan"))
        db.execute("UPDATE users SET exam_date = ? WHERE id = ?",
                   (exam.isoformat(), session["user_id"]))
        db.commit()
        flash(f"📅 Exam date saved: {exam.isoformat()}. Your plan is ready!")
        return redirect(url_for("main.plan"))
    plan_data = None
    exam_date = None
    if user["exam_date"]:
        try:
            exam_date = date.fromisoformat(user["exam_date"])
        except ValueError:
            exam_date = None
    if exam_date is not None:
        plan_data = study_plan(db, session["user_id"], user["grade"],
                               exam_date)
    return render_template("plan.html", exam_date=exam_date,
                           plan=plan_data, today=date.today())


@bp.route("/plan/done", methods=["POST"])
@login_required
def plan_done_toggle():
    """Tick a planned lesson off (or untick it). Only today or past
    plan days can be ticked — the future cannot be done early."""
    db = get_db()
    raw_date = request.form.get("plan_date", "").strip()
    try:
        plan_day = date.fromisoformat(raw_date)
        lesson_id = int(request.form.get("lesson_id", ""))
    except (ValueError, TypeError):
        flash("That plan item does not look right.")
        return redirect(url_for("main.plan"))
    if plan_day > date.today():
        flash("That day has not come yet — tick it off when you do it.")
        return redirect(url_for("main.plan"))
    if db.execute("SELECT id FROM lessons WHERE id = ?",
                  (lesson_id,)).fetchone() is None:
        flash("Lesson not found.")
        return redirect(url_for("main.plan"))
    existing = db.execute(
        "SELECT 1 FROM plan_done WHERE user_id = ? AND plan_date = ?"
        " AND lesson_id = ?",
        (session["user_id"], plan_day.isoformat(), lesson_id),
    ).fetchone()
    if existing:
        db.execute(
            "DELETE FROM plan_done WHERE user_id = ? AND plan_date = ?"
            " AND lesson_id = ?",
            (session["user_id"], plan_day.isoformat(), lesson_id),
        )
        flash("Plan item unticked.")
    else:
        db.execute(
            "INSERT OR IGNORE INTO plan_done (user_id, plan_date,"
            " lesson_id) VALUES (?, ?, ?)",
            (session["user_id"], plan_day.isoformat(), lesson_id),
        )
        flash("✅ Plan lesson done — well done!")
    db.commit()
    return redirect(url_for("main.plan"))


@bp.route("/exam/<int:grade>", methods=["GET", "POST"])
@login_required
def exam(grade):
    """Exam mode: one 10-question test across the class's subjects."""
    if grade not in range(1, 13):
        flash("Pick a class from 1 to 12 for the exam.")
        return redirect(url_for("main.lessons"))
    db = get_db()
    user_id = session["user_id"]
    if request.method == "POST":
        qids = session.get("exam_qids", [])
        if session.get("exam_grade") != grade or not qids:
            flash("Please start the exam again.")
            return redirect(url_for("main.exam", grade=grade))
        placeholders = ",".join("?" for _ in qids)
        rows = db.execute(
            f"SELECT * FROM questions WHERE id IN ({placeholders})",
            qids,
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        correct = 0
        results = []
        for qid in qids:
            q = by_id.get(qid)
            if q is None:
                continue
            choice = request.form.get(f"q_{qid}", "")
            ok = choice == q["correct"]
            correct += 1 if ok else 0
            results.append((q, choice, ok))
        total = len(results)
        pct = round(100 * correct / total) if total else 0
        db.execute(
            "INSERT INTO exam_results (user_id, grade, total, correct, pct)"
            " VALUES (?, ?, ?, ?, ?)",
            (user_id, grade, total, correct, pct),
        )
        db.commit()
        session.pop("exam_qids", None)
        session.pop("exam_grade", None)
        return render_template(
            "exam_result.html", grade=grade, total=total, correct=correct,
            pct=pct, passed=pct >= 60, results=results,
        )
    if session.get("exam_grade") != grade or not session.get("exam_qids"):
        pool = db.execute(
            "SELECT q.* FROM questions q JOIN lessons l ON l.id = q.lesson_id"
            " WHERE l.level = ? ORDER BY q.id",
            (grade,),
        ).fetchall()
        rng = random.Random(grade * 1000 + user_id)
        picked = rng.sample(pool, min(10, len(pool)))
        session["exam_qids"] = [q["id"] for q in picked]
        session["exam_grade"] = grade
        questions = picked
    else:
        placeholders = ",".join("?" for _ in session["exam_qids"])
        rows = db.execute(
            f"SELECT * FROM questions WHERE id IN ({placeholders})",
            session["exam_qids"],
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        questions = [by_id[qid] for qid in session["exam_qids"]
                     if qid in by_id]
    return render_template("exam.html", grade=grade, questions=questions)


def _board_prep_pool(db, grade):
    """Board-exam practice pool for a Matric/Inter class: the class's
    questions grouped by subject, so the set can be balanced across
    subjects instead of sampling one subject by chance."""
    rows = db.execute(
        "SELECT q.* FROM questions q JOIN lessons l ON l.id = q.lesson_id"
        " WHERE l.level = ? ORDER BY q.subject, q.id",
        (grade,),
    ).fetchall()
    by_subject = {}
    for r in rows:
        by_subject.setdefault(r["subject"], []).append(r)
    return by_subject


def _pick_board_prep(by_subject, grade, user_id, n=10, salt=0):
    """Round-robin across the class's board subjects (deterministic per
    student, like the exam) so every subject is practised. ``salt``
    (the mock attempt number) gives each new mock a fresh mix."""
    rng = random.Random(grade * 777 + user_id + salt * 100003)
    subjects = sorted(by_subject)
    rng.shuffle(subjects)
    picked = []
    idx = 0
    while len(picked) < n and any(by_subject.values()):
        subj = subjects[idx % len(subjects)]
        pool = by_subject[subj]
        if pool:
            picked.append(pool.pop(rng.randrange(len(pool))))
        idx += 1
    return picked


@bp.route("/board-prep/<int:grade>", methods=["GET", "POST"])
@login_required
def board_prep(grade):
    """Board-exam practice for Matric (9-10) and Inter (11-12): a
    10-question mixed-subject set in board-exam style (definitions,
    formula application, short reasoning). Practice only — it is not
    stored as an exam result and earns no certificate."""
    if grade not in (9, 10, 11, 12):
        flash("Board-exam practice is for Classes 9, 10, 11 and 12.")
        return redirect(url_for("main.lessons"))
    db = get_db()
    user_id = session["user_id"]
    if request.method == "POST":
        qids = session.get("bp_qids", [])
        if session.get("bp_grade") != grade or not qids:
            flash("Please start the practice set again.")
            return redirect(url_for("main.board_prep", grade=grade))
        placeholders = ",".join("?" for _ in qids)
        rows = db.execute(
            f"SELECT * FROM questions WHERE id IN ({placeholders})",
            qids,
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        correct = 0
        results = []
        for qid in qids:
            q = by_id.get(qid)
            if q is None:
                continue
            choice = request.form.get(f"q_{qid}", "")
            ok = choice == q["correct"]
            correct += 1 if ok else 0
            results.append((q, choice, ok))
        total = len(results)
        pct = round(100 * correct / total) if total else 0
        session.pop("bp_qids", None)
        session.pop("bp_grade", None)
        return render_template(
            "board_prep_result.html", grade=grade, total=total,
            correct=correct, pct=pct, results=results,
        )
    if session.get("bp_grade") != grade or not session.get("bp_qids"):
        pool = _board_prep_pool(db, grade)
        picked = _pick_board_prep(pool, grade, user_id)
        session["bp_qids"] = [q["id"] for q in picked]
        session["bp_grade"] = grade
        questions = picked
    else:
        placeholders = ",".join("?" for _ in session["bp_qids"])
        rows = db.execute(
            f"SELECT * FROM questions WHERE id IN ({placeholders})",
            session["bp_qids"],
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        questions = [by_id[qid] for qid in session["bp_qids"]
                     if qid in by_id]
    return render_template(
        "board_prep.html", grade=grade, questions=questions)


MOCK_QUESTIONS = 20
MOCK_SECONDS_PER_QUESTION = 60


def _mock_subjects(db, grade):
    """Board subjects available for a class mock, alphabetical."""
    return [r["subject"] for r in db.execute(
        "SELECT DISTINCT subject FROM lessons WHERE level = ?"
        " ORDER BY subject", (grade,)).fetchall()]


@bp.route("/mock")
@login_required
def mock_home():
    """Timed mock exam home (Classes 9-12): start a fresh mock — all
    subjects or one subject, with optional negative marking — and see
    past results plus the score trend."""
    db = get_db()
    past = db.execute(
        "SELECT * FROM mock_results WHERE user_id = ?"
        " ORDER BY taken_at DESC, id DESC LIMIT 20",
        (session["user_id"],),
    ).fetchall()
    trend = list(reversed(past[:10]))  # oldest -> newest for the chart
    trend_stats = None
    if trend:
        pcts = [r["pct"] for r in trend]
        trend_stats = {
            "avg": round(sum(pcts) / len(pcts)),
            "best": round(max(pcts)),
            "delta": (round(pcts[-1] - pcts[-2])
                      if len(pcts) > 1 else None),
        }
    subjects = {g: _mock_subjects(db, g) for g in (9, 10, 11, 12)}
    return render_template(
        "mock.html", past=past, grade=session.get("grade") or 0,
        n_questions=MOCK_QUESTIONS,
        minutes=MOCK_QUESTIONS * MOCK_SECONDS_PER_QUESTION // 60,
        subjects=subjects, trend=trend, trend_stats=trend_stats,
    )


@bp.route("/mock/start", methods=["POST"])
@login_required
def mock_start():
    """Choose mock options (class, subject or all subjects, negative
    marking on/off) and start a fresh paper with those options."""
    try:
        grade = int(request.form.get("grade", ""))
    except ValueError:
        grade = 0
    if grade not in (9, 10, 11, 12):
        flash("Timed mock exams are for Classes 9, 10, 11 and 12.")
        return redirect(url_for("main.mock_home"))
    subject = request.form.get("subject", "All subjects").strip()
    if subject != "All subjects" and subject not in _mock_subjects(
            get_db(), grade):
        flash("That subject is not in this class — pick from the list.")
        return redirect(url_for("main.mock_home"))
    for key in ("mock_qids", "mock_grade", "mock_started_at"):
        session.pop(key, None)
    session["mock_subject"] = subject
    session["mock_negative"] = bool(request.form.get("negative"))
    return redirect(url_for("main.mock_exam", grade=grade))


@bp.route("/mock/<int:grade>", methods=["GET", "POST"])
@login_required
def mock_exam(grade):
    """Timed mock exam for Matric/Inter classes (9-12): 20 questions
    balanced across the class's board subjects, 1 minute per question,
    auto-submit when the timer ends. Unlike board practice, a mock is
    scored like the real thing: every answer is recorded (so wrong
    answers land in the Mistake Notebook and mastery updates), the
    result is saved with a per-subject breakdown, and the time used
    is measured on the server from when the paper was opened.
    Practice sets only — never real board past papers."""
    if grade not in (9, 10, 11, 12):
        flash("Timed mock exams are for Classes 9, 10, 11 and 12.")
        return redirect(url_for("main.mock_home"))
    db = get_db()
    user_id = session["user_id"]
    if request.method == "POST":
        qids = session.get("mock_qids", [])
        if session.get("mock_grade") != grade or not qids:
            flash("Please start the mock exam again.")
            return redirect(url_for("main.mock_exam", grade=grade))
        placeholders = ",".join("?" for _ in qids)
        rows = db.execute(
            f"SELECT * FROM questions WHERE id IN ({placeholders})", qids,
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        allowed = len(qids) * MOCK_SECONDS_PER_QUESTION
        started = session.get("mock_started_at")
        seconds_used = allowed
        if started:
            seconds_used = max(0, min(int(time.time() - started),
                                      allowed + 3600))
        results = []
        correct = 0
        wrong_answered = 0
        for qid in qids:
            q = by_id.get(qid)
            if q is None:
                continue
            choice = request.form.get(f"q_{qid}", "")
            if choice not in ("A", "B", "C", "D"):
                choice = ""  # unanswered (e.g. timer ran out) = wrong
            ok = choice == q["correct"]
            correct += 1 if ok else 0
            if choice and not ok:
                wrong_answered += 1
            results.append((q, choice, ok))
        total = len(results)
        negative = bool(session.get("mock_negative"))
        subject = session.get("mock_subject") or "All subjects"
        # Negative marking (board style): -0.25 per wrong ANSWER.
        # Unanswered questions lose nothing, so guessing blindly is
        # punished but leaving a question is safe.
        score = correct - (0.25 * wrong_answered if negative else 0)
        pct = round(100 * score / total, 1) if total else 0
        cur = db.execute(
            "INSERT INTO mock_results (user_id, grade, total, correct,"
            " pct, seconds_used, seconds_allowed, subject, negative,"
            " score) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (user_id, grade, total, correct, pct, seconds_used, allowed,
             subject, 1 if negative else 0, score),
        )
        result_id = cur.lastrowid
        for q, choice, ok in results:
            db.execute(
                "INSERT INTO mock_answers (result_id, question_id,"
                " choice, correct) VALUES (?, ?, ?, ?)",
                (result_id, q["id"], choice, 1 if ok else 0),
            )
            # Record like a real quiz answer: mastery, SM-2 review and
            # the Mistake Notebook all learn from the mock.
            prog = _progress_row(db, user_id)
            acc_before = (
                prog["total_correct"] / prog["total_answered"]
                if prog["total_answered"] else 0.5
            )
            db.execute(
                "INSERT INTO answers (user_id, question_id, subject,"
                " difficulty, correct, accuracy_before, streak_before,"
                " level_before, is_synthetic)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0)",
                (user_id, q["id"], q["subject"], q["difficulty"],
                 1 if ok else 0, round(acc_before, 3), prog["streak"],
                 prog["level"]),
            )
            schedule_review(db, user_id, q["id"], bool(ok))
            _bump_progress(db, user_id, 1 if ok else 0)
        db.commit()
        _touch_activity(db, user_id)
        db.commit()
        _check_badges(db, user_id)
        for key in ("mock_qids", "mock_grade", "mock_started_at",
                    "mock_subject", "mock_negative"):
            session.pop(key, None)
        return redirect(url_for("main.mock_result", result_id=result_id))
    if session.get("mock_grade") != grade or not session.get("mock_qids"):
        pool = _board_prep_pool(db, grade)
        subject = session.get("mock_subject") or "All subjects"
        if subject != "All subjects" and subject in pool:
            pool = {subject: pool[subject]}
            n_questions = min(10, len(pool[subject]))
        else:
            subject = "All subjects"
            session["mock_subject"] = subject
            n_questions = MOCK_QUESTIONS
        attempt = db.execute(
            "SELECT COUNT(*) c FROM mock_results WHERE user_id = ?",
            (user_id,),
        ).fetchone()["c"]
        picked = _pick_board_prep(pool, grade, user_id,
                                  n=n_questions, salt=attempt + 1)
        session["mock_qids"] = [q["id"] for q in picked]
        session["mock_grade"] = grade
        session["mock_started_at"] = time.time()
        questions = picked
    else:
        placeholders = ",".join("?" for _ in session["mock_qids"])
        rows = db.execute(
            f"SELECT * FROM questions WHERE id IN ({placeholders})",
            session["mock_qids"],
        ).fetchall()
        by_id = {r["id"]: r for r in rows}
        questions = [by_id[qid] for qid in session["mock_qids"]
                     if qid in by_id]
    allowed = len(questions) * MOCK_SECONDS_PER_QUESTION
    started = session.get("mock_started_at") or time.time()
    remaining = max(0, allowed - int(time.time() - started))
    return render_template(
        "mock_exam.html", grade=grade, questions=questions,
        allowed=allowed, remaining=remaining,
        subject=session.get("mock_subject") or "All subjects",
        negative=bool(session.get("mock_negative")),
    )


@bp.route("/mock/result/<int:result_id>")
@login_required
def mock_result(result_id):
    """Saved mock result with per-subject analysis. Only the student
    who took the mock can open it; printable for parents/teachers."""
    db = get_db()
    result = db.execute(
        "SELECT * FROM mock_results WHERE id = ? AND user_id = ?",
        (result_id, session["user_id"]),
    ).fetchone()
    if result is None:
        flash("That mock result is not yours to open.")
        return redirect(url_for("main.mock_home"))
    rows = db.execute(
        "SELECT q.*, ma.choice, ma.correct AS ok, l.id AS lesson_id,"
        " l.title AS lesson_title FROM mock_answers ma"
        " JOIN questions q ON q.id = ma.question_id"
        " JOIN lessons l ON l.id = q.lesson_id"
        " WHERE ma.result_id = ? ORDER BY ma.rowid",
        (result_id,),
    ).fetchall()
    results = [(r, r["choice"], bool(r["ok"])) for r in rows]
    breakdown = subject_breakdown(results)
    weakest = breakdown[0] if breakdown else None
    user = db.execute(
        "SELECT full_name, grade FROM users WHERE id = ?",
        (session["user_id"],),
    ).fetchone()
    return render_template(
        "mock_result.html", result=result, results=results,
        breakdown=breakdown, weakest=weakest,
        band=mock_band(result["pct"]),
        overtime=result["seconds_used"] > result["seconds_allowed"] + 30,
        user=user,
    )


@bp.route("/certificate/<int:grade>")
@login_required
def certificate(grade):
    """Printable certificate: passed that class's exam (>=60%) or
    finished all that class's lessons. Print button only, no download."""
    if grade not in range(1, 13):
        flash("Pick a class from 1 to 12.")
        return redirect(url_for("main.progress"))
    db = get_db()
    user_id = session["user_id"]
    user = db.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    best = db.execute(
        "SELECT MAX(pct) m FROM exam_results WHERE user_id = ? AND grade = ?",
        (user_id, grade),
    ).fetchone()["m"]
    passed_exam = best is not None and best >= 60
    finished = _class_finished(db, user_id, grade)
    if not (passed_exam or finished):
        flash(f"Finish Class {grade} lessons or pass the Class {grade} exam (60%+) to earn this certificate.")
        return redirect(url_for("main.progress"))
    reason = (
        f"passed the Class {grade} exam with {int(best)}%"
        if passed_exam else f"finished all Class {grade} lessons"
    )
    return render_template(
        "certificate.html", student=user, grade=grade, reason=reason,
        today=date.today().strftime("%d %B %Y"),
    )


@bp.route("/report/<int:student_id>")
@login_required
@teacher_required
def report(student_id):
    """One printable page per child, for parents/teachers."""
    db = get_db()
    student = db.execute(
        "SELECT * FROM users WHERE id = ? AND role = 'student'",
        (student_id,),
    ).fetchone()
    if student is None:
        flash("Student not found.")
        return redirect(url_for("main.teacher"))
    per_subject = db.execute(
        "SELECT subject, COUNT(*) n, SUM(correct) c,"
        " ROUND(100.0*SUM(correct)/COUNT(*)) pct FROM answers"
        " WHERE user_id = ? AND is_synthetic = 0 GROUP BY subject ORDER BY pct ASC",
        (student_id,),
    ).fetchall()
    badges = db.execute(
        "SELECT badge, awarded_at FROM badges WHERE user_id = ? ORDER BY awarded_at",
        (student_id,),
    ).fetchall()
    exams = db.execute(
        "SELECT grade, total, correct, pct, taken_at FROM exam_results"
        " WHERE user_id = ? ORDER BY taken_at DESC",
        (student_id,),
    ).fetchall()
    prog = _progress_row(db, student_id)
    # Phase 4: per-topic mastery for this student (real answers only).
    mastery_summary = student_mastery_summary(db, student_id, student["grade"])
    mastery = compute_mastery(db, student_id, student["grade"])
    return render_template(
        "report.html", student=student, prog=prog, per_subject=per_subject,
        badges=badges, exams=exams, mastery_summary=mastery_summary,
        mastery=mastery,
    )


@bp.route("/teacher")
@login_required
@teacher_required
def teacher():
    db = get_db()
    engine = get_engine(db)
    metrics = engine.metrics
    students = db.execute(
        "SELECT u.id, u.full_name, u.username, u.grade,"
        " COALESCE(p.total_answered, 0) answered,"
        " COALESCE(p.total_correct, 0) correct,"
        " COALESCE(p.streak, 0) streak, COALESCE(p.level, 1) level"
        " FROM users u LEFT JOIN progress p ON p.user_id = u.id"
        " WHERE u.role = 'student'"
        " ORDER BY correct DESC"
    ).fetchall()
    class_acc = db.execute(
        "SELECT COUNT(*) n, SUM(correct) c FROM answers WHERE is_synthetic = 0"
    ).fetchone()
    weak = db.execute(
        "SELECT subject, COUNT(*) n, SUM(correct) c, ROUND(100.0*SUM(correct)/COUNT(*)) pct"
        " FROM answers WHERE is_synthetic = 0 GROUP BY subject ORDER BY pct ASC"
    ).fetchall()
    groups = engine.group_students(db)
    # Phase 4: per-student mastery summaries and answers per day
    # (last 14 days) — all from real answers only.
    mastery_by_id = {
        s["id"]: student_mastery_summary(db, s["id"], s["grade"])
        for s in students
    }
    per_day, activity_total = answers_per_day(db, days=14)
    my_announcements = db.execute(
        "SELECT * FROM announcements WHERE teacher_id = ?"
        " ORDER BY created_at DESC, id DESC",
        (session["user_id"],),
    ).fetchall()
    stats = {
        "metrics": metrics,
        "students": students,
        "class_accuracy": (
            round(100 * class_acc["c"] / class_acc["n"])
            if class_acc["n"]
            else None
        ),
        "class_n": class_acc["n"],
        "weak": weak,
        "groups": groups,
        "mastery": mastery_by_id,
        "per_day": per_day,
        "activity_total": activity_total,
        "activity_max": max((d["n"] for d in per_day), default=0),
        "announcements": my_announcements,
        "now_local": __import__("datetime").datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"),
    }
    return render_template("teacher.html", stats=stats)


@bp.route("/progress/export.csv")
@login_required
def export_progress_csv():
    """Download my own answers as CSV — for a teacher, a parent, or
    keeping a record when moving computers. Only my rows, ever."""
    rows = get_db().execute(
        "SELECT a.answered_at, a.subject, l.title AS lesson,"
        " q.question, a.difficulty, a.correct FROM answers a"
        " JOIN questions q ON q.id = a.question_id"
        " JOIN lessons l ON l.id = q.lesson_id"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 ORDER BY a.id",
        (session["user_id"],),
    ).fetchall()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["answered_at", "subject", "lesson", "question",
                     "difficulty", "correct"])
    for r in rows:
        writer.writerow([r["answered_at"], r["subject"], r["lesson"],
                         r["question"], r["difficulty"],
                         "yes" if r["correct"] else "no"])
    return Response(
        buf.getvalue(), mimetype="text/csv",
        headers={"Content-Disposition":
                 "attachment; filename=my-progress.csv"},
    )


@bp.route("/teacher/class.csv")
@login_required
@teacher_required
def teacher_class_csv():
    """Download a one-row-per-student class summary CSV (all real
    students): answers, correct, accuracy, streak, level, last
    active. Teacher-only — it contains every student's record."""
    rows = get_db().execute(
        "SELECT u.username, u.full_name, u.grade,"
        " COALESCE(p.total_answered, 0) answered,"
        " COALESCE(p.total_correct, 0) correct,"
        " COALESCE(p.streak, 0) streak, COALESCE(p.best_streak, 0)"
        " best_streak, COALESCE(p.level, 1) level,"
        " COALESCE(p.stars, 0) stars, p.last_active"
        " FROM users u LEFT JOIN progress p ON p.user_id = u.id"
        " WHERE u.role = 'student' ORDER BY u.grade, u.full_name"
    ).fetchall()
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["username", "full_name", "class", "answered",
                     "correct", "accuracy_pct", "streak", "best_streak",
                     "level", "stars", "last_active"])
    for r in rows:
        acc = (round(100 * r["correct"] / r["answered"])
               if r["answered"] else "")
        writer.writerow([r["username"], r["full_name"], r["grade"],
                         r["answered"], r["correct"], acc, r["streak"],
                         r["best_streak"], r["level"], r["stars"],
                         r["last_active"] or ""])
    return Response(
        buf.getvalue(), mimetype="text/csv",
        headers={"Content-Disposition":
                 "attachment; filename=class-summary.csv"},
    )


@bp.route("/teacher/backup.db")
@login_required
@teacher_required
def teacher_backup():
    """Download a consistent backup of the whole tutor database
    (SQLite online-backup API, safe while the app is running).
    Teacher-only: the file contains every student's data."""
    src = sqlite3.connect(current_app.config["DATABASE"])
    fd, tmp_path = tempfile.mkstemp(suffix="-tutor-backup.db")
    os.close(fd)
    try:
        dest = sqlite3.connect(tmp_path)
        with dest:
            src.backup(dest)
        dest.close()
    finally:
        src.close()
    return send_file(
        tmp_path, as_attachment=True,
        download_name=f"tutor-backup-{date.today().isoformat()}.db",
        mimetype="application/octet-stream",
    )


@bp.route("/teacher/restore", methods=["POST"])
@login_required
@teacher_required
def teacher_restore():
    """Restore the database from a backup file made by the button
    above. The upload is validated (SQLite header + required tables)
    before anything is touched, and the current database is kept
    beside it as tutor-pre-restore-<timestamp>.db, so a mistaken
    restore can always be undone by hand."""
    request.max_content_length = 32_000_000  # backups outgrow form cap
    upload = request.files.get("backup_file")
    if upload is None or not upload.filename:
        flash("Choose a backup .db file first.")
        return redirect(url_for("main.teacher"))
    fd, tmp_path = tempfile.mkstemp(suffix="-tutor-restore.db")
    os.close(fd)
    try:
        upload.save(tmp_path)
        with open(tmp_path, "rb") as fh:
            header = fh.read(16)
        if header != b"SQLite format 3\x00":
            flash("That file is not a tutor backup — nothing changed.")
            return redirect(url_for("main.teacher"))
        check = sqlite3.connect(tmp_path)
        try:
            tables = {r[0] for r in check.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'")}
        except sqlite3.DatabaseError:
            tables = set()
        check.close()
        if not {"users", "lessons", "questions", "answers"} <= tables:
            flash("That backup is missing tutor tables — nothing changed.")
            return redirect(url_for("main.teacher"))
        db_path = current_app.config["DATABASE"]
        stamp = time.strftime("%Y%m%d-%H%M%S")
        keep = os.path.join(os.path.dirname(db_path),
                            f"tutor-pre-restore-{stamp}.db")
        close_db()
        if os.path.exists(db_path):
            shutil.copy2(db_path, keep)
        shutil.copy2(tmp_path, db_path)
        init_db()  # migrations + seed check on the restored file
        session.clear()
        flash("✅ Backup restored. The previous database was kept as "
              f"{os.path.basename(keep)} — log in again to continue.")
        return redirect(url_for("main.login"))
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
