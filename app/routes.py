"""Routes: auth, lessons, quiz, progress. Teacher dashboard (Phase 4)
and the ML adaptive engine (Phase 3) plug in here.
"""
import random
from datetime import date
from functools import wraps

from flask import (
    Blueprint, flash, g, redirect, render_template, request, session, url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from .database import get_db
from .i18n import LANG_NAMES, SUBJECT_BLURBS, SUBJECT_ICONS, SUBJECTS, get_labels
from .ml import get_engine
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
         min(5, 1 + new_correct // 10), new_correct // 5, user_id),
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
    return render_template("lesson.html", lesson=row, n_q=n_q)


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
        "SELECT grade FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    return render_template(
        "progress.html", prog=prog, per_subject=per_subject, accuracy=accuracy,
        weak_topics=weak_topics, wrong_recent=wrong_recent, badges=badges,
        exams=exams, grade=user["grade"], pic_stats=pic_stats,
        story_stats=story_stats,
    )


@bp.route("/exam/<int:grade>", methods=["GET", "POST"])
@login_required
def exam(grade):
    """Exam mode: one 10-question test across the class's subjects."""
    if grade not in (1, 2, 3, 4, 5):
        flash("Pick a class from 1 to 5 for the exam.")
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


@bp.route("/certificate/<int:grade>")
@login_required
def certificate(grade):
    """Printable certificate: passed that class's exam (>=60%) or
    finished all that class's lessons. Print button only, no download."""
    if grade not in (1, 2, 3, 4, 5):
        flash("Pick a class from 1 to 5.")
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
    return render_template(
        "report.html", student=student, prog=prog, per_subject=per_subject,
        badges=badges, exams=exams,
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
