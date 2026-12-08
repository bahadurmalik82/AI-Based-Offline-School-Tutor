"""Seed data: demo teacher, 45 lessons, 180 quiz questions, and clearly
marked synthetic practice answers (40 made-up students) so the ML models
have something to learn from on first run. Real student answers replace
them over time; the dashboard always shows how many answers are real.
"""
import random

from werkzeug.security import generate_password_hash

from .curriculum import NEW_LESSONS, NEW_QUESTIONS

# One precomputed hash for all synthetic seed users (password "seed") —
# hashing 40 users one by one made first startup take ~12 seconds.
SEED_PASSWORD_HASH = (
    "scrypt:32768:8:1$I2HiRv4u8ubaFzdp$0da431830b4e35aa55fe3e6498b87c079"
    "63e69974a1fb297036ec57490184df088becab060c7806f8a311b90625e0234ec7b"
    "e8ff47573e6b42dc354c752908f0"
)

LESSONS = [
    # subject, level, title, urdu title, body
    ("Maths", 1, "Counting & Addition", "گنتی اور جمع",
     "Counting is the first step of maths. We count 1, 2, 3, 4, 5 and keep going. "
     "Addition means putting things together. If you have 2 mangoes and your friend gives you 3 more, "
     "you have 2 + 3 = 5 mangoes.\n\n"
     "Try it with your fingers: hold up 4 fingers, then add 2 more. How many now? That is addition!\n\n"
     "Urdu: جمع کا مطلب ہے چیزوں کو ملانا۔ 2 اور 3 مل کر 5 بنتے ہیں۔"),
    ("Maths", 2, "Subtraction & Multiplication", "تفریق اور ضرب",
     "Subtraction means taking away. If you have 7 pencils and give 3 to a friend, you have 7 − 3 = 4 left.\n\n"
     "Multiplication is fast addition. 3 × 4 means 3 groups of 4: 4 + 4 + 4 = 12. "
     "Learn the times tables a little every day and maths becomes easy.\n\n"
     "Urdu: ضرب تیز جمع ہے۔ 3 × 4 کا مطلب ہے 4 کو تین بار جمع کرنا۔"),
    ("Maths", 3, "Fractions & Division", "کسر اور تقسیم",
     "A fraction is a part of a whole. Half a roti is 1/2. One quarter of 12 is 3, because 12 ÷ 4 = 3.\n\n"
     "Division means sharing equally. 12 sweets shared by 4 friends: each friend gets 12 ÷ 4 = 3 sweets. "
     "Fractions and division are the same idea — sharing fairly.\n\n"
     "Urdu: کسر پورے کا حصہ ہے۔ آدھی روٹی 1/2 ہے۔"),
    ("English", 1, "Letters & Sounds", "حروف اور آوازیں",
     "English has 26 letters: A to Z. Each letter has a sound. B says 'buh' like in 'ball'. "
     "S says 'sss' like in 'sun'.\n\n"
     "Say the letters out loud every day. Point at things and say their first letter: 'B for book, C for cat'.\n\n"
     "Urdu: ہر حرف کی ایک آواز ہوتی ہے۔ روزانہ حروف بلند آواز میں پڑھیں۔"),
    ("English", 2, "Simple Sentences", "آسان جملے",
     "A sentence tells a full idea. It starts with a capital letter and ends with a full stop. "
     "Example: 'Ali reads a book.'\n\n"
     "Every sentence needs a doing word (verb): 'She runs.' 'We eat.' 'Birds fly.' "
     "Make 5 sentences about your day today.\n\n"
     "Urdu: جملہ مکمل بات بتاتا ہے۔ بڑے حرف سے شروع ہوتا ہے اور نقطے پر ختم ہوتا ہے۔"),
    ("English", 3, "Reading & Tenses", "پڑھنا اور زمانے",
     "Tenses tell us WHEN something happens. Present: 'I play.' Past: 'I played.' Future: 'I will play.'\n\n"
     "When you read a story, ask: who is it about, what happened, and when? "
     "Reading a little every day makes your English strong.\n\n"
     "Urdu: زمانہ بتاتا ہے کام کب ہوا — ابھی، پہلے، یا بعد میں۔"),
    ("Science", 1, "Living Things", "جاندار چیزیں",
     "Living things grow, eat and breathe. Plants, animals and people are living things. "
     "A stone is not alive — it does not grow or eat.\n\n"
     "Plants need sunlight, water and air to grow. Animals need food and water. "
     "We must take care of living things around us.\n\n"
     "Urdu: جاندار بڑھتے ہیں، کھاتے ہیں اور سانس لیتے ہیں۔"),
    ("Science", 2, "Water & Air", "پانی اور ہوا",
     "Water covers most of the Earth. We drink it, wash with it and grow crops with it. "
     "Never waste water — turn off the tap.\n\n"
     "Air is all around us, even though we cannot see it. We breathe air to live. "
     "Wind is moving air. Clean air keeps us healthy.\n\n"
     "Urdu: پانی زندگی ہے۔ ہوا ہم ہر وقت سانس لیتے ہیں۔"),
    ("Science", 3, "The Sun, Moon & Energy", "سورج، چاند اور توانائی",
     "The Sun gives us light and heat. Plants use sunlight to make food. "
     "The Moon shines at night by reflecting sunlight.\n\n"
     "Energy makes things move and work. We get energy from food, from the Sun, from wind and from water. "
     "Save energy: switch off lights you do not need.\n\n"
     "Urdu: سورج روشنی اور گرمی دیتا ہے۔ توانائی سے چیزیں چلتی ہیں۔"),
]

# lesson_index (1-based in LESSONS), difficulty, question, options, correct, explanation
QUESTIONS = [
    (1, 1, "What is 2 + 3?", ["4", "5", "6", "3"], "B", "2 + 3 = 5. Count: 2, then 3 more makes 5."),
    (1, 1, "Count the stars: ★★★★★★ How many?", ["5", "6", "7", "4"], "B", "Count them one by one: there are 6 stars."),
    (1, 1, "What is 4 + 4?", ["6", "7", "8", "9"], "C", "4 + 4 = 8. Double 4 is 8."),
    (1, 1, "Ali has 3 books. His mother gives him 2 more. How many books now?", ["4", "5", "6", "3"], "B", "3 + 2 = 5 books."),
    (2, 2, "What is 7 − 3?", ["3", "4", "5", "6"], "B", "7 − 3 = 4. Take 3 away from 7 and 4 are left."),
    (2, 2, "What is 3 × 4?", ["10", "11", "12", "14"], "C", "3 × 4 = 12. That is 4 + 4 + 4."),
    (2, 2, "What is 5 × 2?", ["8", "9", "10", "12"], "C", "5 × 2 = 10. Two groups of 5 make 10."),
    (2, 2, "Sara had 10 rupees. She spent 4 rupees. How much is left?", ["4", "5", "6", "7"], "C", "10 − 4 = 6 rupees left."),
    (3, 3, "What is half of 10?", ["4", "5", "6", "3"], "B", "Half of 10 is 5, because 10 ÷ 2 = 5."),
    (3, 3, "12 sweets are shared equally by 4 friends. Each friend gets?", ["2", "3", "4", "6"], "B", "12 ÷ 4 = 3 sweets each."),
    (3, 3, "Which fraction is the biggest?", ["1/2", "1/4", "1/8", "1/10"], "A", "1/2 is half — bigger than a quarter, an eighth or a tenth."),
    (3, 3, "What is 20 ÷ 5?", ["3", "4", "5", "6"], "B", "20 ÷ 5 = 4, because 5 × 4 = 20."),
    (4, 1, "Which letter comes after B?", ["A", "C", "D", "E"], "B", "The alphabet goes A, B, C — so C comes after B."),
    (4, 1, "What sound does 'S' make in 'sun'?", ["sss", "mmm", "buh", "kuh"], "A", "S says 'sss', like in sun and snake."),
    (4, 1, "Which word starts with the letter 'C'?", ["Apple", "Cat", "Dog", "Egg"], "B", "Cat starts with C."),
    (4, 1, "How many letters are in the English alphabet?", ["24", "25", "26", "27"], "C", "There are 26 letters, A to Z."),
    (5, 2, "Choose the correct sentence.", ["ali reads book", "Ali reads a book.", "ali Reads a Book", "Ali reads a book"], "B", "A sentence starts with a capital letter and ends with a full stop."),
    (5, 2, "Which word is the doing word (verb) in 'Birds fly'?", ["Birds", "fly", "the", "and"], "B", "'Fly' is the action — it is the verb."),
    (5, 2, "Fill in the blank: 'She ___ to school.'", ["go", "goes", "going", "gone"], "B", "'She goes to school' — with 'she' we use 'goes'."),
    (5, 2, "Which is a full sentence?", ["The red ball", "Runs fast", "The boy runs fast.", "In the garden"], "C", "'The boy runs fast.' has a subject and a verb and ends with a full stop."),
    (6, 3, "Which sentence is in the past tense?", ["I play.", "I played.", "I will play.", "I am playing."], "B", "'Played' happened before — that is the past tense."),
    (6, 3, "Choose the future tense: 'Tomorrow, we ___ a match.'", ["play", "played", "will play", "playing"], "C", "'Will play' talks about tomorrow — the future."),
    (6, 3, "What is the past of 'eat'?", ["eated", "ate", "eating", "eats"], "B", "The past of 'eat' is 'ate'."),
    (6, 3, "Which word means 'before now'?", ["Yesterday", "Tomorrow", "Today", "Next week"], "A", "Yesterday already happened — it is the past."),
    (7, 1, "Which one is a living thing?", ["Stone", "Chair", "Tree", "Book"], "C", "A tree grows and needs water and sunlight — it is alive."),
    (7, 1, "What do plants need to grow?", ["Sunlight, water and air", "Plastic and metal", "Darkness only", "Nothing"], "A", "Plants need sunlight, water and air to grow."),
    (7, 1, "Which animal needs food and water to live?", ["Rock", "Goat", "Bicycle", "Cup"], "B", "A goat is alive — it eats and drinks."),
    (7, 1, "What do we do when we breathe?", ["Eat food", "Take in air", "Drink water", "Sleep"], "B", "Breathing means taking air into our body."),
    (8, 2, "Why should we not waste water?", ["Water is life", "Water is dirty", "Water is heavy", "Water is hot"], "A", "Water is life — we drink it and grow food with it."),
    (8, 2, "What is wind?", ["Moving air", "Hot water", "Sunlight", "Rain"], "A", "Wind is air that is moving."),
    (8, 2, "We cannot see air, but we can…", ["breathe it", "eat it", "hold it in a box", "paint it"], "A", "We breathe air all the time, even though we cannot see it."),
    (8, 2, "Which is a good habit?", ["Leaving the tap open", "Turning off the tap", "Throwing water away", "Wasting water"], "B", "Turning off the tap saves water."),
    (9, 3, "What gives us light and heat in the day?", ["The Moon", "The Sun", "A star far away", "A lamp"], "B", "The Sun gives us light and heat."),
    (9, 3, "The Moon shines at night because it…", ["makes its own light", "reflects sunlight", "is on fire", "is a lamp"], "B", "The Moon reflects the Sun's light."),
    (9, 3, "Which one saves energy?", ["Leaving lights on", "Switching off lights you do not need", "Using two fans", "Keeping the TV on"], "B", "Switching off lights you do not need saves energy."),
    (9, 3, "Plants use sunlight to…", ["sleep", "make food", "drink water", "hide"], "B", "Plants use sunlight to make their food."),
]


def seed_all(db):
    row = db.execute(
        "SELECT id FROM users WHERE username = ?", ("teacher",)
    ).fetchone()
    if row is None:
        db.execute(
            "INSERT INTO users (username, password_hash, full_name, role, grade)"
            " VALUES (?, ?, ?, 'teacher', 0)",
            ("teacher", generate_password_hash("teacher123"), "Teacher"),
        )

    if db.execute("SELECT COUNT(*) c FROM lessons").fetchone()["c"] == 0:
        lesson_ids = []
        all_lessons = list(LESSONS) + list(NEW_LESSONS)
        for i, (subject, level, title, urdu, body) in enumerate(all_lessons):
            cur = db.execute(
                "INSERT INTO lessons (subject, level, title, title_urdu, body, sort_order)"
                " VALUES (?, ?, ?, ?, ?, ?)",
                (subject, level, title, urdu, body, i),
            )
            lesson_ids.append(cur.lastrowid)
        title_to_id = {l[2]: lid for l, lid in zip(all_lessons, lesson_ids)}
        for li, diff, q, opts, correct, expl in QUESTIONS:
            lesson_id = lesson_ids[li - 1]
            subject = LESSONS[li - 1][0]
            db.execute(
                "INSERT INTO questions (lesson_id, subject, difficulty, question,"
                " option_a, option_b, option_c, option_d, correct, explanation)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (lesson_id, subject, diff, q, opts[0], opts[1], opts[2], opts[3],
                 correct, expl),
            )
        for title, qs in NEW_QUESTIONS.items():
            lesson_id = title_to_id[title]
            subject = next(l[0] for l in NEW_LESSONS if l[2] == title)
            for diff, q, opts, correct, expl in qs:
                db.execute(
                    "INSERT INTO questions (lesson_id, subject, difficulty, question,"
                    " option_a, option_b, option_c, option_d, correct, explanation)"
                    " VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (lesson_id, subject, diff, q, opts[0], opts[1], opts[2], opts[3],
                     correct, expl),
                )
        _seed_synthetic_answers(db)
    db.commit()


def _seed_synthetic_answers(db):
    """40 made-up students, ~8 answers each. A stronger student is more
    likely to answer correctly; harder questions are missed more often.
    This is SEED data only — it is labelled is_synthetic=1 and the
    teacher dashboard shows the real-vs-synthetic split."""
    rng = random.Random(42)
    questions = db.execute(
        "SELECT id, subject, difficulty FROM questions"
    ).fetchall()
    for s in range(1, 41):
        skill = rng.uniform(0.35, 0.95)
        user = db.execute(
            "INSERT INTO users (username, password_hash, full_name, role, grade)"
            " VALUES (?, ?, ?, 'student', ?)",
            (f"synth_{s:02d}", SEED_PASSWORD_HASH,
             f"Seed Student {s}", rng.choice([3, 4, 5])),
        ).lastrowid
        answered = correct = streak = 0
        for q in rng.sample(questions, 8):
            p = skill - 0.18 * (q["difficulty"] - 1)
            is_correct = 1 if rng.random() < max(0.05, min(0.97, p)) else 0
            acc_before = (correct / answered) if answered else 0.5
            db.execute(
                "INSERT INTO answers (user_id, question_id, subject, difficulty,"
                " correct, accuracy_before, streak_before, level_before, is_synthetic)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)",
                (user, q["id"], q["subject"], q["difficulty"], is_correct,
                 round(acc_before, 3), streak, 1 + correct // 10),
            )
            answered += 1
            correct += is_correct
            streak = streak + 1 if is_correct else 0
        db.execute(
            "INSERT INTO progress (user_id, total_answered, total_correct, streak,"
            " best_streak, level, stars) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (user, answered, correct, streak, streak, 1 + correct // 10,
             correct // 5),
        )
