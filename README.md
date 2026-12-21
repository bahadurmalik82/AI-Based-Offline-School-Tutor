# 📚 AI-Based Offline School Tutor

> **A village child with no internet should still get a great teacher.**
> An adaptive, machine-learning tutor for school students (Classes 1–12) in Sindh, Pakistan — it runs **100% offline** on an ordinary laptop, speaks and listens in English, Urdu and Sindhi, and gets smarter about each child as they learn.

🌐 **Try the free live demo:** `https://ai-based-offline-school-tutor.onrender.com`
*(see “Live demo” below — free tier sleeps after ~15 min idle, first visit takes ~50 s to wake up; the offline laptop version is the real version for village students.)*

---

## The problem

Millions of children in rural Sindh study in schools with **no internet, few teachers and almost no learning material in their own language**. A child who cannot read yet gets nothing from a textbook website — and most “AI tutors” need fast internet, a paid account and good English.

## The solution

A tutor that lives on one laptop in the village school:

- **No internet, ever** — Flask + SQLite, no CDNs, no external fonts, no cloud APIs. All data stays on the computer it runs on.
- **Made for children who cannot read yet** — picture quizzes (hear a word, tap the picture), read-aloud lessons, big buttons, a low-literacy mode, and a young-learner mode for Classes 1–2 with huge touch targets and almost no reading required.
- **In their own languages** — English, Urdu and Sindhi labels, lessons and stories.
- **A real ML tutor, not a fixed quiz** — it tracks mastery per topic, schedules revision when the child is about to forget, recommends what to study next, and groups students for the teacher. It learns only from the child's own real answers.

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

On top of that, the tutor tracks **mastery per topic** (recent-weighted accuracy: Not started → Learning → Practising → Mastered at ≥0.8 with 5+ real answers), schedules **spaced-repetition revision** (standard SM-2: correct answers push the next review out, wrong answers bring it back to tomorrow), and **recommends what to study next** (due reviews first, then fading topics, then the weakest topics, then the next unmastered lesson) — each recommendation with a plain-words **reason** from the child's own data ("You got 4 of 9 Maths questions right — a little practice here helps most").

**Forgetting-curve decay (ML v2):** estimated mastery fades when a topic is not practised — effective mastery = raw mastery × 0.5^(days since last practised / 30), a documented model assumption (about half faded after 30 days, `HALF_LIFE_DAYS` in `app/ml.py`), not a measurement. The band comes from the decayed estimate, so a topic mastered long ago can honestly drop back to Practising with a "🍂 Fading — revise to keep it" hint; the raw accuracy and the correct/total counts behind it are always shown next to the estimate, so no evidence is hidden or invented.

Models train in memory at startup from the app's own real answers only. There is no demo account and no synthetic seed data — with too little real data the dashboard honestly says **"Adapting as you learn"** instead of showing a number. Whenever an accuracy is shown, it is always shown with the number of real answers it was measured on. No model files are shipped, so there is no pickle-version problem.

## What a student gets

- **Full Class 1–12 curriculum:** 240 lessons and 960 quiz questions — Maths, English, Science, Urdu, Sindhi, Islamiat, Social Studies, Computer and Life Skills for Classes 1–8, plus Physics, Chemistry, Biology, Pakistan Studies and Computer Science for Classes 9–12 — in simple English with a short Urdu/Sindhi line. Difficulty rises class by class.
- **Board-exam prep** (`/board-prep/<grade>`): past-paper style practice sets for Matric (Classes 9–10) and Inter (Classes 11–12), balanced across the class's board subjects.
- **Quizzes** with instant feedback after every question — and the tutor's predicted chance of getting the *next* one right.
- **Mastery, revision and recommendations:** the progress page shows estimated mastery per subject and per lesson (with correct/total counts, last-practised gap and fading hints), a "Due today" revision list, and "What to study next" with a plain-words reason for each recommendation.
- **Picture quizzes** (`/pictures`): the tutor says a word out loud and the child taps the matching picture — animals, fruits, shapes, colours and numbers 1–10, all drawn as inline SVG (no image files, no internet). No reading needed. Picture answers count towards progress and accuracy exactly like quiz answers.
- **Story Mode** (`/stories`): 5 short, original moral stories, one per class — honesty, clean water, helping others, patience, sharing books — each with a Listen button, Urdu/Sindhi lines and a 3-question quiz. Finishing a story counts towards stars and earns the **Story Reader** badge.
- **Read-aloud:** every lesson, quiz question and story has a Listen button using the browser's built-in speech (speechSynthesis) — no internet or external service — with a voice picked for the lesson language and a clear message if no voice is available. Lessons also toggle between English and Urdu display.
- **Young-learner mode:** automatic for Classes 1–2 (and toggleable in settings for anyone) — huge 64px touch targets, picture-first lesson cards, read-aloud on everything, one big action per screen.
- **Writing practice** (`/practice`): trace letters A–Z, numbers 0–9 and Urdu letters on a canvas, with a Clear button and stroke counter.
- **Exam mode** (`/exam/<grade>`): a 10-question test across the class's subjects, graded on submit, with a printable result card. Results are stored per student. Works for Classes 1–12.
- **Badges and stars:** badges for first lesson finished, 100% on a quiz, 7-day activity streak, finishing a class and reading a story; shown on the progress page.
- **Certificates** (`/certificate/<grade>`): printable when the student passed that class's exam (60%+) or finished all its lessons. Works for Classes 1–12.
- **Daily revision:** the progress page shows weakest subjects and the questions most recently answered wrong, linked back to their lessons — plus the spaced-repetition due list.
- **Mistake Notebook** (`/mistakes`): every question whose latest answer was wrong, with the right answer, explanation and a retry link — fixing a mistake removes it. Includes a printable worksheet with a separate answer key for parents/teachers.
- **Bookmarks** (`/bookmarks`): save favourite lessons with one tap and find them again instantly.
- **Study Plan** (`/plan`): set your exam date once; the tutor builds a day-by-day plan from your weakest subjects (real mastery data) that advances lesson by lesson without repeats, with a rest day every seventh day in longer plans, tick-off checkboxes with 7-day adherence, daily revision/mistake jobs and a light last day. Home shows revisions due, mistakes to fix, saved lessons, study streak and days-to-exam at a glance.
- **Timed Mock Exam** (`/mock`, Classes 9–12): 20 questions balanced across the class's board subjects, or a subject-wise paper (up to 10 questions from one subject), 1 minute per question with a server-measured timer that auto-submits. Optional negative marking (−0.25 per wrong answer; blank answers lose nothing). Results are saved with a per-subject analysis (weakest first), time used, a score trend (average / best / change since last mock) and a printable result card; wrong answers feed the Mistake Notebook and mastery like real quiz answers. Practice sets only — never real board past papers.
- **Adaptive difficulty:** the next quiz question targets ~70% predicted success for *that subject* (zone of proximal development), and mastery weights harder questions more.
- **Security:** persistent random secret key, CSP/security headers, SameSite cookies, CSRF origin check **plus per-form CSRF tokens** (session token in every POST form — login/register included — validated in constant time, rotated on login/register/password change), login brute-force throttle, session regeneration on login, and password changes require the current password.
- **Search** (`/search`): find lessons, questions and stories by keyword, from the topbar search box.
- **Settings** (`/settings`): change name, class, language, theme and low-literacy / young-learner mode, and change password (current password required).
- **Profile** (`/profile`): your details, parent-linking code, badges, earned certificates and overall stats.
- **Announcements:** teachers post announcements from their dashboard, immediately or scheduled for a future date/time; students see published ones on the home page.
- **Parent accounts:** parents register, link their child with the child's 6-character linking code, and follow the child's mastery and progress — including a weekly summary (answers and accuracy vs the previous week, active days, streak, mistakes fixed/open, plan tick-offs, exam/mock results) and a printable weekly report per child.
- **Parent/teacher report** (`/report/<student_id>`, teacher only): one printable page per child — per-subject accuracy, mastery, weak topics, badges, exam results.
- **Language switch:** English / Urdu / Sindhi for nav labels, home headings and main buttons (session-based, in the topbar). Urdu and Sindhi render fully right-to-left (`dir="rtl"`: sidebar, topbar, text and progress bars mirror), while English lesson text and numbers stay readable inside RTL pages and each lesson's Urdu/Sindhi line is RTL even on English pages.
- **Low-literacy mode:** a topbar toggle for very big buttons, big icons and hidden long text (session-based).
- **Day/night mode:** a topbar toggle, remembered in localStorage; both themes keep body/muted/badge text at readable contrast.
- **Accessibility & print:** skip-to-content link, semantic landmarks, aria-labels on icon controls, associated form labels, visible keyboard focus, 44px minimum tap targets (64px in young-learner mode), and print styles that hide the sidebar/topbar/buttons and print reports, certificates and the mistake worksheet black-on-white at full width with sane page breaks.
- **Home screen:** subject cards for all subjects plus an animated mascot (pure inline SVG/CSS, offline).
- **Progress page** per student: accuracy, streak, stars, level (up to 12, one per class), badges, picture-quiz and story-quiz scores, mastery, revision, exams and certificates.
- **Teacher dashboard:** class progress, weak topics, student groups, mastery per student, answers per day for the last 14 days, model accuracy (real answers only, with sample size), announcements (with scheduling), a printable report per student, a class summary CSV download (one row per student), and database backup/restore (validated upload, safety copy kept). Students can export their own answers as CSV from the progress page. Friendly 404/500 pages.

## Measured results (not promises)

Re-run any time with `venv/bin/python -m pytest -q` and `venv/bin/python train_models.py`:

- **Tests: 88 passed** — auth (roles, parent linking, migration), seed counts (240 lessons / 960 questions, 14 subjects), lessons, full quiz flow, progress, teacher access control, ML metrics and mastery bands, SM-2 scheduling, recommendations, exam flow for Classes 9 and 12, board-exam prep, badge on a perfect quiz, certificate after a passed exam, revision, language switch, practice page, teacher-only report, read-aloud button, picture quizzes (pages, answer counting towards progress), story mode (data, pages, quiz counting, badge, missing-answer handling), search, settings, profile, announcements, mistake notebook, bookmarks, study plan, difficulty adaptation, security headers/CSRF/login throttle, timed mock exam flow/analysis/access control, study-plan v2 (advancing queue, rest day, tick-off, streak), parent weekly summary/report/access control, friendly 404, CSV export, teacher backup/restore, board content depth + idempotent seed upgrade, subject mock with negative marking + trend, Urdu/Sindhi mock/plan/parent labels, teacher class CSV + scheduled announcements, Classes 6–8 second lessons, Classes 1–5 second lessons, third board lessons 9–12, ML v2 forgetting-curve decay (no decay same day, band drop + fading after a simulated gap) and recommendation reasons (weak topic, due/overdue review, fading topic, next lesson), accessibility/RTL/print polish (dir=rtl for Urdu/Sindhi and ltr for English, skip link + landmarks + aria-labels + form labels, print/RTL/dark/focus CSS rules), security v2 (per-form CSRF tokens: missing/wrong token refused with friendly 403 on login/register/authenticated actions, token rotation on login, every POST form carries the field; password-change re-auth: wrong current password refused with the old password still working, correct current password changes it).
- **ML accuracy: reported only from real student answers, always with the sample size.** With no real answers yet, `train_models.py` prints "No real answers yet — nothing to measure" and the dashboard says "Adapting as you learn". No number is ever invented.
- **Offline check:** no external URLs (`http`, `https`, CDNs, Google Fonts) anywhere in `app/` — only the `http://127.0.0.1:5000` address in the docs.
- **Live server check:** `/`, `/login`, `/register`, `/static/style.css`, `/static/readaloud.js` → 200; `/lessons`, `/progress`, `/teacher`, `/practice`, `/stories`, `/story/ali-and-the-lost-goat`, `/exam/5`, `/report/1`, `/certificate/5`, `/search?q=Newton`, `/settings`, `/profile`, `/parent` → 302 to login when logged out, as designed. No errors in the server log.

## Run it offline (on any computer)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / Mac
pip install -r requirements.txt
python run.py
```

Then open **http://127.0.0.1:5000**

There is no demo account — register your own account from the home page (student, teacher or parent). Passwords are hashed; the minimum length is 8 characters.

## Live demo (free) — optional, for showing the project online

The project can also run as a free link on Render (`render.yaml` is already in the repo: Python, `pip install -r requirements.txt`, `python run.py`, free plan, no secret keys, no paid database).

To put it live: create a free web service at render.com from this repo (the `render.yaml` is picked up automatically) and share the link it gives you, e.g. `https://ai-based-offline-school-tutor.onrender.com` (the exact link is whatever Render assigns).

Two honest limits of the free tier, so nobody is surprised:

- **It sleeps after ~15 minutes with no visitors.** The first visit after a sleep takes about **~50 seconds to wake up** — wait on the loading page, it will open. After that it is fast.
- **The database resets on restart/sleep.** Accounts, quiz answers and progress made on the live link are demo-only and disappear when the service restarts.

**The offline laptop version is unchanged and is the real version for village students** — `python run.py` → http://127.0.0.1:5000, no internet, data stays on the computer. The live link is only a shop window so recruiters and teachers can try it without installing anything.

## Notes for the target machine

- Tested here on Python 3.12.3 (Flask 3.1.3, scikit-learn 1.9.1).
- The user's laptop runs Python 3.15.2 — install from `requirements.txt` (loose pins with wheels for 3.12+). No model files are shipped: the models train in memory at startup from real answers, so there is no pickle-version problem. Retraining takes under a second.
- The SQLite database (`instance/tutor.db`) is created on first run and is git-ignored. On first run after the rebuild, the app migrates old databases automatically: the old demo teacher account and any synthetic seed data are removed, real users and their real answers are kept.

## Project layout

- `run.py` — entry point (binds 0.0.0.0, port from `PORT` or 5000 — still http://127.0.0.1:5000 on your own laptop)
- `render.yaml` — free Render web service (Python, free plan, no secrets, no paid database; SQLite resets on restart/sleep)
- `app/__init__.py` — Flask app factory (security headers, CSRF origin + token checks, friendly error pages)
- `app/csrf.py` — per-form CSRF tokens (generate/rotate/validate)
- `app/database.py` — SQLite schema + migrations (link codes, parent links, reviews, announcements)
- `app/seed.py` — lessons and questions only (no demo account, no synthetic data)
- `app/curriculum.py` — Class 1–5 extra lessons & questions (36/144)
- `app/curriculum_6_8.py` — Classes 6–8 lessons & questions (27/108)
- `app/curriculum_9_10.py` — Matric (Classes 9–10) lessons & questions (16/64)
- `app/curriculum_11_12.py` — Inter (Classes 11–12) lessons & questions (16/64)
- `app/stories.py` — Story Mode: 5 original moral stories + quizzes (one per class)
- `app/pictures.py` — picture quizzes: inline-SVG art + round picker
- `app/i18n.py` — English/Urdu/Sindhi UI labels + subject icons (14 subjects)
- `app/ml.py` — adaptive ML engine (train/predict/group) + mastery, SM-2 revision, recommendations, analytics
- `app/routes.py` — all pages
- `app/templates/`, `app/static/style.css`, `app/static/readaloud.js` — glassmorphism UI (local only)
- `docs/demo-video-script.md` — 2-minute demo-video script (shots, narration, OBS settings)
- `tests/test_app.py` — pytest suite (`venv/bin/python -m pytest -q`)
