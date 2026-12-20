"""Offline UI labels (English / Urdu / Sindhi) and subject icons.

Session-based: the chosen language lives in ``session['lang']`` and the
labels dict is injected into every template by a context processor in
routes.py. Sindhi labels are in Sindhi (Arabic) script.
"""

SUBJECTS = [
    "Maths", "English", "Science", "Urdu", "Sindhi",
    "Islamiat", "Social Studies", "Computer", "Life Skills",
    "Physics", "Chemistry", "Biology", "Pakistan Studies",
    "Computer Science",
]

SUBJECT_ICONS = {
    "Maths": "🔢", "English": "🔤", "Science": "🔬", "Urdu": "📖",
    "Sindhi": "📜", "Islamiat": "🕌", "Social Studies": "🌍",
    "Computer": "💻", "Life Skills": "🌱",
    "Physics": "⚛️", "Chemistry": "🧪", "Biology": "🧬",
    "Pakistan Studies": "🇵🇰", "Computer Science": "🖥️",
}

SUBJECT_BLURBS = {
    "Maths": "Counting, adding, subtracting, multiplying, fractions and decimals — step by step.",
    "English": "Letters, words, simple sentences, reading and essays — in easy English.",
    "Science": "Living things, water, air, plants and the human body — see how the world works.",
    "Urdu": "Urdu letters, words, sentences, stories and grammar — read and write Urdu well.",
    "Sindhi": "Sindhi letters, words, numbers, sentences and reading — our own language.",
    "Islamiat": "Five pillars, wudu and salah, good manners, prophets and the Holy Quran.",
    "Social Studies": "Family, village and town, Pakistan, maps, weather and good citizens.",
    "Computer": "What a computer is, keyboard and mouse, safety, files and the internet.",
    "Life Skills": "Clean hands, healthy food, road safety, money and helping others.",
    "Physics": "Motion, Newton's laws, electricity, vectors and electric fields — Matric and Inter physics.",
    "Chemistry": "Atoms, the periodic table, acids and bases, bonding and organic chemistry.",
    "Biology": "Cells, genetics, the human body, biotechnology and health.",
    "Pakistan Studies": "The Pakistan Movement, the constitution, foreign policy and Pakistan since 1947.",
    "Computer Science": "Number systems, C programming, data structures, databases and networks.",
}

LABELS = {
    "en": {
        "home": "Home", "lessons": "Lessons", "progress": "My Progress",
        "teacher": "Teacher Dashboard", "login": "Login", "logout": "Logout",
        "join": "Join free", "start": "Start learning — it's free",
        "continue": "Continue learning", "have_account": "I already have an account",
        "practice": "Writing Practice", "exam": "Exam",
        "pictures": "Picture Quiz",
        "pictures_blurb": "Hear a word, tap the matching picture — no reading needed. Animals, fruits, shapes, colours and numbers 1–10.",
        "stories": "Stories",
        "stories_blurb": "Short moral stories, one for every class — read, listen and answer 3 questions. Honesty, kindness, patience and sharing.",
        "certificates": "Certificates", "simple": "Simple mode",
        "day": "🌙 Night", "hero_title": "Learn at your own pace — even without internet",
        "hero_sub": "Simple lessons and quizzes in Maths, English, Science, Urdu, Sindhi and more for village school students in Sindh.",
        "smart": "Smart practice",
        "smart_blurb": "The tutor watches how you answer and picks the next question at the right level for you — easy when you struggle, harder when you shine.",
        "pick_lesson": "Pick a lesson", "mistakes": "Mistake Notebook",
        "bookmarks": "My Bookmarks", "plan": "Study Plan",
        "mock": "Mock Exam",
    },
    "ur": {
        "home": "ہوم", "lessons": "اسباق", "progress": "میری پیش رفت",
        "teacher": "استاد ڈیش بورڈ", "login": "لاگ ان", "logout": "لاگ آؤٹ",
        "join": "مفت شامل ہوں", "start": "سیکھنا شروع کریں — مفت ہے",
        "continue": "سیکھنا جاری رکھیں", "have_account": "میرا اکاؤنٹ پہلے سے ہے",
        "practice": "لکھنے کی مشق", "exam": "امتحان",
        "pictures": "تصویری کوئز",
        "pictures_blurb": "لفظ سنیں اور صحیح تصویر پر ٹیپ کریں — پڑھنے کی ضرورت نہیں۔ جانور، پھل، شکلیں، رنگ اور 1 سے 10 تک گنتی۔",
        "stories": "کہانیاں",
        "stories_blurb": "ہر کلاس کے لیے ایک چھوٹی اخلاقی کہانی — پڑھیں، سنیں اور 3 سوالات کے جواب دیں۔ ایمانداری، مہربانی، صبر اور بانٹنا۔",
        "certificates": "سرٹیفکیٹ", "simple": "آسان موڈ",
        "day": "🌙 رات", "hero_title": "اپنی رفتار سے سیکھیں — بغیر انٹرنیٹ کے",
        "hero_sub": "سندھ کے دیہی اسکول کے بچوں کے لیے ریاضی، انگریزی، سائنس، اردو، سندھی اور مزید آسان اسباق اور سوالات۔",
        "smart": "ذہین مشق",
        "smart_blurb": "ٹیوٹر دیکھتا ہے آپ کیسے جواب دیتے ہیں اور اگلا سوال آپ کی سطح کے مطابق چنتا ہے۔",
        "pick_lesson": "سبق چنیں", "mistakes": "غلطیوں کی کاپی",
        "bookmarks": "میرے نشانات", "plan": "مطالعہ کا منصوبہ",
        "mock": "فرضی امتحان",
    },
    "sd": {
        "home": "گهر", "lessons": "سبق", "progress": "منهنجي ترقي",
        "teacher": "استاد ڊيش بورڊ", "login": "لاگ ان", "logout": "لاگ آؤٽ",
        "join": "مفت شامل ٿيو", "start": "سکڻ شروع ڪريو — مفت آهي",
        "continue": "سکڻ جاري رکو", "have_account": "منهنجو اڪائونٽ اڳي ئي آهي",
        "practice": "لکڻ جي مشق", "exam": "امتحان",
        "pictures": "تصويري ڪوئز",
        "pictures_blurb": "لفظ ٻڌو ۽ صحيح تصوير تي ٽيپ ڪريو — پڙهڻ جي ضرورت ناهي. جانور، ميوو، شڪليون، رنگ ۽ 1 کان 10 تائين ڳڻپ.",
        "stories": "ڪهاڻيون",
        "stories_blurb": "هر ڪلاس لاءِ هڪ ننڍڙي اخلاقي ڪهاڻي — پڙهو، ٻڌو ۽ 3 سوالن جا جواب ڏيو. ايمانداري، مهرباني، صبر ۽ ونڊڻ.",
        "certificates": "سرٽيفڪيٽ", "simple": "سادو موڊ",
        "day": "🌙 رات", "hero_title": "پنهنجي رفتار سان سکو — انٽرنيٽ کان سواءِ به",
        "hero_sub": "سنڌ جي ڳوٺاڻن اسڪولن جي شاگردن لاءِ رياضي، انگريزي، سائنس، اردو، سنڌي ۽ ٻين جا سادا سبق ۽ سوال.",
        "smart": "سمجهدار مشق",
        "smart_blurb": "ٽيوٽر ڏسندو آهي ته توهان ڪيئن جواب ڏيو ٿا ۽ ايندڙ سوال توهان جي سطح مطابق چونڊيندو آهي.",
        "pick_lesson": "سبق چونڊيو", "mistakes": "غلطين جي ڪاپي",
        "bookmarks": "منهنجا نشان", "plan": "پڙهائي جو منصوبو",
        "mock": "فرضي امتحان",
    },
}

LANG_NAMES = {"en": "English", "ur": "اردو", "sd": "سنڌي"}


def get_labels(code):
    return LABELS.get(code, LABELS["en"])
