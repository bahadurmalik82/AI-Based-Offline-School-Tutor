"""Story Mode — short, original moral stories for village students.

Every story here was written for this app: simple English, one story
per class level (Class 1–5), each with a short Urdu line and a short
Sindhi line, a Listen button (browser speechSynthesis, offline) and a
3-question quiz at the end. Finishing a story quiz counts towards
progress exactly like quiz answers, and earns the "Story Reader" badge.
"""

STORIES = [
    {
        "slug": "ali-and-the-lost-goat",
        "grade": 1,
        "title": "Ali and the Lost Goat",
        "title_urdu": "علی اور گمشدہ بکری",
        "moral": "Honesty is the best habit.",
        "moral_urdu": "ایمانداری سب سے اچھی عادت ہے۔",
        "urdu_line": "علی کو کھیت میں ایک بکری ملی، اس نے مالک کو تلاش کر کے واپس کر دی۔",
        "sindhi_line": "علي کي کيت ۾ هڪ ٻڪري ملي، هن مالڪ کي ڳولي واپس ڏني.",
        "paragraphs": [
            "Ali was walking home from school. In the field he saw a small white goat. "
            "The goat was alone. It looked sad and hungry.",
            "Ali looked around. \"Whose goat is this?\" he asked. Nobody was there. "
            "Ali gave the goat some grass and water.",
            "Then Ali walked to the houses nearby. He knocked on the first door. "
            "\"Is this your goat?\" he asked. \"No,\" said the woman. He knocked on the second door. "
            "\"Is this your goat?\" \"No,\" said the man.",
            "At the third house lived old Chacha Rahim. \"My goat!\" he cried. "
            "\"I lost her this morning. Thank you, Ali. You are an honest boy.\"",
            "Chacha Rahim gave Ali a glass of fresh milk. Ali smiled. "
            "He was happy because he did the right thing.",
        ],
        "questions": [
            {
                "q": "Where did Ali find the goat?",
                "options": ["In the school", "In the field", "In the river", "In the market"],
                "correct": "B",
                "explanation": "Ali found the goat alone in the field on his way home.",
            },
            {
                "q": "What did Ali do first for the goat?",
                "options": ["He sold it", "He gave it grass and water", "He left it there", "He took it home"],
                "correct": "B",
                "explanation": "Ali gave the hungry goat grass and water before looking for its owner.",
            },
            {
                "q": "What is the moral of the story?",
                "options": ["Keep what you find", "Honesty is the best habit", "Never help old people", "Goats are scary"],
                "correct": "B",
                "explanation": "Ali returned the goat to its owner — honesty is the best habit.",
            },
        ],
    },
    {
        "slug": "sara-and-the-clean-well",
        "grade": 2,
        "title": "Sara and the Clean Well",
        "title_urdu": "سارہ اور صاف کنواں",
        "moral": "Clean water keeps everyone healthy.",
        "moral_urdu": "صاف پانی سب کو صحت مند رکھتا ہے۔",
        "urdu_line": "سارہ نے دوستوں کو کنویں کے پاس کچرا پھینکنے سے روکا اور سب نے مل کر صفائی کی۔",
        "sindhi_line": "ساره دوستن کي کوهه وٽ ڪچرو اڇلائڻ کان روڪيو ۽ سڀني گڏجي صفائي ڪئي.",
        "paragraphs": [
            "Sara's village had one big well. Everyone came to the well for water. "
            "The water was clean and sweet.",
            "One day Sara saw two boys throwing rubbish near the well. "
            "Banana skins and plastic bags lay on the ground.",
            "\"Stop!\" said Sara. \"If rubbish goes into the well, the water will become dirty. "
            "Dirty water makes people sick.\"",
            "The boys felt sorry. \"You are right,\" they said. "
            "Together they picked up all the rubbish and put it in a bin.",
            "From that day, the children of the village kept the well clean. "
            "And the water stayed sweet for everyone.",
        ],
        "questions": [
            {
                "q": "Where did everyone in the village get water?",
                "options": ["From the river", "From one big well", "From the market", "From a tap"],
                "correct": "B",
                "explanation": "The village had one big well where everyone came for water.",
            },
            {
                "q": "Why did Sara stop the boys?",
                "options": ["She was angry", "Rubbish would make the water dirty", "She wanted the rubbish", "The boys were loud"],
                "correct": "B",
                "explanation": "Rubbish near the well would dirty the water and make people sick.",
            },
            {
                "q": "What did the children do from that day?",
                "options": ["They stopped drinking water", "They kept the well clean", "They built a new well", "They moved away"],
                "correct": "B",
                "explanation": "The children kept the well clean so the water stayed sweet for everyone.",
            },
        ],
    },
    {
        "slug": "bilal-and-the-broken-bridge",
        "grade": 3,
        "title": "Bilal and the Broken Bridge",
        "title_urdu": "بلال اور ٹوٹا ہوا پل",
        "moral": "A brave and kind child helps others.",
        "moral_urdu": "بہادر اور مہربان بچہ دوسروں کی مدد کرتا ہے۔",
        "urdu_line": "بلال نے ٹوٹے ہوئے پل کے بارے میں لوگوں کو خبردار کیا اور اپنے والد کے ساتھ اسے ٹھیک کیا۔",
        "sindhi_line": "بلال ٽٽل پل بابت ماڻهن کي خبردار ڪيو ۽ پنهنجي پيءُ سان گڏ ان کي ٺيڪ ڪيو.",
        "paragraphs": [
            "Bilal was going to school on his bicycle. He had to cross the small wooden bridge over the canal.",
            "On the bridge, Bilal stopped. One plank was broken. There was a big hole in the middle. "
            "A person could fall into the water!",
            "Bilal did not cross the bridge. He stood at the start and called out to everyone, "
            "\"Stop! The bridge is broken! Go the long way round!\"",
            "Then Bilal rode home fast and told his father. His father came with wood, nails and a hammer. "
            "Together they fixed the broken plank.",
            "The next morning, everyone crossed the bridge safely. The villagers said, "
            "\"Thank you, Bilal. You are brave and kind.\"",
        ],
        "questions": [
            {
                "q": "What was wrong with the bridge?",
                "options": ["It was too long", "One plank was broken", "It was painted red", "It was new"],
                "correct": "B",
                "explanation": "One plank was broken and there was a big hole in the middle of the bridge.",
            },
            {
                "q": "What did Bilal do first?",
                "options": ["He crossed the bridge fast", "He warned people to stop", "He went back to sleep", "He threw stones"],
                "correct": "B",
                "explanation": "Bilal stood at the start of the bridge and warned everyone not to cross.",
            },
            {
                "q": "How was the bridge fixed?",
                "options": ["Bilal fixed it alone", "His father brought wood, nails and a hammer", "The villagers bought a new bridge", "Nobody fixed it"],
                "correct": "B",
                "explanation": "Bilal's father came with wood, nails and a hammer, and together they fixed the plank.",
            },
        ],
    },
    {
        "slug": "meena-and-the-little-seed",
        "grade": 4,
        "title": "Meena and the Little Seed",
        "title_urdu": "مینا اور چھوٹا بیج",
        "moral": "Patience and hard work grow into something big.",
        "moral_urdu": "صبر اور محنت سے چھوٹی چیز بڑی بن جاتی ہے۔",
        "urdu_line": "مینا نے آم کا بیج بویا، ہر روز پانی دیا، اور سالوں بعد درخت سے آم ملے جو اس نے سب کے ساتھ بانٹے۔",
        "sindhi_line": "مينا انب جو ٻج پوکيو، هر روز پاڻي ڏنو، ۽ سالن کان پوءِ وڻ مان انب مليا جيڪي هن سڀني سان ونڊيا.",
        "paragraphs": [
            "One summer day, Meena ate a sweet mango. She held the seed in her hand. "
            "\"Can I grow a tree from this?\" she asked her mother. \"Yes,\" said her mother, "
            "\"if you are patient and care for it every day.\"",
            "Meena dug a small hole near her house and put the seed in the soil. "
            "She watered it every morning before school.",
            "For many days nothing happened. Meena's brother laughed. \"Your seed is sleeping forever!\" "
            "But Meena did not give up. She kept watering it.",
            "Then one morning a tiny green shoot came out of the soil. Meena jumped with joy. "
            "Week by week, the shoot grew taller. Year by year, it became a tree.",
            "Five years later, the tree gave its first mangoes. Meena shared them with her whole street. "
            "Everyone said, \"Meena, your patience grew this tree.\"",
        ],
        "questions": [
            {
                "q": "What did Meena plant?",
                "options": ["A flower", "A mango seed", "A potato", "A rose bush"],
                "correct": "B",
                "explanation": "Meena planted the seed of the sweet mango she had eaten.",
            },
            {
                "q": "Why did Meena's brother laugh?",
                "options": ["Meena fell down", "Nothing grew for many days", "The tree was too big", "Meena forgot to water it"],
                "correct": "B",
                "explanation": "For many days nothing happened, so her brother laughed — but Meena kept watering it.",
            },
            {
                "q": "What is the moral of the story?",
                "options": ["Trees grow in one day", "Patience and hard work grow into something big", "Never plant seeds", "Mangoes are only for rich people"],
                "correct": "B",
                "explanation": "Meena watered the seed every day for years — patience and hard work grew a tree.",
            },
        ],
    },
    {
        "slug": "ayesha-and-the-village-library",
        "grade": 5,
        "title": "Ayesha and the Village Library",
        "title_urdu": "عائشہ اور گاؤں کی لائبریری",
        "moral": "Sharing knowledge helps everyone learn.",
        "moral_urdu": "علم بانٹنے سے سب سیکھتے ہیں۔",
        "urdu_line": "عائشہ نے اپنی پرانی کتابیں ایک لکڑی کے ڈبے میں رکھیں، بچوں نے ادھار لیں اور واپس کیں، اور ڈبہ ایک چھوٹی لائبریری بن گیا۔",
        "sindhi_line": "عائشه پنهنجا پراڻا ڪتاب هڪ ڪاٺ جي دٻي ۾ رکيا، ٻارن اڌارا ورتا ۽ واپس ڪيا، ۽ دٻو هڪ ننڍڙي لائبريري بڻجي ويو.",
        "paragraphs": [
            "Ayesha loved books. She had ten old books at home — story books, a maths book and an English book. "
            "She had read them all many times.",
            "One day Ayesha had an idea. She put her books in a wooden box and placed the box outside her house. "
            "She wrote on a piece of paper: \"Take a book. Read it. Bring it back.\"",
            "At first only two children came. Then five. Then twenty. Children borrowed books, read them, "
            "and brought them back — and some brought their own old books to add to the box.",
            "Soon the box was too small. Ayesha's father built a shelf. The teacher gave some school books. "
            "The wooden box became a small library for the whole village.",
            "Now, every evening, children sit under the big tree and read. Ayesha smiles and says, "
            "\"A book you share teaches two children — the one who reads it, and the one who gave it.\"",
        ],
        "questions": [
            {
                "q": "What did Ayesha put in the wooden box?",
                "options": ["Her toys", "Her old books", "Her clothes", "Her shoes"],
                "correct": "B",
                "explanation": "Ayesha put her ten old books in a wooden box outside her house.",
            },
            {
                "q": "What did the paper on the box say?",
                "options": ["Do not touch", "Take a book. Read it. Bring it back.", "Books for sale", "Keep out"],
                "correct": "B",
                "explanation": "The paper said: \"Take a book. Read it. Bring it back.\"",
            },
            {
                "q": "What happened in the end?",
                "options": ["The box stayed empty", "The box became a small library for the whole village", "Ayesha took the books back", "The books were thrown away"],
                "correct": "B",
                "explanation": "Children added their own books, a shelf was built, and the box became a village library.",
            },
        ],
    },
]

BY_SLUG = {s["slug"]: s for s in STORIES}


def get_story(slug):
    """Return one story dict, or None for an unknown slug."""
    return BY_SLUG.get(slug)
