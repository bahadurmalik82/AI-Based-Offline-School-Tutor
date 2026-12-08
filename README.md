# Offline School Tutor — AI

A simple, fully offline ML tutor for village primary/middle school students
in Sindh, Pakistan. Flask + SQLite + scikit-learn. No internet needed at
runtime: no CDNs, no external fonts, no cloud APIs. All data stays on the
computer it runs on.

## What it does

- **Lessons** in Maths, English and Science, in simple English with short
  Urdu explanations. Big buttons, works on a basic laptop or phone browser.
- **Quizzes** with instant feedback after every question.
- **Adaptive practice (real ML):** a Logistic Regression model predicts
  whether a student will answer the next question correctly, and a Decision
  Tree picks the next difficulty level. K-Means groups students into
  Beginner / Developing / Strong on the teacher dashboard. Models train on
  the app's own quiz answers; they start from clearly-marked synthetic
  seed data and retrain as real answers come in. The dashboard shows the
  model's measured accuracy — never an invented number.
- **Progress page** per student: accuracy, streak, stars, level.
- **Teacher dashboard:** class progress, weak topics, student groups,
  model accuracy.

## Verified on the builder machine (Python 3.12.3)

- `venv/bin/python -m pytest -q` → **8 passed** (auth, lessons, full
  quiz flow, progress, teacher access control, ML metrics).
- Live server (`python run.py`): `/`, `/login`, `/register`,
  `/static/style.css` → 200; `/lessons`, `/progress`, `/teacher` → 302
  to login when logged out, as designed. No errors in the server log.
- `python train_models.py` on seed data → Logistic Regression accuracy
  **0.641 on a held-out test set (64 answers)**. That number is what
  the seed data measures — real answers will move it, and the dashboard
  always shows what it was measured on.

## Run it (on any computer)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / Mac
pip install -r requirements.txt
python run.py
```

Then open **http://127.0.0.1:5000**

Demo accounts (change the teacher password after first login):

- Teacher: `teacher` / `teacher123`
- Student: register your own account from the home page.

## Notes for the target machine

- Tested here on Python 3.12.3 (Flask 3.1.3, scikit-learn 1.9.1).
- The user's laptop runs Python 3.15.2 — install from `requirements.txt`
  (loose pins with wheels for 3.12+). No model files are shipped: the
  models train in memory at startup from the seed data + real answers, so
  there is no pickle-version problem. Retraining takes under a second.
- The SQLite database (`instance/tutor.db`) is created on first run and
  is git-ignored.

## Project layout

- `run.py` — entry point
- `app/__init__.py` — Flask app factory
- `app/database.py` — SQLite schema
- `app/seed.py` — lessons, questions, synthetic seed answers
- `app/ml.py` — adaptive ML engine (train/predict/group)
- `app/routes.py` — all pages
- `app/templates/`, `app/static/style.css` — glassmorphism UI (local only)
- `tests/test_app.py` — pytest suite (`venv/bin/python -m pytest -q`)
