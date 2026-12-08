# 📚 AI-Based Offline School Tutor

> **A village child with no internet should still get a great teacher.**
> An adaptive, machine-learning tutor for primary school students (Classes 1–5) in Sindh, Pakistan — it runs **100% offline** on an ordinary laptop, speaks and listens in English, Urdu and Sindhi, and gets smarter about each child as they learn.

🌐 **Try the free live demo:** `https://ai-based-offline-school-tutor.onrender.com`
*(see “Live demo” below — free tier sleeps after ~15 min idle, first visit takes ~50 s to wake up; the offline laptop version is the real version for village students.)*

---

## The problem

Millions of children in rural Sindh study in schools with **no internet, few teachers and almost no learning material in their own language**. A child who cannot read yet gets nothing from a textbook website — and most “AI tutors” need fast internet, a paid account and good English.

## The solution

A tutor that lives on one laptop in the village school:

- **No internet, ever** — Flask + SQLite, no CDNs, no external fonts, no cloud APIs. All data stays on the computer it runs on.
- **Made for children who cannot read yet** — picture quizzes (hear a word, tap the picture), read-aloud lessons, big buttons, a low-literacy mode.
- **In their own languages** — English, Urdu and Sindhi labels, lessons and stories.
- **A real ML tutor, not a fixed quiz** — it predicts how likely the child is to answer the next question, picks the difficulty, and groups students for the teacher.

## How the ML works

```
Student answers a question
        │
        ▼
┌──────────────────────────────┐
│  Logistic Regression         │  P(next answer correct)
│  from: difficulty, accuracy  │  from the child's own
│  so far, streak, level,      │  answers — shown on the
│  subject                     │  feedback page after
└──────────────┬───────────────┘  every question
               │
               ▼
┌──────────────────────────────┐
│  Decision Tree               │  picks the NEXT question's
│  difficulty (1–3)            │  difficulty: easier when the
│                              │  child struggles, harder
└──────────────┬───────────────┘  when they shine
               │
               ▼
┌──────────────────────────────┐
│  K-Means (k=3)               │  groups the class into
│  on the teacher dashboard    │  Beginner / Developing /
│                              │  Strong, so the teacher
└──────────────────────────────┘  knows who needs help
```

Models train in memory at startup from the app's own answers. They start from clearly-marked **synthetic seed data** (320 answers from 40 made-up students) and retrain as real answers come in. The dashboard always shows the model's **measured** accuracy — never an invented number. No model files are shipped, so there is no pickle-version problem.

## What a student gets

- **Full Class 1–5 curriculum:** 45 lessons (9 subjects × 5 classes) and 180 quiz questions — Maths, English, Science, Urdu, Sindhi, Islamiat, Social Studies, Computer and Life Skills — in simple English with a short Urdu/Sindhi line. Difficulty rises class by class (capped at 3).
- **Quizzes** with instant feedback after every question — and the tutor's predicted chance of getting the *next* one right.
- **Picture quizzes** (`/pictures`): the tutor says a word out loud and the child taps the matching picture — animals, fruits, shapes, colours and numbers 1–10, all drawn as inline SVG (no image files, no internet). No reading needed. Picture answers count towards progress and accuracy exactly like quiz answers.
- **Story Mode** (`/stories`): 5 short, original moral stories, one per class — honesty, clean water, helping others, patience, sharing books — each with a Listen button, Urdu/Sindhi lines and a 3-question quiz. Finishing a story counts towards stars and earns the **Story Reader** badge.
- **Read-aloud:** every lesson and story has a Listen button using the browser's built-in speech (speechSynthesis) — no internet or external service — with a voice picked for the lesson language and a clear message if no voice is available. Lessons also toggle between English and Urdu display.
- **Writing practice** (`/practice`): trace letters A–Z, numbers 0–9 and Urdu letters on a canvas, with a Clear button and stroke counter.
- **Exam mode** (`/exam/<grade>`): a 10-question test across the class's subjects, graded on submit, with a printable result card. Results are stored per student.
- **Badges and stars:** badges for first lesson finished, 100% on a quiz, 7-day activity streak, finishing a class and reading a story; shown on the progress page.
- **Certificates** (`/certificate/<grade>`): printable when the student passed that class's exam (60%+) or finished all its lessons.
- **Daily revision:** the progress page shows weakest subjects and the questions most recently answered wrong, linked back to their lessons.
- **Parent/teacher report** (`/report/<student_id>`, teacher only): one printable page per child — per-subject accuracy, weak topics, badges, exam results.
- **Language switch:** English / Urdu / Sindhi for nav labels, home headings and main buttons (session-based, in the topbar).
- **Low-literacy mode:** a topbar toggle for very big buttons, big icons and hidden long text (session-based).
- **Day/night mode:** a topbar toggle, remembered in localStorage.
- **Home screen:** subject cards for all 9 subjects plus an animated mascot (pure inline SVG/CSS, offline).
- **Progress page** per student: accuracy, streak, stars, level (up to 5, one per class), badges, picture-quiz and story-quiz scores, revision, exams and certificates.
- **Teacher dashboard:** class progress, weak topics, student groups, model accuracy, and a printable report per student.

## Measured results (not promises)

Re-run any time with `venv/bin/python -m pytest -q` and `venv/bin/python train_models.py`:

- **Tests: 25 passed** — auth, seed counts (45 lessons / 180 questions / 320 synthetic answers), lessons, full quiz flow, progress, teacher access control, ML metrics, exam flow, badge on a perfect quiz, certificate after a passed exam, revision, language switch, practice page, teacher-only report, read-aloud button, picture quizzes (pages, answer counting towards progress), story mode (data, pages, quiz counting, badge, missing-answer handling).
- **ML accuracy: 0.594** — Logistic Regression, measured on a held-out test set of 64 seed answers (`python train_models.py`). That number is what the seed data measures — real answers will move it, and the dashboard always shows what it was measured on.
- **Offline check:** no external URLs (`http`, `https`, CDNs, Google Fonts) anywhere in `app/` — only the `http://127.0.0.1:5000` address in the docs.
- **Live server check:** `/`, `/login`, `/register`, `/static/style.css` → 200; `/lessons`, `/progress`, `/teacher`, `/practice`, `/stories`, `/story/ali-and-the-lost-goat`, `/exam/5`, `/report/1`, `/certificate/5` → 302 to login when logged out, as designed. Logged in: `/lessons`, `/lesson/1`, `/lesson/45`, `/quiz/1`, `/pictures`, `/picture-quiz/animals`, `/stories`, `/story/meena-and-the-little-seed`, `/practice`, `/progress`, `/exam/5` → 200. No errors in the server log.

## Run it offline (on any computer)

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

## Live demo (free) — optional, for showing the project online

The project can also run as a free link on Render (`render.yaml` is already in the repo: Python, `pip install -r requirements.txt`, `python run.py`, free plan, no secret keys, no paid database).

To put it live: create a free web service at render.com from this repo (the `render.yaml` is picked up automatically) and share the link it gives you, e.g. `https://ai-based-offline-school-tutor.onrender.com` (the exact link is whatever Render assigns).

Two honest limits of the free tier, so nobody is surprised:

- **It sleeps after ~15 minutes with no visitors.** The first visit after a sleep takes about **~50 seconds to wake up** — wait on the loading page, it will open. After that it is fast.
- **The database resets on restart/sleep.** Accounts, quiz answers and progress made on the live link are demo-only and disappear when the service restarts. The teacher demo login (`teacher` / `teacher123`) is re-created fresh on every start.

**The offline laptop version is unchanged and is the real version for village students** — `python run.py` → http://127.0.0.1:5000, no internet, data stays on the computer. The live link is only a shop window so recruiters and teachers can try it without installing anything.

## Notes for the target machine

- Tested here on Python 3.12.3 (Flask 3.1.3, scikit-learn 1.9.1).
- The user's laptop runs Python 3.15.2 — install from `requirements.txt` (loose pins with wheels for 3.12+). No model files are shipped: the models train in memory at startup from the seed data + real answers, so there is no pickle-version problem. Retraining takes under a second.
- The SQLite database (`instance/tutor.db`) is created on first run and is git-ignored.

## Project layout

- `run.py` — entry point (binds 0.0.0.0, port from `PORT` or 5000 — still http://127.0.0.1:5000 on your own laptop)
- `render.yaml` — free Render web service (Python, free plan, no secrets, no paid database; SQLite resets on restart/sleep)
- `app/__init__.py` — Flask app factory
- `app/database.py` — SQLite schema
- `app/seed.py` — lessons, questions, synthetic seed answers
- `app/curriculum.py` — Class 1–5 extra lessons & questions (36/144)
- `app/stories.py` — Story Mode: 5 original moral stories + quizzes (one per class)
- `app/pictures.py` — picture quizzes: inline-SVG art + round picker
- `app/i18n.py` — English/Urdu/Sindhi UI labels + subject icons
- `app/ml.py` — adaptive ML engine (train/predict/group)
- `app/routes.py` — all pages
- `app/templates/`, `app/static/style.css` — glassmorphism UI (local only)
- `docs/demo-video-script.md` — 2-minute demo-video script (shots, narration, OBS settings)
- `tests/test_app.py` — pytest suite (`venv/bin/python -m pytest -q`)
