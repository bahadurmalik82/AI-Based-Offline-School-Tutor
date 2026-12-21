"""Adaptive ML engine — real scikit-learn models, trained only on this
app's own real quiz answers. No model files are shipped and nothing is
pickled: models train in memory at startup and retrain as new answers
come in, so there is no pickle-version problem on any machine. There is
no seed or synthetic data: with fewer than 10 real answers the engine
reports no accuracy at all.

Models
------
1. Logistic Regression — predicts P(student answers the next question
   correctly) from [difficulty, accuracy so far, streak, level, subject].
2. Decision Tree — picks the next difficulty (1/2/3) from the student's
   recent accuracy, streak and last result.
3. K-Means (k=3) — groups students into Beginner / Developing / Strong
   from [accuracy, average difficulty, questions answered].

Accuracy is measured honestly: an 80/20 train/test split on the real
answers that exist, and always reported together with how many real
answers it was measured on. With fewer than 10 real answers there is
no number to report — the dashboard says the tutor is still adapting.
"""
from datetime import date, timedelta

import numpy as np
from sklearn.cluster import KMeans
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

SUBJECTS = {
    "Maths": 0, "English": 1, "Science": 2, "Urdu": 3, "Sindhi": 4,
    "Islamiat": 5, "Social Studies": 6, "Computer": 7, "Life Skills": 8,
    "Physics": 9, "Chemistry": 10, "Biology": 11, "Pakistan Studies": 12,
    "Computer Science": 13,
}


def _features(row):
    return [
        row["difficulty"],
        row["accuracy_before"],
        row["streak_before"],
        row["level_before"],
        SUBJECTS.get(row["subject"], 0),
    ]


class Engine:
    def __init__(self):
        self.predictor = None
        self.difficulty_tree = None
        self.kmeans = None
        self.scaler = None
        self.metrics = {
            "accuracy": None,
            "n_answers": 0,
            "n_real": 0,
            "measured_on": "Adapting as you learn — answer more questions"
                           " to see how well the tutor predicts",
        }

    def train(self, db):
        # Real answers only. The answers.is_synthetic column is kept for
        # backwards compatibility with old databases, but no synthetic
        # rows are ever created any more and none are learned from.
        rows = db.execute(
            "SELECT difficulty, accuracy_before, streak_before, level_before,"
            " subject, correct FROM answers"
            " WHERE is_synthetic = 0 ORDER BY id"
        ).fetchall()
        self.metrics["n_answers"] = len(rows)
        self.metrics["n_real"] = len(rows)
        if len(rows) < 10:
            self.metrics["accuracy"] = None
            self.metrics["measured_on"] = (
                "Adapting as you learn — answer more questions to see how"
                " well the tutor predicts"
            )
            return self.metrics

        X = np.array([_features(r) for r in rows], dtype=float)
        y = np.array([r["correct"] for r in rows], dtype=int)

        if len(rows) >= 40 and len(set(y)) > 1:
            X_tr, X_te, y_tr, y_te = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            self.predictor = LogisticRegression(max_iter=1000)
            self.predictor.fit(X_tr, y_tr)
            self.metrics["accuracy"] = round(
                float(self.predictor.score(X_te, y_te)), 3
            )
            self.metrics["measured_on"] = (
                f"held-out test set ({len(y_te)} of {len(y)} real answers)"
            )
        elif len(set(y)) > 1:
            self.predictor = LogisticRegression(max_iter=1000)
            self.predictor.fit(X, y)
            self.metrics["accuracy"] = round(float(self.predictor.score(X, y)), 3)
            self.metrics["measured_on"] = (
                f"training set only ({len(y)} real answers — small sample)"
            )
        else:
            # Every real answer so far is the same (all right or all
            # wrong): a classifier cannot learn from one class, so
            # there is honestly no prediction yet — but the difficulty
            # tree and K-Means below can still train.
            self.predictor = None
            self.metrics["accuracy"] = None
            self.metrics["measured_on"] = (
                "Adapting as you learn — answer more questions to see how"
                " well the tutor predicts"
            )

        # Difficulty tree: learn next difficulty from what just happened.
        nxt = []
        for r in rows:
            d = r["difficulty"] + (1 if r["correct"] else -1)
            nxt.append(max(1, min(3, d)))
        self.difficulty_tree = DecisionTreeClassifier(
            max_depth=4, random_state=42
        )
        self.difficulty_tree.fit(X, np.array(nxt, dtype=int))

        # K-Means groups over per-student aggregates (real answers only).
        users = db.execute(
            "SELECT user_id, COUNT(*) n, AVG(correct) acc, AVG(difficulty) diff"
            " FROM answers WHERE is_synthetic = 0 GROUP BY user_id"
        ).fetchall()
        if len(users) >= 3:
            U = np.array(
                [[u["acc"], u["diff"], min(u["n"], 20)] for u in users],
                dtype=float,
            )
            self.scaler = StandardScaler()
            U_scaled = self.scaler.fit_transform(U)
            self.kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
            self.kmeans.fit(U_scaled)
        return self.metrics

    def predict_next_correct(self, difficulty, accuracy, streak, level, subject):
        if self.predictor is None:
            return None
        x = np.array(
            [[difficulty, accuracy, streak, level, SUBJECTS.get(subject, 0)]],
            dtype=float,
        )
        return round(float(self.predictor.predict_proba(x)[0][1]), 2)

    # Target success probability for the next question: hard enough to
    # stretch the student, easy enough to keep them going (the classic
    # "zone of proximal development" sweet spot in tutoring research).
    TARGET_P_CORRECT = 0.70

    def choose_difficulty(self, accuracy, streak, level, subject,
                          last_correct, current_difficulty=None):
        """Next difficulty 1-3, adapted to this student.

        Best case (predictor trained on real answers): pick the
        difficulty whose predicted P(correct) is closest to
        TARGET_P_CORRECT. Otherwise the difficulty tree, fed the
        difficulty just attempted. Cold start (no model yet): a simple
        accuracy rule so a brand-new student still gets sensible
        questions instead of a fixed level."""
        if self.predictor is not None:
            best, best_gap = 1, None
            for d in (1, 2, 3):
                p = self.predict_next_correct(d, accuracy, streak,
                                              level, subject)
                gap = abs(p - self.TARGET_P_CORRECT)
                if best_gap is None or gap < best_gap:
                    best, best_gap = d, gap
            return best
        if self.difficulty_tree is not None:
            cur = current_difficulty or max(1, min(3, level))
            x = np.array(
                [[cur, accuracy, streak, level,
                  SUBJECTS.get(subject, 0)]],
                dtype=float,
            )
            return int(self.difficulty_tree.predict(x)[0])
        if accuracy >= 0.8 and streak >= 2:
            return 3
        if accuracy >= 0.55:
            return 2
        return 1

    def group_students(self, db):
        """Return {user_id: 'Beginner'|'Developing'|'Strong'}."""
        if self.kmeans is None or self.scaler is None:
            return {}
        users = db.execute(
            "SELECT user_id, COUNT(*) n, AVG(correct) acc, AVG(difficulty) diff"
            " FROM answers WHERE is_synthetic = 0 GROUP BY user_id"
        ).fetchall()
        if not users:
            return {}
        U = np.array(
            [[u["acc"], u["diff"], min(u["n"], 20)] for u in users], dtype=float
        )
        labels = self.kmeans.predict(self.scaler.transform(U))
        # Rank clusters by their centre's accuracy (column 0, unscaled
        # approximately via the scaler's mean).
        centres = self.scaler.inverse_transform(self.kmeans.cluster_centers_)
        order = np.argsort(centres[:, 0])  # lowest accuracy first
        names = {}
        for rank, cluster in enumerate(order):
            names[int(cluster)] = ["Beginner", "Developing", "Strong"][rank]
        return {u["user_id"]: names[int(l)] for u, l in zip(users, labels)}


_engine = None


def get_engine(db):
    """Cached engine; retrains when new answers arrived since last train."""
    global _engine
    n = db.execute("SELECT COUNT(*) c FROM answers").fetchone()["c"]
    if _engine is None or _engine.metrics["n_answers"] != n:
        _engine = Engine()
        _engine.train(db)
    return _engine


# ---------------------------------------------------------------------------
# Phase 4: knowledge tracing (per-topic mastery), SM-2 spaced repetition,
# recommendations and learning analytics. Everything here learns only
# from this app's own real quiz answers (answers.is_synthetic = 0).
# Nothing is invented: a topic with no real answers is "Not started",
# never a number.
# ---------------------------------------------------------------------------

# Mastery bands. A topic counts as Mastered only when the student has
# answered at least 5 real questions on it AND the recent-weighted
# accuracy is at least 0.8 — five answers is the minimum evidence for a
# claim of mastery, so a perfect 4-question lesson is "Practising"
# until the student proves it again.
MASTERED_MIN_ANSWERS = 5
MASTERED_THRESHOLD = 0.8
PRACTISING_THRESHOLD = 0.5

BAND_NOT_STARTED = "Not started"
BAND_LEARNING = "Learning"
BAND_PRACTISING = "Practising"
BAND_MASTERED = "Mastered"

# Phase 31 (ML v2): forgetting-curve decay on mastery.
#
# Effective mastery = raw mastery * 0.5 ** (days_since_last_practised
# / HALF_LIFE_DAYS). HALF_LIFE_DAYS = 30 is a documented model
# assumption, not a measurement: it says "if a topic is not practised
# for about a month, we estimate about half of that mastery has
# faded" (the classic Ebbinghaus forgetting curve, simplified to one
# number a student can understand). The raw mastery underneath still
# comes only from the student's real answers and is always kept (and
# shown with its answer count) next to the decayed estimate, so the
# decay never invents or hides evidence — it only stops an old
# "Mastered" from claiming the student still knows it today. The band
# is computed from the decayed (effective) mastery, so a topic
# mastered long ago and not practised can honestly drop back to
# Practising until the student answers again.
HALF_LIFE_DAYS = 30

# A topic is flagged "fading" once it has not been practised for at
# least a week AND the decay has actually cost something visible:
# either the band dropped below the raw-mastery band, or the estimate
# fell by at least 0.15. The week of grace stops the hint nagging a
# student who simply had a few days off.
FADING_MIN_DAYS = 7
FADING_MIN_DROP = 0.15

_BAND_RANK = {BAND_NOT_STARTED: 0, BAND_LEARNING: 1,
              BAND_PRACTISING: 2, BAND_MASTERED: 3}


def decay_factor(days_since_last_practised):
    """Forgetting-curve multiplier for a gap of this many days:
    1.0 on the day of practice, 0.5 after HALF_LIFE_DAYS, and so on.
    Negative gaps (a simulated "today" before the last answer) clamp
    to no decay."""
    days = max(0, days_since_last_practised or 0)
    return 0.5 ** (days / HALF_LIFE_DAYS)


def _parse_answer_date(value):
    """Date part of an answers.answered_at timestamp ('YYYY-MM-DD
    HH:MM:SS', SQLite datetime('now')), or None if unparseable."""
    if not value:
        return None
    try:
        return date.fromisoformat(str(value)[:10])
    except ValueError:
        return None


def mastery_band(mastery, n_answers):
    """Band for a topic from its mastery score and answer count.

    mastery is None (or n_answers is 0) -> "Not started".
    mastery >= 0.8 with >= 5 answers -> "Mastered".
    mastery >= 0.5 (or >= 0.8 with too few answers) -> "Practising".
    below 0.5 -> "Learning".
    """
    if n_answers == 0 or mastery is None:
        return BAND_NOT_STARTED
    if mastery >= MASTERED_THRESHOLD and n_answers >= MASTERED_MIN_ANSWERS:
        return BAND_MASTERED
    if mastery >= PRACTISING_THRESHOLD:
        return BAND_PRACTISING
    return BAND_LEARNING


def _recent_weighted_accuracy(correct_flags, difficulties=None):
    """Mastery score (0-1) from a topic's answers in chronological
    order. Later answers count more: the i-th answer (1-based) gets
    weight i, so a student who struggled at first and then got it
    right scores higher than one who got lucky early and faded. This
    is deliberately simple and testable — no hidden parameters."""
    total_weight = 0.0
    weighted = 0.0
    for i, correct in enumerate(correct_flags, start=1):
        # Harder questions count a little more (difficulty 3 weighs
        # 1.5x difficulty 1): getting a hard question right is stronger
        # evidence of mastery than an easy one, and missing a hard one
        # is weaker evidence against. All-right stays 1.0, all-wrong 0.
        d = difficulties[i - 1] if difficulties else 1
        w = i * (1 + 0.25 * (max(1, min(3, d)) - 1))
        total_weight += w
        weighted += w * correct
    if total_weight == 0:
        return None
    return round(weighted / total_weight, 3)


def _mastery_entry(pairs, today):
    """Mastery fields for one topic from its real answers.

    ``pairs`` is [(correct, difficulty, answered_date), ...] in
    chronological order. Returns the raw mastery (recent-weighted
    accuracy of the real answers), the effective mastery after
    forgetting-curve decay, and the evidence behind both. ``mastery``
    is the effective (decayed) value — the one bands, bars and
    recommendations use — while ``raw_mastery`` keeps the undecayed
    accuracy so the UI can always show what the student actually did,
    with ``correct``/``n`` as the plain count behind it.
    """
    flags = [c for c, _d, _when in pairs]
    raw = _recent_weighted_accuracy(flags, [d for _c, d, _w in pairs])
    last = max((when for _c, _d, when in pairs if when is not None),
               default=None)
    days = max(0, (today - last).days) if last is not None else None
    effective = (round(raw * decay_factor(days), 3)
                 if raw is not None else None)
    band = mastery_band(effective, len(flags))
    fading = bool(
        raw is not None and days is not None and days >= FADING_MIN_DAYS
        and (_BAND_RANK[band] < _BAND_RANK[mastery_band(raw, len(flags))]
             or raw - effective >= FADING_MIN_DROP)
    )
    return {
        "mastery": effective, "effective_mastery": effective,
        "raw_mastery": raw, "n": len(flags),
        "correct": sum(1 for c in flags if c), "band": band,
        "days_since_last_practised": days,
        "last_practised": last.isoformat() if last is not None else None,
        "fading": fading,
    }


def compute_mastery(db, user_id, grade=None, today=None):
    """Mastery per lesson and per subject for one student, computed on
    the fly from that student's own real answers.

    Why on the fly instead of a stored ``mastery`` table: the answers
    table is the single source of truth, the numbers can never go
    stale, and the cost is one indexed query over at most a few
    hundred answers per student — fast enough that no cache is needed.

    Phase 31: the reported ``mastery`` is the *effective* mastery —
    the raw recent-weighted accuracy decayed by the forgetting curve
    (see HALF_LIFE_DAYS) for the days since the student last answered
    on that lesson/subject — and ``band`` comes from that decayed
    value. Each entry also keeps ``raw_mastery``, ``correct``, ``n``,
    ``days_since_last_practised``, ``last_practised`` and a ``fading``
    flag, so the UI can say e.g. "Mastered · last practised 12 days
    ago" or "Fading — revise to keep it" without hiding the real
    answers underneath. ``today`` defaults to the real today; tests
    pass a future date to simulate a practice gap (same pattern as
    schedule_review/due_reviews).

    Returns {"subjects": [...], "lessons": [...]} (lessons also carry
    lesson_id, subject, title, sort_order). With ``grade`` given, every
    lesson of that class and every subject it teaches is listed, with
    unanswered ones as "Not started"; without it, only topics the
    student has actually answered appear.
    """
    if today is None:
        today = date.today()
    rows = db.execute(
        "SELECT a.correct, a.difficulty, a.subject, a.answered_at,"
        " q.lesson_id FROM answers a"
        " JOIN questions q ON q.id = a.question_id"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 ORDER BY a.id",
        (user_id,),
    ).fetchall()
    by_lesson = {}
    by_subject = {}
    for r in rows:
        pair = (r["correct"], r["difficulty"],
                _parse_answer_date(r["answered_at"]))
        by_lesson.setdefault(r["lesson_id"], []).append(pair)
        by_subject.setdefault(r["subject"], []).append(pair)

    if grade is not None:
        lessons = db.execute(
            "SELECT id, subject, title, sort_order FROM lessons"
            " WHERE level = ? ORDER BY subject, sort_order",
            (grade,),
        ).fetchall()
        subjects = sorted({r["subject"] for r in lessons})
    else:
        lessons = db.execute(
            "SELECT id, subject, title, sort_order FROM lessons"
            " WHERE id IN (SELECT DISTINCT q.lesson_id FROM answers a"
            " JOIN questions q ON q.id = a.question_id"
            " WHERE a.user_id = ? AND a.is_synthetic = 0)"
            " ORDER BY subject, sort_order",
            (user_id,),
        ).fetchall()
        subjects = sorted(by_subject)

    lesson_list = []
    for r in lessons:
        entry = _mastery_entry(by_lesson.get(r["id"], []), today)
        entry.update({
            "lesson_id": r["id"], "subject": r["subject"],
            "title": r["title"], "sort_order": r["sort_order"],
        })
        lesson_list.append(entry)
    subject_list = []
    for subject in subjects:
        entry = _mastery_entry(by_subject.get(subject, []), today)
        entry["subject"] = subject
        subject_list.append(entry)
    return {"subjects": subject_list, "lessons": lesson_list}


def student_mastery_summary(db, user_id, grade=None, today=None):
    """One-line mastery summary for a student: how many subjects are
    Mastered, how many are in progress (answered but not mastered),
    how many are not started, how many are fading (decay has dropped
    them after a week or more without practice), and how many real
    answers back it up. All counts come from compute_mastery, so they
    are real or absent. ``today`` is passed through for tests."""
    mastery = compute_mastery(db, user_id, grade, today=today)
    mastered = sum(1 for s in mastery["subjects"]
                   if s["band"] == BAND_MASTERED)
    in_progress = sum(1 for s in mastery["subjects"]
                      if s["n"] > 0 and s["band"] != BAND_MASTERED)
    not_started = sum(1 for s in mastery["subjects"] if s["n"] == 0)
    fading = sum(1 for s in mastery["subjects"] if s["fading"])
    total_answers = sum(s["n"] for s in mastery["subjects"])
    return {
        "mastered": mastered, "in_progress": in_progress,
        "not_started": not_started, "fading": fading,
        "total_subjects": len(mastery["subjects"]),
        "total_answers": total_answers,
    }


# ---------------------------------------------------------------------------
# SM-2 spaced repetition (SuperMemo SM-2, Wozniak 1987).
#
# After every quiz answer the question gets a next-review date:
#   * ease factor (EF) starts at 2.5 and never drops below 1.3.
#   * a correct answer is quality 5: EF grows by 0.1.
#   * a wrong answer is quality 2: EF falls by 0.32
#     (0.1 - (5-2) * (0.08 + (5-2) * 0.02)), floored at 1.3.
#   * correct: repetitions += 1; interval is 1 day after the 1st
#     correct review, 6 days after the 2nd, then
#     round(previous interval * EF) after that.
#   * wrong: repetitions reset to 0 and the interval resets to 1 day.
#   * due date = today + interval days.
# So a question answered right keeps moving further into the future,
# and one answered wrong comes back tomorrow.
# ---------------------------------------------------------------------------

SM2_INITIAL_EASE = 2.5
SM2_MIN_EASE = 1.3
SM2_FIRST_INTERVAL_DAYS = 1
SM2_SECOND_INTERVAL_DAYS = 6


def schedule_review(db, user_id, question_id, is_correct, today=None):
    """Update one question's SM-2 review schedule after an answer.

    Returns the new {"ease", "interval_days", "repetitions", "due"}
    (due is an ISO date string). Does not commit — the caller commits
    with the answer itself, so the answer and its schedule are stored
    together or not at all.
    """
    if today is None:
        today = date.today()
    row = db.execute(
        "SELECT ease, interval_days, repetitions FROM reviews"
        " WHERE user_id = ? AND question_id = ?",
        (user_id, question_id),
    ).fetchone()
    ease = row["ease"] if row else SM2_INITIAL_EASE
    interval = row["interval_days"] if row else 0
    repetitions = row["repetitions"] if row else 0
    if is_correct:
        # Quality 5: EF' = EF + (0.1 - 0 * ...) = EF + 0.1.
        ease = max(SM2_MIN_EASE, ease + 0.1)
        repetitions += 1
        if repetitions == 1:
            interval = SM2_FIRST_INTERVAL_DAYS
        elif repetitions == 2:
            interval = SM2_SECOND_INTERVAL_DAYS
        else:
            interval = max(1, round(interval * ease))
    else:
        # Quality 2: EF' = EF + (0.1 - 3 * (0.08 + 3 * 0.02)) = EF - 0.32.
        ease = max(SM2_MIN_EASE, ease - 0.32)
        repetitions = 0
        interval = SM2_FIRST_INTERVAL_DAYS
    due = (today + timedelta(days=interval)).isoformat()
    db.execute(
        "INSERT INTO reviews (user_id, question_id, ease, interval_days,"
        " repetitions, due) VALUES (?, ?, ?, ?, ?, ?)"
        " ON CONFLICT(user_id, question_id) DO UPDATE SET"
        " ease = excluded.ease, interval_days = excluded.interval_days,"
        " repetitions = excluded.repetitions, due = excluded.due,"
        " updated_at = datetime('now')",
        (user_id, question_id, round(ease, 2), interval, repetitions, due),
    )
    return {"ease": round(ease, 2), "interval_days": interval,
            "repetitions": repetitions, "due": due}


def due_reviews(db, user_id, limit=10, today=None):
    """Questions whose next review is due today or overdue, earliest
    due first. Each row carries the question text and its lesson, so
    the student can jump straight back to it."""
    if today is None:
        today = date.today()
    return db.execute(
        "SELECT r.question_id, r.ease, r.interval_days, r.repetitions,"
        " r.due, q.question, q.subject, l.id AS lesson_id, l.title"
        " FROM reviews r JOIN questions q ON q.id = r.question_id"
        " JOIN lessons l ON l.id = q.lesson_id"
        " WHERE r.user_id = ? AND r.due <= ?"
        " ORDER BY r.due ASC, r.question_id ASC LIMIT ?",
        (user_id, today.isoformat(), limit),
    ).fetchall()


def _days_phrase(days):
    if days == 0:
        return "today"
    if days == 1:
        return "1 day ago"
    return f"{days} days ago"


def recommendations(db, user_id, grade, limit=5, today=None):
    """What to study next, built only from this student's real data,
    in this order:
      (a) due spaced-repetition reviews first (most overdue first);
      (b) fading topics — lessons whose estimated mastery has decayed
          after a week or more without practice (biggest drop first),
          so the student revises before it is forgotten;
      (c) the weakest topics — lowest effective mastery with real
          answers — each pointing at that subject's first unmastered
          lesson in the student's class;
      (d) the next unmastered lesson in the student's class.
    Each item is {"kind", "label", "reason", "lesson_id",
    "question_id"|None}. The ``reason`` is one plain sentence a
    student understands, derived only from their real data (their
    correct/total counts, how long since they practised, the review
    due date) — never an invented score. Nothing is recommended from
    invented data: with no answers at all the list is just (d), the
    first lesson of the class. ``today`` defaults to the real today;
    tests pass a future date to simulate a practice gap."""
    if today is None:
        today = date.today()
    recs = []
    seen_lessons = set()

    def _add(kind, label, reason, lesson_id, question_id=None):
        if lesson_id in seen_lessons:
            return
        seen_lessons.add(lesson_id)
        recs.append({"kind": kind, "label": label, "reason": reason,
                     "lesson_id": lesson_id, "question_id": question_id})

    mastery = compute_mastery(db, user_id, grade, today=today)
    lessons = mastery["lessons"]
    lesson_by_id = {lesson["lesson_id"]: lesson for lesson in lessons}

    # (a) Due reviews. A due review on a fading lesson says so: the
    # spaced-repetition date and the forgetting curve agree that now
    # is the moment to revise.
    for r in due_reviews(db, user_id, limit=limit, today=today):
        due = _parse_answer_date(r["due"])
        overdue = (today - due).days if due is not None else 0
        lesson = lesson_by_id.get(r["lesson_id"])
        if lesson is not None and lesson["fading"]:
            reason = (
                f"Not practised for "
                f"{lesson['days_since_last_practised']} days — memory "
                f"fades, and this revision is due"
                f"{' ' + _days_phrase(overdue) if overdue > 0 else ' today'}"
                f"; answering it now helps you remember")
        elif overdue > 0:
            reason = (f"Due for revision — it was due "
                      f"{_days_phrase(overdue)}; answering it now helps "
                      f"you remember")
        else:
            reason = ("Due for revision today — answering it now helps "
                      "you remember")
        _add("review", f"Revise: {r['question']}", reason,
             r["lesson_id"], r["question_id"])
        if len(recs) >= limit:
            return recs

    def _first_unmastered(subject=None):
        # First lesson of the (subject's) class the student has not
        # mastered yet, skipping lessons already recommended above so
        # the list never repeats a lesson or drops an item silently.
        for lesson in sorted(lessons, key=lambda l: l["sort_order"]):
            if subject is not None and lesson["subject"] != subject:
                continue
            if lesson["lesson_id"] in seen_lessons:
                continue
            if lesson["band"] != BAND_MASTERED:
                return lesson
        return None

    # (b) Fading topics: decay has visibly cost estimated mastery.
    fading = [lesson for lesson in lessons if lesson["fading"]]
    fading.sort(key=lambda l: -(l["raw_mastery"] - l["mastery"]))
    fading_subjects = set()
    for lesson in fading:
        fading_subjects.add(lesson["subject"])
        _add("fading_topic",
             f"Revise {lesson['subject']}: {lesson['title']}",
             f"Not practised for {lesson['days_since_last_practised']} "
             f"days — memory fades, revise to keep it (you got "
             f"{lesson['correct']} of {lesson['n']} right here)",
             lesson["lesson_id"])
        if len(recs) >= limit:
            return recs

    # (c) Weakest topics first. A subject already covered by a fading
    # lesson above is skipped, so the list stays varied instead of
    # recommending the same subject twice.
    weak = [s for s in mastery["subjects"] if s["n"] > 0
            and s["band"] != BAND_MASTERED
            and s["subject"] not in fading_subjects]
    weak.sort(key=lambda s: (s["mastery"] if s["mastery"] is not None
                             else 1.0))
    for subject in weak:
        lesson = _first_unmastered(subject["subject"])
        if lesson is not None:
            if subject["fading"]:
                reason = (
                    f"Not practised for "
                    f"{subject['days_since_last_practised']} days — "
                    f"memory fades, revise to keep it (you got "
                    f"{subject['correct']} of {subject['n']} "
                    f"{subject['subject']} questions right)")
            else:
                reason = (
                    f"You got {subject['correct']} of {subject['n']} "
                    f"{subject['subject']} questions right — a little "
                    f"practice here helps most")
            _add("weak_topic",
                 f"Practise {subject['subject']} — "
                 f"{subject['correct']}/{subject['n']} right so far: "
                 f"{lesson['title']}",
                 reason, lesson["lesson_id"])
        if len(recs) >= limit:
            return recs

    # (d) Next unmastered lesson in the student's class.
    lesson = _first_unmastered()
    if lesson is not None:
        if lesson["n"] == 0:
            reason = "Your next new lesson"
        elif lesson["fading"]:
            reason = (
                f"Not practised for "
                f"{lesson['days_since_last_practised']} days — memory "
                f"fades, revise to keep it")
        else:
            reason = (f"You have answered {lesson['n']} question"
                      f"{'s' if lesson['n'] != 1 else ''} here and not "
                      f"mastered it yet — keep going")
        _add("next_lesson", f"Next lesson: {lesson['title']}"
             f" ({lesson['subject']})", reason, lesson["lesson_id"])
    return recs[:limit]


def answers_per_day(db, days=14):
    """Real answers per day for the last ``days`` days (today included),
    oldest first. Days with no answers are listed with 0 — a count,
    not a score — so the chart is honest about quiet days. Returns
    (per_day, total) where per_day is [{"date", "n"}]."""
    rows = db.execute(
        "SELECT date(answered_at) d, COUNT(*) n FROM answers"
        " WHERE is_synthetic = 0"
        " AND date(answered_at) >= date('now', ?)"
        " GROUP BY date(answered_at)",
        (f"-{days - 1} days",),
    ).fetchall()
    by_date = {r["d"]: r["n"] for r in rows}
    per_day = []
    total = 0
    for i in range(days - 1, -1, -1):
        day = (date.today() - timedelta(days=i)).isoformat()
        n = by_date.get(day, 0)
        per_day.append({"date": day, "n": n})
        total += n
    return per_day, total


def mistake_notebook(db, user_id, limit=50):
    """The student's Mistake Notebook: questions whose MOST RECENT real
    answer was wrong — the exact questions to practise again. A question
    leaves the notebook as soon as the student answers it correctly, so
    the notebook always shows current weak spots, never old history.
    Returns rows newest-mistake first with lesson title/subject, how many
    times the student has missed that question, and the explanation."""
    rows = db.execute(
        "SELECT q.id AS question_id, q.question, q.option_a, q.option_b,"
        " q.option_c, q.option_d, q.correct, q.explanation, q.subject,"
        " q.difficulty, l.id AS lesson_id, l.title AS lesson_title,"
        " (SELECT COUNT(*) FROM answers a3 WHERE a3.user_id = a.user_id"
        "  AND a3.question_id = a.question_id AND a3.correct = 0"
        "  AND a3.is_synthetic = 0) AS times_missed,"
        " MAX(a.id) AS last_answer_id"
        " FROM answers a JOIN questions q ON q.id = a.question_id"
        " JOIN lessons l ON l.id = q.lesson_id"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 AND a.correct = 0"
        " AND a.id = (SELECT MAX(a2.id) FROM answers a2"
        "             WHERE a2.user_id = a.user_id"
        "             AND a2.question_id = a.question_id"
        "             AND a2.is_synthetic = 0)"
        " GROUP BY q.id ORDER BY last_answer_id DESC LIMIT ?",
        (user_id, limit),
    ).fetchall()
    return rows


def study_plan(db, user_id, grade, exam_date, today=None):
    """A day-by-day study plan from today until the student's exam.

    Built only from real data: subjects are ordered weakest-first by
    mastery (subjects never attempted count as weakest — unknown is
    riskier than known-weak), then dealt round-robin across the days
    left so weak subjects come back most often. Each subject has a
    queue of its unmastered lessons (in curriculum order) and the
    plan ADVANCES through it: a subject's second appearance gets its
    second lesson, never a repeat of the first. When a subject's
    queue runs out, the day says so honestly ("all lessons covered —
    revise") instead of pretending there is a new lesson. Plans of
    10+ days get a rest day every seventh day; the last day is kept
    light: revision only, no new lessons. Lessons the student ticked
    off (plan_done) are marked done, and the last 7 days' tick-offs
    are counted as plan adherence.

    Returns {"days_left", "days", "due_reviews", "mistakes",
    "adherence_7d"}. exam_date/today are datetime.date objects."""
    today = today or date.today()
    days_left = (exam_date - today).days
    # Effective (decayed) mastery as of the plan's today, so a subject
    # left unpractised for weeks is planned as weak again, not as the
    # Mastered it once was.
    mastery = compute_mastery(db, user_id, grade, today=today)
    subjects = sorted(
        mastery["subjects"],
        key=lambda s: (s["mastery"] if s["mastery"] is not None else -1.0),
    )
    queues = {}
    for lesson in sorted(mastery["lessons"], key=lambda l: l["sort_order"]):
        if lesson["band"] != BAND_MASTERED:
            queues.setdefault(lesson["subject"], []).append(lesson)
    done_rows = db.execute(
        "SELECT plan_date, lesson_id FROM plan_done WHERE user_id = ?",
        (user_id,),
    ).fetchall()
    done_set = {(r["plan_date"], r["lesson_id"]) for r in done_rows}
    week_ago = (today - timedelta(days=6)).isoformat()
    adherence_7d = sum(
        1 for r in done_rows
        if week_ago <= r["plan_date"] <= today.isoformat())
    due_n = len(due_reviews(db, user_id, limit=100, today=today))
    mistakes_n = len(mistake_notebook(db, user_id))
    days = []
    study_days = max(days_left, 0)
    for i in range(study_days):
        day = today + timedelta(days=i)
        is_last = i == study_days - 1
        is_rest = (study_days >= 10 and not is_last
                   and (i + 1) % 7 == 0)
        todays = []
        if subjects and not is_last and not is_rest:
            # Weakest subjects repeat most: weight by rank.
            picks = [subjects[(i * 2) % len(subjects)],
                     subjects[(i * 2 + 1) % len(subjects)]]
            seen = set()
            for s in picks:
                if s["subject"] in seen:
                    continue
                seen.add(s["subject"])
                queue = queues.get(s["subject"], [])
                lesson = queue.pop(0) if queue else None
                todays.append({
                    "subject": s["subject"],
                    "mastery": s["mastery"], "band": s["band"],
                    "raw_mastery": s["raw_mastery"],
                    "days_since_last_practised":
                        s["days_since_last_practised"],
                    "fading": s["fading"],
                    "lesson_id": lesson["lesson_id"] if lesson else None,
                    "lesson_title": lesson["title"] if lesson else None,
                    "covered": lesson is None,
                    "done": bool(lesson) and (
                        day.isoformat(), lesson["lesson_id"]) in done_set,
                })
        note = None
        if is_last:
            note = "Light revision only — sleep early! 🌙"
        elif is_rest:
            note = "Rest day 🌿 — no new lessons. A short revision is " \
                   "fine, then play, family and sleep."
        days.append({
            "date": day.isoformat(), "is_today": i == 0,
            "is_rest": is_rest,
            "subjects": todays,
            "note": note,
            "due_reviews": due_n if i == 0 else None,
            "mistakes": mistakes_n if i == 0 else None,
        })
    return {"days_left": days_left, "days": days,
            "due_reviews": due_n, "mistakes": mistakes_n,
            "adherence_7d": adherence_7d}


def activity_streak(db, user_id, today=None):
    """Consecutive study days from real answers: a day counts when the
    student answered at least one question. The streak ends today if
    they already studied, else yesterday (today is not lost yet).
    Returns {"streak": int, "answered_today": int}."""
    today = today or date.today()
    rows = db.execute(
        "SELECT date(answered_at) d, COUNT(*) n FROM answers"
        " WHERE user_id = ? AND is_synthetic = 0"
        " GROUP BY date(answered_at)",
        (user_id,),
    ).fetchall()
    by_day = {r["d"]: r["n"] for r in rows}
    answered_today = by_day.get(today.isoformat(), 0)
    cursor = today if answered_today else today - timedelta(days=1)
    streak = 0
    while by_day.get(cursor.isoformat(), 0) > 0:
        streak += 1
        cursor -= timedelta(days=1)
    return {"streak": streak, "answered_today": answered_today}


def subject_breakdown(results):
    """Per-subject score breakdown for a mock exam.

    ``results`` is a list of (question_row, choice, ok) tuples.
    Returns a list of {"subject", "n", "correct", "pct"} dicts,
    weakest subject first, so the student sees exactly where the
    marks were lost. Pure function of the real answers given."""
    by_subject = {}
    for q, _choice, ok in results:
        row = by_subject.setdefault(
            q["subject"], {"subject": q["subject"], "n": 0, "correct": 0})
        row["n"] += 1
        row["correct"] += 1 if ok else 0
    out = []
    for row in by_subject.values():
        row["pct"] = round(100 * row["correct"] / row["n"]) if row["n"] else 0
        out.append(row)
    out.sort(key=lambda r: (r["pct"], r["subject"]))
    return out


def mock_band(pct):
    """Honest practice band for a mock score (60% = pass, same as the
    class exam). Practice only — not a board grade."""
    if pct >= 80:
        return "Excellent"
    if pct >= 70:
        return "Very good"
    if pct >= 60:
        return "Pass"
    return "Keep practising"


def weekly_summary(db, user_id, grade=None, today=None):
    """One child's last-7-days summary for parents, from real answers
    only: how much they studied, how well, how many old mistakes they
    fixed, plan tick-offs, and any exam/mock results this week.
    Compared with the previous 7 days so a parent can see change,
    never invented numbers."""
    today = today or date.today()
    week_ago = (today - timedelta(days=6)).isoformat()
    prev_start = (today - timedelta(days=13)).isoformat()

    def _window(start, end):
        row = db.execute(
            "SELECT COUNT(*) n, COALESCE(SUM(correct), 0) c,"
            " COUNT(DISTINCT date(answered_at)) days FROM answers"
            " WHERE user_id = ? AND is_synthetic = 0"
            " AND date(answered_at) BETWEEN ? AND ?",
            (user_id, start, end),
        ).fetchone()
        return {"n": row["n"], "correct": row["c"],
                "pct": round(100 * row["c"] / row["n"]) if row["n"] else None,
                "active_days": row["days"]}

    this_week = _window(week_ago, today.isoformat())
    prev_week = _window(prev_start,
                        (today - timedelta(days=7)).isoformat())
    # Mistakes fixed this week: a question answered wrong before, whose
    # latest answer is now correct and landed inside this week.
    fixed = db.execute(
        "SELECT COUNT(DISTINCT a.question_id) c FROM answers a"
        " WHERE a.user_id = ? AND a.is_synthetic = 0 AND a.correct = 1"
        " AND date(a.answered_at) >= ?"
        " AND a.id = (SELECT MAX(a2.id) FROM answers a2"
        "             WHERE a2.user_id = a.user_id"
        "             AND a2.question_id = a.question_id"
        "             AND a2.is_synthetic = 0)"
        " AND EXISTS (SELECT 1 FROM answers a3"
        "             WHERE a3.user_id = a.user_id"
        "             AND a3.question_id = a.question_id"
        "             AND a3.is_synthetic = 0 AND a3.correct = 0"
        "             AND a3.id < a.id)",
        (user_id, week_ago),
    ).fetchone()["c"]
    plan_done_7d = db.execute(
        "SELECT COUNT(*) c FROM plan_done WHERE user_id = ?"
        " AND plan_date BETWEEN ? AND ?",
        (user_id, week_ago, today.isoformat()),
    ).fetchone()["c"]
    mocks = db.execute(
        "SELECT grade, total, correct, pct, taken_at FROM mock_results"
        " WHERE user_id = ? AND date(taken_at) >= ?"
        " ORDER BY taken_at DESC",
        (user_id, week_ago),
    ).fetchall()
    exams = db.execute(
        "SELECT grade, total, correct, pct, taken_at FROM exam_results"
        " WHERE user_id = ? AND date(taken_at) >= ?"
        " ORDER BY taken_at DESC",
        (user_id, week_ago),
    ).fetchall()
    streak = activity_streak(db, user_id, today=today)
    return {
        "this_week": this_week, "prev_week": prev_week,
        "mistakes_fixed_7d": fixed,
        "mistakes_open": len(mistake_notebook(db, user_id)),
        "plan_done_7d": plan_done_7d,
        "mocks_7d": mocks, "exams_7d": exams,
        "streak": streak["streak"],
        "mastery": student_mastery_summary(db, user_id, grade, today=today),
    }
