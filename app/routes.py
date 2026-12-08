"""Routes: auth, lessons, quiz, progress. Teacher dashboard (Phase 4)
and the ML adaptive engine (Phase 3) plug in here.
"""
from functools import wraps

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from .database import get_db
from .i18n import LANG_NAMES, SUBJECT_BLURBS, SUBJECT_ICONS, SUBJECTS, get_labels
from .ml import get_engine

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
    }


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


@bp.route("/")
def home():
    return render_template("home.html")


@bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        full_name = request.form.get("full_name", "").strip()
        grade = int(request.form.get("grade", "3"))
        password = request.form.get("password", "")
        db = get_db()
        if not username or not full_name or len(password) < 4:
            flash("Please fill in every box. Password needs at least 4 letters.")
        elif db.execute(
            "SELECT id FROM users WHERE username = ?", (username,)
        ).fetchone():
            flash("That username is already taken — pick another one.")
        else:
            cur = db.execute(
                "INSERT INTO users (username, password_hash, full_name, role, grade)"
                " VALUES (?, ?, ?, 'student', ?)",
                (username, generate_password_hash(password), full_name, grade),
            )
            db.execute(
                "INSERT INTO progress (user_id) VALUES (?)", (cur.lastrowid,)
            )
            db.commit()
            session["user_id"] = cur.lastrowid
            session["username"] = username
            session["role"] = "student"
            session["grade"] = grade
            flash(f"Welcome, {full_name}! Pick a lesson to start. 🎉")
            return redirect(url_for("main.lessons"))
    return render_template("register.html")


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        password = request.form.get("password", "")
        user = get_db().execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        if user and check_password_hash(user["password_hash"], password):
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            session["grade"] = user["grade"]
            flash(f"Welcome back, {user['full_name']}!")
            return redirect(
                url_for("main.teacher" if user["role"] == "teacher" else "main.lessons")
            )
        flash("Wrong username or password — try again.")
    return render_template("login.html")


@bp.route("/logout")
def logout():
    session.clear()
    flash("Logged out. See you soon!")
    return redirect(url_for("main.home"))


@bp.route("/practice")
@login_required
def practice():
    return render_template("practice.html")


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
    return render_template("lesson.html", lesson=row, n_q=n_q)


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
    acc = (
        prog["total_correct"] / prog["total_answered"]
        if prog["total_answered"]
        else 0.5
    )
    engine = get_engine(db)
    want = engine.choose_difficulty(
        acc, prog["streak"], lesson["level"], lesson["subject"],
        last_correct=prog["streak"] > 0,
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
    if q is None or choice not in "ABCD":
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
    new_streak = prog["streak"] + 1 if is_correct else 0
    new_total = prog["total_answered"] + 1
    new_correct = prog["total_correct"] + is_correct
    db.execute(
        "UPDATE progress SET total_answered=?, total_correct=?, streak=?,"
        " best_streak=MAX(best_streak, ?), level=?, stars=? WHERE user_id=?",
        (new_total, new_correct, new_streak, new_streak,
         min(5, 1 + new_correct // 10), new_correct // 5, user_id),
    )
    db.commit()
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
        min(5, 1 + new_correct // 10),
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
    return render_template(
        "progress.html", prog=prog, per_subject=per_subject, accuracy=accuracy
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
        " WHERE u.role = 'student' AND u.username NOT LIKE 'synth_%'"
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
    }
    return render_template("teacher.html", stats=stats)
