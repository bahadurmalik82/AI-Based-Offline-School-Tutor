# Demo video script — AI-Based Offline School Tutor (2 minutes)

**Goal:** show, in 2 minutes, that a village child with no internet can learn with this tutor — and that real ML adapts to the child. Record it yourself on your laptop; do not upload anything. No video is recorded by the app.

## Before you record — checklist (5 minutes)

1. Close WhatsApp, extra browser tabs and anything that shows notifications.
2. Turn your Wi-Fi **off** — the video must prove the app works offline. (Say so on camera: “Wi-Fi is off.”)
3. Start the app fresh so the demo is clean:
   ```bash
   python run.py
   ```
   Then open **http://127.0.0.1:5000** in Chrome, full screen (F11).
4. Log in as the demo teacher once (`teacher` / `teacher123`), then log out — this proves the teacher account works and the dashboard has data. For the student part, register a demo student, e.g. username `demo`, name `Demo Student`, Class 3.
5. Open Notepad with your narration lines (below) so you can read them while recording.
6. Do one practice run of the clicks below before you press record.

## OBS settings (same setup as your YouTube project videos)

- **Video:** 1920×1080, 30 FPS, MP4, x264, CBR 8000 Kbps.
- **Audio:** 48 kHz. Mic 15–20 cm away, room quiet, fan OFF. Filters: RNNoise, Noise Gate (Close −32 dB / Open −26 dB), Compressor 3:1 at −18 dB. Speak so the meter sits at −12 to −6 dB, never red.
- **Scene:** Display Capture (full laptop screen) + Video Capture Device in a small circle, bottom-right (~320×320, circle mask). Hotkeys: F9 start, F10 stop.
- **Record a 10-second test first** and play it back: voice clear, screen sharp, no echo.

## The 2-minute script

| Time | What you show on screen | What you say (simple English) |
|---|---|---|
| 0:00–0:15 | Home page. Show Wi-Fi off (taskbar icon), then the glassmorphism home screen with the mascot and 9 subject cards. | “This is the Offline School Tutor. My Wi-Fi is off — there is no internet here. A village child can still learn with it.” |
| 0:15–0:40 | Click **Maths → Counting & Addition** lesson. Tap **🔊 Listen** — the lesson reads itself out. Scroll the lesson, then click **Take the quiz**. | “Lessons are in simple English, with Urdu and Sindhi lines. A child who cannot read well can press Listen and hear the lesson.” |
| 0:40–1:05 | Answer 2 quiz questions (one right, one wrong on purpose). Show the feedback page — the tutor's predicted chance for the next question. | “After every answer, the tutor tells the child the chance of getting the next one right. That is the machine learning — it learns how the child learns.” |
| 1:05–1:25 | Click **Picture Quiz → Animals**. Tap **🔊 Hear the word**, then tap the matching picture. | “For children who cannot read at all — the tutor says a word, the child taps the picture. No reading needed.” |
| 1:25–1:45 | Click **Stories → Meena and the Little Seed**. Tap **🔊 Listen**, scroll, answer one story question. | “Story Mode — five moral stories, one for every class, with a quiz after each story. This one teaches patience and hard work.” |
| 1:45–2:00 | Log out, log in as **teacher / teacher123**, show the Teacher Dashboard (class accuracy, weak topics, student groups). End on the home page. | “And for the teacher — a dashboard that shows the whole class: who is weak in which subject, and who needs help. All of this, with no internet.” |

## After recording

1. Watch the whole video once: check the voice is clear, the screen is sharp, and every click worked.
2. Trim only the start/end in CapCut or DaVinci (1080p, 30 FPS). No background music — your voice is enough.
3. Suggested YouTube title: **“An AI Tutor That Works Without Internet — for Village Students | Offline School Tutor”**
4. Suggested description line: “Flask + SQLite + scikit-learn. 45 lessons, 180 questions, 9 subjects, Classes 1–5. Picture quizzes, Story Mode, adaptive ML. Runs fully offline — demo recorded with Wi-Fi off.”
5. Upload the video, then add its link to the README's live-demo section and to the GitHub repo's About → Website field.

## If something goes wrong while recording

- **Voice does not play:** the laptop has no English voice installed — say so in the video (“on this laptop the voice is missing, so I will read it”) and keep going; the buttons and quizzes still work.
- **App does not start:** check the terminal — `python run.py` must show the server running on port 5000, and the database file is created on first run.
- **A click does nothing:** stop, refresh the page (Ctrl+Shift+R), and re-record just that shot — then cut the bad part out while editing.
