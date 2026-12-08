"""Extra curriculum: Classes 1-5, 9 subjects (36 new lessons, 144 questions).

Combined with the 9 original lessons in seed.py this makes 45 lessons
(9 subjects x 5 classes) and 180 questions. Questions are keyed by lesson
title so seeding never depends on list positions. Difficulty is capped
at 3: class 1 -> 1, class 2 -> 2, classes 3-5 -> 3.
"""
# subject, level, title, second-language title, body
NEW_LESSONS = [
    ("Maths", 4, "Long Multiplication & Division", "لمبی ضرب اور تقسیم",
     "Long multiplication helps with big numbers. 23 x 4 means 20 x 4 plus 3 x 4. "
     "20 x 4 = 80 and 3 x 4 = 12, so 23 x 4 = 92.\n\n"
     "Long division shares big numbers. 96 shared by 4 friends: 9 tens shared by 4 gives 2 tens each, "
     "then 16 ones shared by 4 gives 4 each. Each friend gets 24.\n\n"
     "Urdu: بڑے نمبروں کے لیے ضرب اور تقسیم کو چھوٹے حصوں میں توڑیں۔"),
    ("Maths", 5, "Decimals & Percentages", "اعشاریہ اور فیصد",
     "A decimal is a number with a point. 2.5 is two whole ones and five tenths. "
     "Money uses decimals: Rs. 10.50 is ten rupees and fifty paisas.\n\n"
     "A percentage is a part of 100. 50% means 50 out of 100, which is half. "
     "25% is a quarter. If 50% of 20 students are girls, that is 10 girls.\n\n"
     "Urdu: فیصد کا مطلب ہے 100 میں سے حصہ۔ 50 فیصد آدھا ہوتا ہے۔"),
    ("English", 4, "Paragraphs & Commas", "پیراگراف اور کوما",
     "A paragraph is a group of sentences about one idea. Start a new paragraph when the idea changes. "
     "A good paragraph has 4 or 5 sentences.\n\n"
     "A comma (,) gives a short pause in a sentence. Use it to list things: 'I bought apples, bananas and mangoes.' "
     "Do not put a comma before 'and' in a short list.\n\n"
     "Urdu: پیراگراف ایک خیال کے جملوں کا گروپ ہے۔ کوما چھوٹا وقفہ دیتا ہے۔"),
    ("English", 5, "Essays & Direct Speech", "مضمون اور براہ راست کلام",
     "An essay has three parts: an introduction, a middle, and a conclusion. "
     "The introduction says what the essay is about. The middle gives the details. The conclusion ends it well.\n\n"
     "Direct speech shows the exact words someone said, inside inverted commas. "
     "Example: Ali said, \"I will come tomorrow.\" The first word inside the speech starts with a capital letter.\n\n"
     "Urdu: مضمون میں تعارف، درمیانی حصہ اور اختتام ہوتا ہے۔ براہ راست کلام واوین میں لکھا جاتا ہے۔"),
    ("Science", 4, "Plants & Food Chains", "پودے اور غذائی زنجیر",
     "Plants make their own food from sunlight, water and air. This is called photosynthesis. "
     "Green leaves catch the sunlight.\n\n"
     "A food chain shows who eats whom. Grass is eaten by a goat. The goat is eaten by a lion. "
     "If one part of the chain disappears, the whole chain is hurt.\n\n"
     "Urdu: پودے سورج کی روشنی سے اپنا کھانا بناتے ہیں۔ غذائی زنجیر بتاتی ہے کون کسے کھاتا ہے۔"),
    ("Science", 5, "The Human Body & Health", "انسانی جسم اور صحت",
     "Our body has systems that work together. The heart pumps blood. The lungs help us breathe. "
     "Bones hold the body up and protect it.\n\n"
     "Good health needs clean water, good food, sleep and exercise. Wash your hands before eating. "
     "Germs are tiny living things that can make us sick — soap and water wash them away.\n\n"
     "Urdu: دل خون پمپ کرتا ہے، پھیپھڑے سانس لینے میں مدد کرتے ہیں۔ صفائی صحت کی کنجی ہے۔"),
    ("Urdu", 1, "Urdu Alphabet — Alif to Bay", "اردو حروف — الف سے بے",
     "Urdu has 39 letters. The first letters are Alif (ا), Bay (ب), Pay (پ), Tay (ت) and Tay (ٹ). "
     "Each letter has its own shape and sound.\n\n"
     "Some letters join together to make words, and some do not join to the next letter. "
     "Alif (ا), Daal (د) and Ray (ر) never join to the letter after them.\n\n"
     "Urdu: اردو کے 39 حروف ہیں۔ الف، بے، پے، تے اردو کے پہلے حروف ہیں۔"),
    ("Urdu", 2, "Simple Urdu Words", "آسان اردو الفاظ",
     "Small Urdu words are made by joining letters. 'Ab' (اب) means now. 'Sab' (سب) means all. "
     "'Ghar' (گھر) means home. Read them slowly, letter by letter.\n\n"
     "Many words name things around us: 'kitaab' (کتاب) is a book, 'paani' (پانی) is water, "
     "'roti' (روٹی) is bread. Learn five new words every day.\n\n"
     "Urdu: چھوٹے الفاظ حروف جوڑ کر بنتے ہیں۔ روزانہ پانچ نئے الفاظ سیکھیں۔"),
    ("Urdu", 3, "Urdu Sentences", "اردو جملے",
     "A sentence in Urdu tells a full idea. 'Ali school gaya.' (علی اسکول گیا) means Ali went to school. "
     "Urdu sentences usually end with the verb, the doing word.\n\n"
     "A sentence ends with a full stop (۔). A question ends with a question mark (؟). "
     "Example: 'Tum kahan ja rahe ho?' (تم کہاں جا رہے ہو؟) means Where are you going?\n\n"
     "Urdu: اردو جملہ مکمل بات بتاتا ہے اور اکثر فعل پر ختم ہوتا ہے۔"),
    ("Urdu", 4, "Reading Urdu Stories", "اردو کہانیاں پڑھنا",
     "Stories teach us lessons. In a story, look for the characters (who), the place (where) and what happened. "
     "Ask yourself: what did the character learn?\n\n"
     "Read a little Urdu every day. First read slowly and clearly. Then read the same story again, a little faster. "
     "Reading again and again makes reading easy.\n\n"
     "Urdu: کہانیاں ہمیں سبق سکھاتی ہیں۔ روزانہ تھوڑی اردو پڑھیں۔"),
    ("Urdu", 5, "Urdu Grammar — Ism and Fail", "اردو گرامر — اسم اور فعل",
     "An Ism (اسم) is the name of a person, place or thing. 'Ali', 'Lahore' and 'kitaab' are all Ism. "
     "A Fail (فعل) is a doing word. 'Khaana' (کھانا), 'jaana' (جانا) and 'parhna' (پڑھنا) are Fail.\n\n"
     "A Sifat (صفت) describes a thing: 'bara' (بڑا) means big, 'chhota' (چھوٹا) means small. "
     "Use Sifat to make your sentences more interesting: 'bara ghar' (بڑا گھر) is a big house.\n\n"
     "Urdu: اسم نام ہے، فعل کام ہے، صفت چیز کی خوبی بتاتی ہے۔"),
]

NEW_LESSONS += [
    ("Sindhi", 1, "Sindhi Alphabet", "سنڌي اکر",
     "Sindhi has 52 letters. The first letters are Alif (الف), Bay (ب), Pay (پ) and Tay (ت). "
     "Sindhi is written from right to left, like Urdu.\n\n"
     "Each Sindhi letter has a sound. Say the letters out loud every day. "
     "Point at things and say their first letter.\n\n"
     "Sindhi: سنڌيءَ ۾ 52 اکر آهن. الف، ب، پ، ت پهرين اکر آهن."),
    ("Sindhi", 2, "Sindhi Words & Numbers", "سنڌي لفظ ۽ انگ",
     "Small Sindhi words are made by joining letters. 'Ghar' (گهر) means home. "
     "'Paani' (پاڻي) means water. 'Kitaab' (ڪتاب) means book.\n\n"
     "Sindhi numbers: 1 is hik (هڪ), 2 is ba (ٻه), 3 is tay (ٽي), 4 is chaar (چار), 5 is panj (پنج). "
     "Count things at home in Sindhi every day.\n\n"
     "Sindhi: ننڍا لفظ اکر ملائي ٺهندا آهن. سنڌيءَ ۾ ڳڻپ سکو."),
    ("Sindhi", 3, "Sindhi Sentences", "سنڌي جملا",
     "A Sindhi sentence tells a full idea. 'Ali school wayo.' (علي اسڪول ويو) means Ali went to school. "
     "Like Urdu, Sindhi sentences usually end with the verb.\n\n"
     "A sentence ends with a full stop (۔). A question ends with a question mark (؟). "
     "Example: 'Toon kithay tho wanjain?' (تون ڪٿي ٿو وڃين؟) means Where are you going?\n\n"
     "Sindhi: سنڌي جملو مڪمل ڳالهه ٻڌائيندو آهي ۽ اڪثر فعل تي ختم ٿيندو آهي."),
    ("Sindhi", 4, "Sindhi Reading", "سنڌي پڙهڻ",
     "Sindh is our home. Its big river is the Indus (سنڌو درياهه). Its big cities are Karachi, Hyderabad and Sukkur. "
     "Sindhi stories and songs tell us about our land and our people.\n\n"
     "Read a little Sindhi every day. Read slowly first, then read the same page again a little faster. "
     "Reading again and again makes reading easy and fun.\n\n"
     "Sindhi: سنڌ اسان جو گهر آهي. روزانو ٿوري سنڌي پڙهو."),
    ("Sindhi", 5, "Sindhi Grammar & Writing", "سنڌي گرامر ۽ لکڻ",
     "In Sindhi grammar, an Ism (اسم) is the name of a person, place or thing. "
     "A Fail (فعل) is a doing word, like 'khaain' (کائڻ, to eat) and 'wanjan' (وڃڻ, to go).\n\n"
     "When you write, start with a capital idea: one main idea in each paragraph. "
     "Check your writing at the end: full stops, spelling, and clear words.\n\n"
     "Sindhi: اسم نالو آهي، فعل ڪم آهي. لکڻ کان پوءِ پنهنجي لکڻي چيڪ ڪريو."),
    ("Islamiat", 1, "The Five Pillars of Islam", "اسلام کے پانچ ارکان",
     "Islam has five pillars. They are: Shahadah (faith), Salah (prayer), Zakat (charity), Sawm (fasting) and Hajj (pilgrimage).\n\n"
     "Shahadah means believing there is no god but Allah and Muhammad (peace be upon him) is His Messenger. "
     "The five pillars hold up our faith like pillars hold up a house.\n\n"
     "Urdu: اسلام کے پانچ ارکان ہیں: شہادت، نماز، زکوٰۃ، روزہ اور حج۔"),
    ("Islamiat", 2, "Wudu & Salah", "وضو اور نماز",
     "Before Salah we do Wudu: wash the hands, rinse the mouth, wash the nose, wash the face, "
     "wash the arms to the elbows, wipe the head, and wash the feet. Wudu makes us clean for prayer.\n\n"
     "Muslims pray five times a day: Fajr, Zuhr, Asr, Maghrib and Isha. Salah keeps us close to Allah. "
     "We pray facing the Qibla, towards the Kaaba in Makkah.\n\n"
     "Urdu: نماز سے پہلے وضو کرتے ہیں۔ مسلمان دن میں پانچ بار نماز پڑھتے ہیں۔"),
    ("Islamiat", 3, "Good Manners — Akhlaq", "اچھے اخلاق",
     "Good manners (Akhlaq) mean being kind, honest and respectful. The Prophet Muhammad (peace be upon him) "
     "was known for his beautiful manners before he was known as a Prophet.\n\n"
     "Say 'Assalam-o-Alaikum' when you meet someone. Speak the truth. Help your parents and elders. "
     "Share with your friends and forgive people who say sorry.\n\n"
     "Urdu: اچھے اخلاق کا مطلب ہے مہربان، سچا اور احترام کرنے والا ہونا۔"),
    ("Islamiat", 4, "Prophets & Their Stories", "انبیاء اور ان کی کہانیاں",
     "Allah sent many Prophets to guide people. Prophet Adam (peace be upon him) was the first human and the first Prophet. "
     "Prophet Nuh (peace be upon him) built a big ark. Prophet Ibrahim (peace be upon him) built the Kaaba with his son Ismail.\n\n"
     "Prophet Musa (peace be upon him) was given the Torah. Prophet Isa (peace be upon him) was given the Injeel. "
     "Prophet Muhammad (peace be upon him), the last Prophet, was given the Holy Quran.\n\n"
     "Urdu: اللہ نے بہت سے انبیاء بھیجے۔ حضرت محمد ﷺ آخری نبی ہیں۔"),
    ("Islamiat", 5, "Quran, Zakat & Hajj", "قرآن، زکوٰۃ اور حج",
     "The Holy Quran is the book of Allah, revealed to Prophet Muhammad (peace be upon him). "
     "Its first Surah is Al-Fatiha. We read the Quran with respect and follow its guidance.\n\n"
     "Zakat is giving a small part of our wealth to poor people every year. It cleans our wealth and helps others. "
     "Hajj is the journey to Makkah that Muslims make once in their life if they are able.\n\n"
     "Urdu: قرآن اللہ کی کتاب ہے۔ زکوٰۃ غریبوں کی مدد ہے اور حج مکہ کا سفر ہے۔"),
    ("Social Studies", 1, "My Family & School", "میرا خاندان اور اسکول",
     "A family is the people we live with: parents, brothers, sisters and grandparents. "
     "Family members love and help each other.\n\n"
     "At school we learn, play and make friends. Our teacher helps us learn. "
     "We follow school rules: be on time, listen, and keep our classroom clean.\n\n"
     "Urdu: خاندان وہ لوگ ہیں جن کے ساتھ ہم رہتے ہیں۔ اسکول میں ہم سیکھتے ہیں۔"),
    ("Social Studies", 2, "My Village & Town", "میرا گاؤں اور شہر",
     "A village is a small place where people live close to farms. A town is bigger, with shops, schools and a hospital. "
     "A city is the biggest, with many people and tall buildings.\n\n"
     "In our area people grow wheat, rice and cotton. The market is where people buy and sell things. "
     "We must keep our village and town clean.\n\n"
     "Urdu: گاؤں چھوٹا ہوتا ہے، شہر بڑا ہوتا ہے۔ بازار میں لوگ چیزیں خریدتے اور بیچتے ہیں۔"),
    ("Social Studies", 3, "Pakistan — Our Country", "پاکستان — ہمارا ملک",
     "Pakistan is our country. Its capital is Islamabad. Its biggest city is Karachi. "
     "Pakistan has four provinces: Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan.\n\n"
     "Our national language is Urdu. The national flag is green and white. The crescent and star stand for progress and light. "
     "Pakistan was founded on 14 August 1947. Quaid-e-Azam Muhammad Ali Jinnah was its founder.\n\n"
     "Urdu: پاکستان ہمارا ملک ہے۔ اس کا دارالحکومت اسلام آباد ہے۔"),
    ("Social Studies", 4, "Maps & Weather", "نقشے اور موسم",
     "A map is a drawing of a place seen from above. Maps show roads, rivers, towns and seas. "
     "The four directions are North, South, East and West. The Sun rises in the East and sets in the West.\n\n"
     "Weather changes every day. In summer it is hot. In winter it is cold. "
     "Rain helps crops grow. We dress for the weather and drink water in the heat.\n\n"
     "Urdu: نقشہ جگہ کی تصویر ہوتا ہے۔ سورج مشرق سے نکلتا ہے اور مغرب میں ڈوبتا ہے۔"),
    ("Social Studies", 5, "Citizens & Government", "شہری اور حکومت",
     "A citizen is a person who belongs to a country. Good citizens follow the law, pay taxes, vote when they are old enough, "
     "and help keep their area clean and safe.\n\n"
     "The government runs the country. It builds schools, hospitals and roads. "
     "Pakistan is a democracy: people choose their leaders by voting.\n\n"
     "Urdu: اچھا شہری قانون مانتا ہے اور اپنے علاقے کی مدد کرتا ہے۔"),
]

NEW_LESSONS += [
    ("Computer", 1, "What Is a Computer?", "کمپیوٹر کیا ہے؟",
     "A computer is a machine that helps us work, learn and play. It follows instructions to do tasks quickly. "
     "A laptop, a tablet and a desktop are all computers.\n\n"
     "A computer has parts: the screen shows us things, the keyboard types words, the mouse points and clicks. "
     "Inside, the computer thinks with its processor and remembers with its memory.\n\n"
     "Urdu: کمپیوٹر ایک مشین ہے جو ہمارے کام میں مدد کرتی ہے۔"),
    ("Computer", 2, "Keyboard & Mouse", "کی بورڈ اور ماؤس",
     "The keyboard has letter keys, number keys and the spacebar. The spacebar makes a space between words. "
     "The Enter key moves to a new line. The Backspace key deletes the letter before.\n\n"
     "The mouse moves the arrow on the screen. A single click selects something. A double-click opens it. "
     "Keep your hands relaxed and sit up straight when you use a computer.\n\n"
     "Urdu: کی بورڈ سے لکھتے ہیں اور ماؤس سے چیزوں کو منتخب کرتے ہیں۔"),
    ("Computer", 3, "Using a Computer Safely", "کمپیوٹر کا محفوظ استعمال",
     "Keep your password secret — never tell it to anyone, not even a friend. "
     "A good password has letters and numbers and is hard to guess.\n\n"
     "Do not click on strange messages or pop-ups. Tell a teacher or parent if something on the screen scares you. "
     "Take breaks: look away from the screen every 20 minutes and rest your eyes.\n\n"
     "Urdu: اپنا پاس ورڈ کسی کو نہ بتائیں۔ عجیب پیغامات پر کلک نہ کریں۔"),
    ("Computer", 4, "Files & Folders", "فائلز اور فولڈرز",
     "A file is one thing saved on a computer: a story, a picture or a song. "
     "A folder is like a box that holds files together. Folders keep things tidy.\n\n"
     "Give files clear names so you can find them again, like 'my-story.txt'. "
     "Save your work often, and keep a copy of important work in a second place.\n\n"
     "Urdu: فائل ایک چیز ہوتی ہے، فولڈر فائلوں کو رکھنے والا ڈبہ ہوتا ہے۔"),
    ("Computer", 5, "Internet Basics", "انٹرنیٹ کی بنیادی باتیں",
     "The internet connects computers around the world. It lets us read, watch and learn from far away. "
     "A website is a page on the internet. A browser is the program that opens websites.\n\n"
     "Not everything on the internet is true. Check with a teacher or a book before you believe something. "
     "Never share your name, address or photos with strangers online.\n\n"
     "Urdu: انٹرنیٹ دنیا بھر کے کمپیوٹروں کو جوڑتا ہے۔ اجنبیوں سے اپنی معلومات شیئر نہ کریں۔"),
    ("Life Skills", 1, "Clean Hands & Hygiene", "صاف ہاتھ اور صفائی",
     "Washing hands keeps germs away. Wash your hands with soap and water before eating and after using the toilet. "
     "Rub the soap for 20 seconds — about as long as singing 'Happy Birthday' twice.\n\n"
     "Brush your teeth twice a day. Keep your nails short and clean. Wear clean clothes. "
     "Clean habits keep you healthy and stop sickness spreading.\n\n"
     "Urdu: کھانے سے پہلے اور بیت الخلا کے بعد صابن سے ہاتھ دھوئیں۔"),
    ("Life Skills", 2, "Healthy Food & Exercise", "صحت بخش کھانا اور ورزش",
     "Healthy food helps us grow and learn. Eat roti, rice, daal, vegetables, fruit, milk and eggs. "
     "Too many sweets and fizzy drinks make teeth weak and bodies tired.\n\n"
     "Exercise makes the heart and body strong. Play, run, skip or walk every day. "
     "Sleep 9 to 10 hours a night so your body and mind can rest and grow.\n\n"
     "Urdu: صحت بخش کھانا کھائیں، روزانہ کھیلیں اور پوری نیند لیں۔"),
    ("Life Skills", 3, "Road Safety", "سڑک کی حفاظت",
     "Roads are for vehicles and footpaths are for people. Always walk on the footpath. "
     "Look right, then left, then right again before crossing a road.\n\n"
     "Cross at a zebra crossing when there is one. Never run across a road. "
     "Hold a small child's hand when you cross. Wear bright clothes at night so drivers can see you.\n\n"
     "Urdu: سڑک پار کرنے سے پہلے دائیں، پھر بائیں دیکھیں۔"),
    ("Life Skills", 4, "Money & Saving", "پیسہ اور بچت",
     "Money is used to buy things we need. We earn money by working. "
     "A budget is a plan: first spend on what you need, then save what is left.\n\n"
     "Saving means keeping some money for later. Even 10 rupees a week adds up. "
     "Keep saved money in a safe place, like a money box or a bank. Do not waste money on things you do not need.\n\n"
     "Urdu: بچت کا مطلب ہے کچھ پیسے بعد کے لیے رکھنا۔"),
    ("Life Skills", 5, "Helping Others & Teamwork", "دوسروں کی مدد اور ٹیم ورک",
     "Helping others makes a community strong. Help your parents at home, help a friend who is stuck, "
     "and share what you have with someone who has less.\n\n"
     "Teamwork means working together towards one goal. Listen to your team, share the work fairly, "
     "and celebrate together when the job is done. A good team is stronger than one person alone.\n\n"
     "Urdu: دوسروں کی مدد کریں اور ٹیم میں مل کر کام کریں۔"),
]

# title -> list of (difficulty, question, [A, B, C, D], correct, explanation)
NEW_QUESTIONS = {
    "Long Multiplication & Division": [
        (3, "What is 23 x 4?", ["84", "92", "88", "96"], "B", "20 x 4 = 80 and 3 x 4 = 12, so 80 + 12 = 92."),
        (3, "What is 96 ÷ 4?", ["22", "23", "24", "26"], "C", "96 ÷ 4 = 24, because 4 x 24 = 96."),
        (3, "What is 15 x 3?", ["35", "40", "45", "50"], "C", "15 x 3 = 45. That is 10 x 3 + 5 x 3 = 30 + 15."),
        (3, "100 sweets are shared by 5 friends. Each gets?", ["15", "20", "25", "10"], "B", "100 ÷ 5 = 20 sweets each."),
    ],
    "Decimals & Percentages": [
        (3, "What does 50% mean?", ["50 out of 100", "50 out of 10", "5 out of 100", "Half of 10"], "A", "50% means 50 out of every 100 — that is half."),
        (3, "What is 25% of 20?", ["4", "5", "6", "10"], "B", "25% is a quarter, and a quarter of 20 is 5."),
        (3, "Which is the biggest?", ["0.9", "0.5", "0.25", "0.1"], "A", "0.9 is nine tenths — bigger than 0.5, 0.25 or 0.1."),
        (3, "Rs. 10.50 means?", ["10 rupees and 5 paisas", "10 rupees and 50 paisas", "105 rupees", "1 rupee and 50 paisas"], "B", "The .50 after the point means fifty paisas."),
    ],
    "Paragraphs & Commas": [
        (3, "When do you start a new paragraph?", ["When the idea changes", "After every word", "Never", "After every letter"], "A", "A new idea gets a new paragraph."),
        (3, "Choose the sentence with the comma in the right place.", ["I bought apples bananas, and mangoes.", "I bought apples, bananas and mangoes.", "I, bought apples bananas and mangoes.", "I bought, apples bananas and mangoes."], "B", "Commas separate items in a list."),
        (3, "A paragraph is…", ["one word", "a group of sentences about one idea", "a full book", "a question"], "B", "A paragraph groups sentences about one idea."),
        (3, "What does a comma (,) do?", ["Ends a sentence", "Gives a short pause", "Starts a new page", "Makes a word big"], "B", "A comma gives a short pause inside a sentence."),
    ],
    "Essays & Direct Speech": [
        (3, "What are the three parts of an essay?", ["Start, stop, end", "Introduction, middle, conclusion", "Title, picture, name", "First, second, third"], "B", "An essay has an introduction, a middle and a conclusion."),
        (3, "Choose the correct direct speech.", ["Ali said I will come tomorrow.", "Ali said, \"I will come tomorrow.\"", "Ali said I will come tomorrow", "ali said, i will come tomorrow."], "B", "Exact words go inside inverted commas, with a comma before them."),
        (3, "The conclusion of an essay should…", ["start a new topic", "end the essay well", "list the alphabet", "ask 10 questions"], "B", "The conclusion ends the essay well."),
        (3, "In direct speech, the first word inside the inverted commas starts with…", ["a small letter", "a capital letter", "a number", "a comma"], "B", "The first word of spoken words starts with a capital letter."),
    ],
    "Plants & Food Chains": [
        (3, "What do plants use to make food?", ["Sunlight, water and air", "Meat and milk", "Plastic and metal", "Darkness only"], "A", "Plants make food from sunlight, water and air — photosynthesis."),
        (3, "In the chain grass → goat → lion, what eats the grass?", ["Lion", "Goat", "Grass", "Sun"], "B", "The goat eats the grass."),
        (3, "What catches the sunlight in a plant?", ["Roots", "Green leaves", "Flowers", "Seeds"], "B", "Green leaves catch the sunlight."),
        (3, "If grass disappears, what happens to the goats?", ["They have more food", "They have less food", "They fly away", "Nothing"], "B", "Without grass the goats have less food — the chain is hurt."),
    ],
    "The Human Body & Health": [
        (3, "What does the heart do?", ["Helps us see", "Pumps blood", "Helps us hear", "Makes food"], "B", "The heart pumps blood around the body."),
        (3, "What helps us breathe?", ["Bones", "Lungs", "Stomach", "Skin"], "B", "The lungs help us breathe air in and out."),
        (3, "Which habit keeps germs away?", ["Washing hands with soap", "Never washing", "Sharing a towel", "Eating with dirty hands"], "A", "Soap and water wash germs away."),
        (3, "What do bones do?", ["Pump blood", "Hold the body up", "Help us breathe", "Make us sleep"], "B", "Bones hold the body up and protect it."),
    ],
}

NEW_QUESTIONS.update({
    "Urdu Alphabet — Alif to Bay": [
        (1, "Which is the first letter of the Urdu alphabet?", ["ب", "الف (ا)", "پ", "ت"], "B", "Alif (ا) is the first letter of the Urdu alphabet."),
        (1, "How many letters are in the Urdu alphabet?", ["26", "39", "52", "28"], "B", "Urdu has 39 letters."),
        (1, "Which letter never joins to the letter after it?", ["ب", "الف (ا)", "پ", "ت"], "B", "Alif (ا) never joins to the next letter."),
        (1, "Urdu is written from which side?", ["Left to right", "Right to left", "Top to bottom", "Bottom to top"], "B", "Urdu is written from right to left."),
    ],
    "Simple Urdu Words": [
        (2, "What does 'ghar' (گھر) mean?", ["Book", "Home", "Water", "School"], "B", "'Ghar' means home."),
        (2, "What does 'paani' (پانی) mean?", ["Bread", "Book", "Water", "Home"], "C", "'Paani' means water."),
        (2, "What does 'kitaab' (کتاب) mean?", ["Book", "Pen", "Bag", "Chair"], "A", "'Kitaab' means book."),
        (2, "How are small Urdu words made?", ["By joining letters", "By breaking letters", "By drawing pictures", "By singing"], "A", "Words are made by joining letters together."),
    ],
    "Urdu Sentences": [
        (3, "Urdu sentences usually end with…", ["the verb", "the name", "a picture", "a number"], "A", "Urdu sentences usually end with the verb, the doing word."),
        (3, "What does 'Ali school gaya' (علی اسکول گیا) mean?", ["Ali is at home", "Ali went to school", "Ali eats food", "Ali sleeps"], "B", "It means Ali went to school."),
        (3, "A Urdu question ends with…", ["a full stop (۔)", "a question mark (؟)", "a comma", "nothing"], "B", "Questions end with a question mark (؟)."),
        (3, "Which is a full Urdu sentence?", ["علی", "علی اسکول گیا۔", "اسکول", "گیا"], "B", "'Ali school gaya.' is a full sentence with a full stop."),
    ],
    "Reading Urdu Stories": [
        (3, "In a story, the characters are…", ["the places", "the people in the story", "the pictures", "the title"], "B", "Characters are the people (who) in the story."),
        (3, "What should you ask after reading a story?", ["What did the character learn?", "How many pages are left?", "What colour is the book?", "Who wrote the alphabet?"], "A", "Ask what the character learned — stories teach lessons."),
        (3, "How should you read a new story first?", ["Very fast", "Slowly and clearly", "Without looking", "Backwards"], "B", "Read slowly and clearly first, then read it again faster."),
        (3, "Reading the same story again helps because…", ["it wastes time", "it makes reading easy", "it changes the story", "it makes you sleepy"], "B", "Reading again and again makes reading easy."),
    ],
    "Urdu Grammar — Ism and Fail": [
        (3, "Which one is an Ism (اسم)?", ["کھانا", "علی", "جانا", "پڑھنا"], "B", "'Ali' is a name, so it is an Ism."),
        (3, "Which one is a Fail (فعل)?", ["کتاب", "لاہور", "کھانا", "گھر"], "C", "'Khaana' (to eat) is a doing word, so it is a Fail."),
        (3, "What does a Sifat (صفت) do?", ["Names a person", "Describes a thing", "Shows an action", "Ends a sentence"], "B", "A Sifat describes a thing, like 'bara' (big)."),
        (3, "What does 'bara ghar' (بڑا گھر) mean?", ["Small house", "Big house", "New house", "Old house"], "B", "'Bara' means big, so it is a big house."),
    ],
    "Sindhi Alphabet": [
        (1, "How many letters are in the Sindhi alphabet?", ["26", "39", "52", "40"], "C", "Sindhi has 52 letters."),
        (1, "Which is the first letter of the Sindhi alphabet?", ["ب", "الف", "پ", "ت"], "B", "Alif (الف) is the first letter."),
        (1, "Sindhi is written from which side?", ["Left to right", "Right to left", "Top to bottom", "Bottom to top"], "B", "Sindhi is written from right to left, like Urdu."),
        (1, "What should you do with Sindhi letters every day?", ["Say them out loud", "Hide them", "Forget them", "Draw them only"], "A", "Say the letters out loud every day to learn them."),
    ],
    "Sindhi Words & Numbers": [
        (2, "What does 'ghar' (گهر) mean in Sindhi?", ["Water", "Home", "Book", "School"], "B", "'Ghar' means home."),
        (2, "What is the Sindhi number 1?", ["ٻه", "ٽي", "هڪ", "چار"], "C", "1 is hik (هڪ)."),
        (2, "What is the Sindhi number 5?", ["پنج", "ٽي", "ٻه", "هڪ"], "A", "5 is panj (پنج)."),
        (2, "What does 'paani' (پاڻي) mean?", ["Book", "Home", "Water", "Food"], "C", "'Paani' means water."),
    ],
    "Sindhi Sentences": [
        (3, "What does 'Ali school wayo' (علي اسڪول ويو) mean?", ["Ali went to school", "Ali is at home", "Ali eats food", "Ali sleeps"], "A", "It means Ali went to school."),
        (3, "Sindhi sentences usually end with…", ["the verb", "the name", "a picture", "a number"], "A", "Sindhi sentences usually end with the verb."),
        (3, "A Sindhi question ends with…", ["a full stop", "a question mark (؟)", "a comma", "nothing"], "B", "Questions end with a question mark (؟)."),
        (3, "Which is a full Sindhi sentence?", ["علي", "علي اسڪول ويو۔", "اسڪول", "ويو"], "B", "'Ali school wayo.' is a full sentence."),
    ],
    "Sindhi Reading": [
        (3, "What is the big river of Sindh?", ["Ravi", "Indus (سنڌو درياهه)", "Chenab", "Jhelum"], "B", "The Indus is the big river of Sindh."),
        (3, "Which of these is a city of Sindh?", ["Lahore", "Sukkur", "Peshawar", "Quetta"], "B", "Sukkur is a big city of Sindh."),
        (3, "What do Sindhi stories tell us about?", ["Our land and our people", "Other planets", "The deep sea", "Outer space"], "A", "Sindhi stories tell us about our land and our people."),
        (3, "How should you read a new Sindhi page first?", ["Very fast", "Slowly first, then faster", "Without looking", "Backwards"], "B", "Read slowly first, then read it again a little faster."),
    ],
    "Sindhi Grammar & Writing": [
        (3, "In Sindhi, what is an Ism (اسم)?", ["A doing word", "The name of a person, place or thing", "A question", "A picture"], "B", "An Ism is the name of a person, place or thing."),
        (3, "Which one is a Fail (فعل) in Sindhi?", ["کائڻ (to eat)", "گهر (home)", "ڪتاب (book)", "اسڪول (school)"], "A", "'Khaain' (to eat) is a doing word."),
        (3, "When you write, each paragraph should have…", ["ten ideas", "one main idea", "no ideas", "five titles"], "B", "One main idea in each paragraph."),
        (3, "What should you check at the end of your writing?", ["Full stops and spelling", "The colour of the paper", "The time of day", "The weather"], "A", "Check full stops, spelling and clear words."),
    ],
    "The Five Pillars of Islam": [
        (1, "How many pillars does Islam have?", ["Three", "Four", "Five", "Six"], "C", "Islam has five pillars."),
        (1, "Which is the first pillar?", ["Salah", "Shahadah (faith)", "Zakat", "Hajj"], "B", "Shahadah, the faith, is the first pillar."),
        (1, "What does Shahadah mean?", ["Giving charity", "Believing in Allah and His Messenger", "Fasting", "Going to Makkah"], "B", "Shahadah means believing there is no god but Allah and Muhammad (peace be upon him) is His Messenger."),
        (1, "Which pillar is prayer?", ["Salah", "Sawm", "Zakat", "Hajj"], "A", "Salah is the prayer."),
    ],
    "Wudu & Salah": [
        (2, "What do we do before Salah?", ["Sleep", "Wudu", "Eat", "Play"], "B", "Before Salah we do Wudu to become clean."),
        (2, "How many times a day do Muslims pray?", ["Three", "Four", "Five", "Six"], "C", "Muslims pray five times a day."),
        (2, "Which prayer is at dawn (early morning)?", ["Zuhr", "Asr", "Maghrib", "Fajr"], "D", "Fajr is the early morning prayer."),
        (2, "We pray facing the…", ["East", "Qibla, towards the Kaaba", "North", "West"], "B", "We pray facing the Qibla, towards the Kaaba in Makkah."),
    ],
    "Good Manners — Akhlaq": [
        (3, "What does Akhlaq mean?", ["Good manners", "Good food", "Good clothes", "Good money"], "A", "Akhlaq means good manners."),
        (3, "What do we say when we meet someone?", ["Goodbye", "Assalam-o-Alaikum", "Thank you only", "Nothing"], "B", "Say 'Assalam-o-Alaikum' when you meet someone."),
        (3, "The Prophet Muhammad (peace be upon him) was known for…", ["his wealth", "his beautiful manners", "his house", "his horse"], "B", "He was known for his beautiful manners."),
        (3, "Which is a good manner?", ["Lying", "Speaking the truth", "Shouting", "Being rude"], "B", "Speaking the truth is a good manner."),
    ],
    "Prophets & Their Stories": [
        (3, "Who was the first human and the first Prophet?", ["Prophet Nuh", "Prophet Adam", "Prophet Musa", "Prophet Isa"], "B", "Prophet Adam (peace be upon him) was the first human and first Prophet."),
        (3, "Who built a big ark?", ["Prophet Ibrahim", "Prophet Nuh", "Prophet Musa", "Prophet Adam"], "B", "Prophet Nuh (peace be upon him) built a big ark."),
        (3, "Who was given the Holy Quran?", ["Prophet Musa", "Prophet Isa", "Prophet Muhammad", "Prophet Ibrahim"], "C", "Prophet Muhammad (peace be upon him) was given the Holy Quran."),
        (3, "Who built the Kaaba with his son Ismail?", ["Prophet Nuh", "Prophet Ibrahim", "Prophet Musa", "Prophet Adam"], "B", "Prophet Ibrahim (peace be upon him) built the Kaaba with Ismail."),
    ],
    "Quran, Zakat & Hajj": [
        (3, "What is the first Surah of the Quran?", ["Al-Baqarah", "Al-Fatiha", "Al-Ikhlas", "An-Nas"], "B", "The first Surah is Al-Fatiha."),
        (3, "What is Zakat?", ["Giving to poor people", "Fasting", "Praying", "Travelling"], "A", "Zakat is giving a small part of our wealth to poor people."),
        (3, "Where do Muslims go for Hajj?", ["Madinah", "Makkah", "Jerusalem", "Baghdad"], "B", "Hajj is the journey to Makkah."),
        (3, "The Holy Quran was revealed to…", ["Prophet Musa", "Prophet Isa", "Prophet Muhammad", "Prophet Nuh"], "C", "It was revealed to Prophet Muhammad (peace be upon him)."),
    ],
})

NEW_QUESTIONS.update({
    "My Family & School": [
        (1, "Who is in a family?", ["Only teachers", "Parents, brothers, sisters and grandparents", "Only friends", "Only strangers"], "B", "A family is the people we live with: parents, brothers, sisters and grandparents."),
        (1, "What do we do at school?", ["Sleep all day", "Learn, play and make friends", "Cook food", "Build houses"], "B", "At school we learn, play and make friends."),
        (1, "Who helps us learn at school?", ["The driver", "Our teacher", "The shopkeeper", "The farmer"], "B", "Our teacher helps us learn."),
        (1, "Which is a good school rule?", ["Be on time", "Be late every day", "Shout in class", "Throw rubbish"], "A", "Being on time is a good school rule."),
    ],
    "My Village & Town": [
        (2, "What is a village?", ["A big city", "A small place near farms", "A sea", "A mountain"], "B", "A village is a small place where people live close to farms."),
        (2, "Where do people buy and sell things?", ["In the river", "In the market", "In the forest", "In the sky"], "B", "The market is where people buy and sell things."),
        (2, "What do farmers in our area grow?", ["Wheat, rice and cotton", "Ice and snow", "Gold and silver", "Cars and buses"], "A", "People grow wheat, rice and cotton in our area."),
        (2, "Which is bigger: a village or a city?", ["A village", "A city", "They are the same", "A farm"], "B", "A city is the biggest, with many people and tall buildings."),
    ],
    "Pakistan — Our Country": [
        (3, "What is the capital of Pakistan?", ["Karachi", "Lahore", "Islamabad", "Sukkur"], "C", "The capital of Pakistan is Islamabad."),
        (3, "How many provinces does Pakistan have?", ["Two", "Three", "Four", "Five"], "C", "Pakistan has four provinces."),
        (3, "Which province is Sukkur in?", ["Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan"], "B", "Sukkur is in Sindh."),
        (3, "Who was the founder of Pakistan?", ["Allama Iqbal", "Quaid-e-Azam Muhammad Ali Jinnah", "Liaquat Ali Khan", "Fatima Jinnah"], "B", "Quaid-e-Azam Muhammad Ali Jinnah founded Pakistan."),
    ],
    "Maps & Weather": [
        (3, "What is a map?", ["A drawing of a place seen from above", "A story book", "A song", "A kind of food"], "A", "A map is a drawing of a place seen from above."),
        (3, "Where does the Sun rise?", ["West", "North", "South", "East"], "D", "The Sun rises in the East."),
        (3, "Which season is hot?", ["Winter", "Summer", "Autumn", "Spring"], "B", "In summer it is hot."),
        (3, "What helps crops grow?", ["Rain", "Snow only", "Darkness", "Strong wind"], "A", "Rain helps crops grow."),
    ],
    "Citizens & Government": [
        (3, "What is a citizen?", ["A person who belongs to a country", "A person who lives in a forest", "A kind of animal", "A kind of job"], "A", "A citizen is a person who belongs to a country."),
        (3, "What is a good citizen's duty?", ["Follow the law", "Break the law", "Throw rubbish", "Never vote"], "A", "Good citizens follow the law."),
        (3, "How do people choose their leaders in a democracy?", ["By voting", "By fighting", "By guessing", "By drawing lots"], "A", "In a democracy, people choose their leaders by voting."),
        (3, "What does the government build?", ["Schools, hospitals and roads", "Only houses", "Only shops", "Only farms"], "A", "The government builds schools, hospitals and roads."),
    ],
    "What Is a Computer?": [
        (1, "What is a computer?", ["A machine that helps us work and learn", "A kind of food", "A kind of animal", "A musical instrument"], "A", "A computer is a machine that helps us work, learn and play."),
        (1, "Which part shows us things?", ["Keyboard", "Screen", "Mouse", "Speaker"], "B", "The screen shows us things."),
        (1, "Which part types words?", ["Screen", "Mouse", "Keyboard", "Printer"], "C", "The keyboard types words."),
        (1, "Which of these is a computer?", ["A laptop", "A chair", "A book", "A cup"], "A", "A laptop is a computer."),
    ],
    "Keyboard & Mouse": [
        (2, "What does the spacebar do?", ["Deletes letters", "Makes a space between words", "Opens a game", "Turns off the computer"], "B", "The spacebar makes a space between words."),
        (2, "What does the Enter key do?", ["Deletes a letter", "Moves to a new line", "Makes a sound", "Closes the screen"], "B", "The Enter key moves to a new line."),
        (2, "What does a double-click do?", ["Selects something", "Opens it", "Deletes it", "Moves it"], "B", "A double-click opens something."),
        (2, "What does the Backspace key do?", ["Adds a letter", "Deletes the letter before", "Makes a space", "Starts a new line"], "B", "Backspace deletes the letter before the cursor."),
    ],
    "Using a Computer Safely": [
        (3, "What should you do with your password?", ["Tell all your friends", "Keep it secret", "Write it on the wall", "Share it online"], "B", "Keep your password secret — never tell it to anyone."),
        (3, "What should you do if something on the screen scares you?", ["Click it more", "Tell a teacher or parent", "Hide it", "Shout at it"], "B", "Tell a teacher or parent if something on the screen scares you."),
        (3, "How often should you rest your eyes?", ["Never", "Every 20 minutes", "Once a year", "Only at night"], "B", "Look away from the screen every 20 minutes and rest your eyes."),
        (3, "What makes a good password?", ["Your name only", "Letters and numbers, hard to guess", "1234", "The word 'password'"], "B", "A good password has letters and numbers and is hard to guess."),
    ],
    "Files & Folders": [
        (3, "What is a file?", ["One thing saved on a computer", "A box", "A desk", "A chair"], "A", "A file is one thing saved on a computer: a story, a picture or a song."),
        (3, "What is a folder?", ["A kind of file", "A box that holds files together", "A screen", "A keyboard"], "B", "A folder is like a box that holds files together."),
        (3, "Why give files clear names?", ["So you can find them again", "To make them bigger", "To hide them", "To delete them"], "A", "Clear names help you find files again."),
        (3, "How often should you save your work?", ["Never", "Only at the end of the year", "Often", "Once a month"], "C", "Save your work often so you do not lose it."),
    ],
    "Internet Basics": [
        (3, "What does the internet connect?", ["Computers around the world", "Only one computer", "Only phones", "Only schools"], "A", "The internet connects computers around the world."),
        (3, "What opens websites?", ["A browser", "A keyboard", "A printer", "A speaker"], "A", "A browser is the program that opens websites."),
        (3, "Is everything on the internet true?", ["Yes, always", "No — check with a teacher or a book", "Only on Mondays", "Only pictures"], "B", "Not everything on the internet is true — check before you believe it."),
        (3, "What should you never share with strangers online?", ["Your favourite colour", "Your name, address or photos", "Your favourite food", "Your favourite game"], "B", "Never share your name, address or photos with strangers online."),
    ],
    "Clean Hands & Hygiene": [
        (1, "When should you wash your hands?", ["Before eating and after using the toilet", "Only on Sundays", "Never", "Only when they look dirty"], "A", "Wash hands with soap before eating and after using the toilet."),
        (1, "How long should you rub soap on your hands?", ["1 second", "20 seconds", "1 hour", "1 minute only"], "B", "Rub the soap for 20 seconds."),
        (1, "How many times a day should you brush your teeth?", ["Once a week", "Twice a day", "Never", "Once a month"], "B", "Brush your teeth twice a day."),
        (1, "What do clean habits do?", ["Make you sick", "Keep you healthy", "Waste water", "Make you tired"], "B", "Clean habits keep you healthy and stop sickness spreading."),
    ],
    "Healthy Food & Exercise": [
        (2, "Which food is healthy?", ["Vegetables and fruit", "Only sweets", "Only fizzy drinks", "Only chips"], "A", "Vegetables, fruit, daal, milk and eggs are healthy."),
        (2, "What do too many sweets do?", ["Make teeth strong", "Make teeth weak", "Make you taller", "Make you faster"], "B", "Too many sweets make teeth weak."),
        (2, "How much sleep do children need each night?", ["2 hours", "9 to 10 hours", "20 hours", "4 hours"], "B", "Children need 9 to 10 hours of sleep a night."),
        (2, "What makes the heart and body strong?", ["Sitting all day", "Exercise every day", "Eating only sweets", "Never playing"], "B", "Exercise makes the heart and body strong."),
    ],
    "Road Safety": [
        (3, "Where should you walk?", ["On the road", "On the footpath", "In the middle of the road", "Anywhere"], "B", "Always walk on the footpath."),
        (3, "Before crossing a road, look…", ["only left", "right, then left, then right again", "only at the sky", "nowhere"], "B", "Look right, then left, then right again before crossing."),
        (3, "Where should you cross a road?", ["Anywhere", "At a zebra crossing when there is one", "Behind a bus", "While running"], "B", "Cross at a zebra crossing when there is one."),
        (3, "Why wear bright clothes at night?", ["To look nice", "So drivers can see you", "To stay warm", "To run faster"], "B", "Bright clothes help drivers see you at night."),
    ],
    "Money & Saving": [
        (3, "What is a budget?", ["A plan for money", "A kind of food", "A game", "A school bag"], "A", "A budget is a plan: first spend on what you need, then save what is left."),
        (3, "What does saving mean?", ["Spending everything", "Keeping some money for later", "Losing money", "Giving money away"], "B", "Saving means keeping some money for later."),
        (3, "How do we earn money?", ["By working", "By sleeping", "By shouting", "By hiding"], "A", "We earn money by working."),
        (3, "Where should you keep saved money?", ["On the road", "In a safe place like a money box or a bank", "In the dustbin", "Under a tree"], "B", "Keep saved money in a safe place."),
    ],
    "Helping Others & Teamwork": [
        (3, "What does helping others do?", ["Makes a community strong", "Makes people weak", "Wastes time", "Makes enemies"], "A", "Helping others makes a community strong."),
        (3, "What is teamwork?", ["Working alone", "Working together towards one goal", "Fighting", "Sleeping"], "B", "Teamwork means working together towards one goal."),
        (3, "What should a good team member do?", ["Listen to the team", "Ignore everyone", "Do nothing", "Take all the credit"], "A", "Listen to your team and share the work fairly."),
        (3, "Who should you help at home?", ["Nobody", "Your parents", "Only yourself", "Strangers only"], "B", "Help your parents at home."),
    ],
})
