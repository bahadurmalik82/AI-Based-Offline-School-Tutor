"""Curriculum: Classes 6-8, second lesson per subject (27 lessons,
108 questions) — Phase 28 content depth.

Same conventions as curriculum_6_8.py: difficulty class 6 -> 1,
classes 7-8 -> 2; real Pakistan National Curriculum / Sindh
Textbook Board material in simple English, 3-5 short paragraphs,
with a short Urdu (or Sindhi) line at the end. seed_all is
idempotent, so existing databases gain these on startup.
"""
# subject, level, title, second-language title, body
LESSONS_6_8_EXTRA = [
    ('Maths', 6, 'Integers & Number Line', 'صحیح اعداد اور عددی خط',
     'Integers are whole numbers that can be positive, negative or zero, like -3, -2, -1, 0, 1, 2 and 3. Positive numbers are greater than zero. Negative numbers are less than zero and are written with a minus sign. We use negative numbers for a loss of money, a temperature below zero, or a floor below the ground.\n\n'
     'On a number line, zero is in the middle. Positive numbers go to the right and become bigger. Negative numbers go to the left and become smaller, so -5 is smaller than -2, even though 5 is bigger than 2. Think of owing rupees in the bazaar: owing 5 rupees leaves you with less than owing 2 rupees.\n\n'
     'To add integers, move on the number line. Adding a positive number moves right, so -3 + 5 = 2. Adding a negative number moves left, so 4 + (-6) = -2. Numbers that are the same distance from zero, like 4 and -4, are opposites, and 4 + (-4) = 0.\n\n'
     'Urdu: صحیح اعداد میں مثبت، منفی اور صفر شامل ہیں، اور عددی خط پر دائیں طرف بڑے اور بائیں طرف چھوٹے اعداد ہوتے ہیں۔'),
    ('English', 6, 'Nouns, Pronouns & Adjectives', 'اسم، ضمیر اور صفت',
     "A noun is the name of a person, place, animal or thing. In the sentence 'Ahmed bought a mango in Sukkur', Ahmed is a person, mango is a thing and Sukkur is a place, so all three are nouns. Nouns like boy, river and school are common nouns, while names like Ahmed, Indus and Sukkur are proper nouns and begin with a capital letter.\n\n"
     "A pronoun is a word used instead of a noun, so we do not repeat the same name again and again. Instead of 'Fatima is kind. Fatima helps her friends', we say 'Fatima is kind. She helps her friends.' He, she, it, we, you and they are common pronouns.\n\n"
     "An adjective describes a noun and tells us more about it. In 'a big, sweet mango', big and sweet are adjectives. In 'the long Indus River', long describes the river. Adjectives usually come before the noun they describe.\n\n"
     'Urdu: اسم کسی شخص، جگہ یا چیز کا نام ہے، ضمیر اسم کی جگہ آتا ہے، اور صفت اسم کی خوبی بیان کرتی ہے۔'),
    ('Science', 6, 'Food, Diet & Human Health', 'خوراک، غذا اور انسانی صحت',
     'Our body needs different kinds of food to grow, work and stay healthy. A balanced diet contains the right amounts of all food groups. Roti, rice and potatoes give us carbohydrates for energy. Dal, eggs, milk, meat and beans give us proteins to build and repair the body. Oil and ghee give fats, but we need only a small amount of them.\n\n'
     'Fruits and vegetables give us vitamins and minerals that protect us from illness. Oranges and guavas are rich in vitamin C, while green vegetables, dates and meat help give us iron. Drinking clean water every day is also important, especially in the hot weather of Sindh.\n\n'
     'Eating too much fried food, sweets and fizzy drinks can make us unhealthy, while eating too little can make us weak and tired. Wash your hands before eating, wash fruits and vegetables, and eat freshly cooked food to keep germs away.\n\n'
     'Urdu: متوازن غذا میں توانائی، پروٹین، وٹامن اور صاف پانی شامل ہوتے ہیں جو جسم کو صحت مند رکھتے ہیں۔'),
    ('Urdu', 6, 'Urdu Kahani aur Sabaq', 'اردو کہانی اور سبق',
     'A kahani, or story, tells us about people and events. Every good story has characters, called kirdar, a place and time where events happen, and a problem or event that makes us want to read on. A story usually has a beginning, a middle and an end.\n\n'
     'Many Urdu stories teach a sabaq, or lesson. In the story of the honest woodcutter, a poor man tells the truth about his lost axe and is rewarded for his honesty. The lesson is that honesty is always the best way. In the story of the rabbit and the tortoise, slow and steady work wins in the end.\n\n'
     'When you read a story, ask yourself: Who are the characters? What happened first, next and last? What lesson did I learn? You can then write the story in your own words in a few lines. This is called a summary, and it should keep only the main events.\n\n'
     'Urdu: کہانی میں کردار، واقعات اور سبق ہوتا ہے، اور اس کا خلاصہ اپنے الفاظ میں لکھا جاتا ہے۔'),
    ('Sindhi', 6, 'Sindhi Adab: Kahaniyun aur Lok Kathaen', 'سنڌي ادب: ڪهاڻيون ۽ لوڪ ڪٿائون',
     'Sindhi adab means Sindhi literature. For hundreds of years, people in Sindh have told kahaniyun, or stories, and lok kathaen, or folk tales, in their homes and villages. Elders told these stories to children in the evening, and the children remembered them and told them again. In this way, stories passed from one generation to the next even before they were written in books.\n\n'
     "Famous Sindhi folk tales include Umar Marvi, about Marvi's love for her homeland, and Sassui Punhoon, about Sassui's brave journey. Shah Abdul Latif Bhittai retold many such tales in his poetry in Shah Jo Risalo. These stories teach love for one's land, courage, patience and kindness.\n\n"
     'Folk tales also tell us about old Sindh: its rivers, deserts, villages, clothes, songs and customs. When we read and retell them, we keep the Sindhi language and culture alive for the children who come after us.\n\n'
     'Sindhi: لوڪ ڪٿائون سنڌ جي ٻولي، ثقافت ۽ اخلاقي سبقن کي ايندڙ نسلن تائين پهچائين ٿيون.'),
    ('Islamiat', 6, 'The Life of the Prophet in Madinah', 'مدینہ میں نبی کریم ﷺ کی زندگی',
     'In 622 CE, the Prophet Muhammad (peace be upon him) migrated from Makkah to Madinah. This journey is called the Hijrah, and the Islamic calendar begins from this year. In Madinah, the first task was building Masjid-e-Nabawi, which became a place of prayer, learning and meeting for the whole community.\n\n'
     'The Prophet (peace be upon him) made a bond of brotherhood, called muakhat, between the Muhajireen who had come from Makkah and the Ansar who lived in Madinah, so they shared their homes and food like brothers. He also made an agreement, known as the Charter of Madinah, so that all the people of the city, including non-Muslims, would live together in peace and protect the city together.\n\n'
     'In Madinah, the Prophet (peace be upon him) taught people to pray, give charity, speak the truth, keep promises and be kind to neighbours, the poor, children and animals. His life in Madinah shows us how to build a just and caring society.\n\n'
     'Urdu: مدینہ میں نبی کریم ﷺ نے بھائی چارہ، امن اور انصاف پر مبنی معاشرہ قائم کیا۔'),
    ('Social Studies', 6, 'Rivers, Mountains & Climate of Sindh', 'سندھ کے دریا، پہاڑ اور آب و ہوا',
     'Sindh is in the south of Pakistan. The Indus River flows through Sindh from north to south and finally falls into the Arabian Sea near Thatta. Barrages at Sukkur, Guddu and Kotri send Indus water into canals that irrigate fields of wheat, cotton, rice, sugarcane, mangoes and dates. That is why Sindh is an important farming province.\n\n'
     'In the west of Sindh are the Kirthar Mountains, which separate Sindh from Balochistan. In the east is the Thar Desert, where rain is very little and people depend on wells and stored rainwater. The coast along the Arabian Sea has mangrove forests and fishing towns like Keti Bandar.\n\n'
     'Sindh has a hot climate. Summers are very hot, especially in Jacobabad and Larkana, while winters are mild and pleasant. Most rain comes in the monsoon months of July and August. Because rain is low in much of Sindh, saving canal and river water is very important for farmers.\n\n'
     'Urdu: دریائے سندھ سندھ کی زراعت کی جان ہے، مغرب میں کیرتھر پہاڑ اور مشرق میں تھر کا صحرا ہے۔'),
    ('Computer', 6, 'Input, Output & Storage Devices', 'ان پٹ، آؤٹ پٹ اور اسٹوریج ڈیوائسز',
     'A computer works in a simple cycle: it takes in data, processes it, and gives out a result. Devices that send data into the computer are called input devices. A keyboard is used to type letters, a mouse to point and click, a microphone to record sound, and a scanner to copy a paper page into the computer.\n\n'
     'Devices that show or give us the result are called output devices. A monitor shows words and pictures on the screen, a printer prints them on paper, and speakers play sound, such as a lesson being read aloud in class.\n\n'
     'Storage devices keep data saved so it is not lost when the computer is switched off. A hard disk or SSD inside the computer stores many files, while a USB flash drive and a memory card let us carry photos and homework from one computer to another. RAM is different: it holds work only while the computer is on, so always save your file to storage.\n\n'
     'Urdu: ان پٹ ڈیوائسز ڈیٹا کمپیوٹر میں داخل کرتی ہیں، آؤٹ پٹ ڈیوائسز نتیجہ دکھاتی ہیں، اور اسٹوریج ڈیٹا محفوظ رکھتی ہے۔'),
    ('Life Skills', 6, 'Saving Water & Caring for Nature', 'پانی بچانا اور فطرت کی حفاظت',
     'Water is life, but in much of Sindh rain is little and canal water does not reach every village all year. If we waste water today, our families, animals and crops may not have enough tomorrow. Saving water is a duty we all share at home and at school.\n\n'
     'Simple habits save a lot of water. Close the tap while brushing your teeth, use a bucket instead of a running hose for washing, and tell an elder at once if a tap or pipe is leaking. Water used to wash vegetables can be given to plants instead of being thrown away.\n\n'
     'Caring for nature also means planting and protecting trees like neem, which give shade and clean air, and never throwing plastic bags or bottles into canals, fields or streets. Clean water, green trees and clean surroundings keep people and animals healthy.\n\n'
     'Urdu: پانی بچانا، درخت لگانا اور نہروں کو صاف رکھنا ہم سب کی ذمہ داری ہے۔'),
    ('Maths', 7, 'Percentage, Profit & Loss', 'فیصد، نفع اور نقصان',
     "Percent means 'out of 100'. We write it with the % sign. So 25% means 25 out of 100, which is the same as 1/4. To find a percent of a number, multiply the number by the percent and divide by 100. For example, 25% of 200 rupees is 200 x 25 / 100 = 50 rupees.\n\n"
     'Percent is used in the bazaar every day. If a shirt costs 1,000 rupees and the shopkeeper gives a 20% discount, the discount is 200 rupees, so you pay 800 rupees. Marks in school are also shown as a percent: 45 marks out of 50 is 90%.\n\n'
     'When a shopkeeper sells something for more than he bought it, he makes a profit. If he buys mangoes for 40 rupees a kilo and sells them for 50 rupees, his profit is 10 rupees. If he sells for less than the buying price, he has a loss. Profit = selling price - cost price, and loss = cost price - selling price.\n\n'
     'Urdu: فیصد کا مطلب ہے سو میں سے، اور نفع یا نقصان خرید اور فروخت کی قیمت کے فرق سے معلوم ہوتا ہے۔'),
    ('English', 7, 'Active and Passive Voice: First Steps', 'معلوم اور مجہول فعل: پہلے قدم',
     "In English, a sentence can be in active voice or passive voice. In active voice, the subject does the action. For example: 'Ali writes a letter.' Ali is doing the action of writing. In passive voice, the subject receives the action: 'A letter is written by Ali.' Now the letter comes first, and Ali comes at the end.\n\n"
     "To make the passive voice, we use a form of the verb 'be' (is, are, was, were) with the past participle of the main verb. The past participle of 'write' is 'written', of 'make' is 'made', and of 'play' is 'played'. So 'She makes tea' becomes 'Tea is made by her', and 'They play cricket' becomes 'Cricket is played by them'.\n\n"
     "We use passive voice when the action is more important than the person, or when we do not know who did it. For example: 'The school was built in 1990' and 'My bag was stolen.' The tense does not change when we change the voice; only the form of the sentence changes.\n\n"
     'Urdu: معلوم فعل میں فاعل کام کرتا ہے، جبکہ مجہول فعل میں مفعول پہلے آتا ہے اور be کے ساتھ ماضی کی تیسری صورت استعمال ہوتی ہے۔'),
    ('Science', 7, 'Human Digestive & Respiratory Systems', 'انسانی نظامِ ہضم اور نظامِ تنفس',
     'The food we eat, like roti and daal, must be broken into very small parts so our body can use it. This is the work of the digestive system. Digestion begins in the mouth, where teeth chew the food and saliva makes it soft. Then the food goes down a tube called the oesophagus into the stomach, where strong juices mix with it and break it down further.\n\n'
     'From the stomach, the food passes into the small intestine. Here, tiny finger-like parts absorb the useful nutrients into the blood, which carries them to every part of the body. The remaining waste goes to the large intestine, where water is absorbed, and then leaves the body. Eating clean food and drinking clean water keep this system healthy.\n\n'
     'The respiratory system helps us breathe. Air enters through the nose, travels down the windpipe (trachea) and reaches the lungs. Inside the lungs are millions of tiny air sacs called alveoli. Here oxygen from the air passes into the blood, and carbon dioxide passes out of the blood to be breathed out. A sheet of muscle below the lungs, called the diaphragm, moves up and down to help us breathe in and out.\n\n'
     'Urdu: نظامِ ہضم خوراک کو توڑ کر جسم کو توانائی دیتا ہے اور نظامِ تنفس پھیپھڑوں کے ذریعے آکسیجن خون تک پہنچاتا ہے۔'),
    ('Urdu', 7, 'Urdu Grammar: Muhavare aur Kahawaten', 'اردو قواعد: محاورے اور کہاوتیں',
     "In Urdu, a muhavara (idiom) is a group of words whose meaning is different from the plain meaning of each word. For example, 'aankhon ka tara' (آنکھوں کا تارا) does not mean a star in the eye; it means a very dear and loved person, like a son is the 'aankhon ka tara' of his mother. Similarly, 'naak mein dam karna' (ناک میں دم کرنا) means to trouble someone again and again.\n\n"
     "A kahawat (proverb) is a short, wise saying that people have used for a long time. 'Ek aur ek gyarah' (ایک اور ایک گیارہ) teaches us that unity makes us strong. 'Jaisi karni, waisi bharni' (جیسی کرنی ویسی بھرنی) means we get the result of our own actions, good or bad. Proverbs often come from the daily life of farmers, shopkeepers and travellers.\n\n"
     'Muhavare and kahawaten make our Urdu speech and writing beautiful and strong. In an essay or a letter, one good muhavara can say in a few words what would need many plain sentences. When you read Urdu stories, note down new muhavare in your copy and try to use them in your own sentences.\n\n'
     'Urdu: محاورے کا مطلب لفظوں کے ظاہری معنی سے الگ ہوتا ہے اور کہاوت ایک مختصر دانائی بھری بات ہوتی ہے۔'),
    ('Sindhi', 7, 'Sachal Sarmast aur Sindhi Sufi Shairi', 'سچل سرمست ۽ سنڌي صوفي شاعري',
     "Sachal Sarmast (1739-1829) is one of the greatest Sufi poets of Sindh. He was born in the village of Daraza, near Khairpur, and his real name was Abdul Wahab. People called him 'Sachal' because he always spoke the truth, and 'Sarmast' because he was lost in the love of Allah. His shrine at Daraza is visited by people from all over Sindh.\n\n"
     'Sachal Sarmast wrote poetry in Sindhi, Saraiki, Urdu and Persian. His verses are still sung by folk singers in villages and towns, often with the ektara and dholak. Like Shah Abdul Latif Bhittai before him, he used simple words from daily life - the river, the farmer, the traveller - to teach deep lessons.\n\n'
     'The main message of his poetry is love, peace and tolerance. He taught that all human beings are equal and that we should not hate anyone because of religion or caste. Sindhi Sufi poetry, from Shah Latif to Sachal Sarmast, teaches us to love humanity and to live together in peace.\n\n'
     'Sindhi: سچل سرمست سنڌ جو عظيم صوفي شاعر هو، جنهن محبت، امن ۽ برداشت جو پيغام ڏنو۔'),
    ('Islamiat', 7, 'Akhlaq: Sachai, Amanat aur Sabr', 'اخلاق: سچائی، امانت اور صبر',
     'Islam teaches good akhlaq (character) along with worship. Three beautiful qualities are sachai (truthfulness), amanat (trustworthiness) and sabr (patience). A truthful person speaks the truth even when it is difficult, for example admitting a mistake to a teacher instead of telling a lie. People trust a truthful person and respect him in the bazaar, at school and at home.\n\n'
     "Amanat means keeping something safe that belongs to another person and returning it honestly. If a friend gives you his book or money to keep, you must return it fully and on time. Even before Prophethood, the Holy Prophet Muhammad (peace be upon him) was known among the people of Makkah as 'Al-Amin', which means the trustworthy one, because he always kept people's trusts safe.\n\n"
     'Sabr means staying calm and strong in difficulty instead of becoming angry or giving up. A farmer shows sabr when rain is late, and a student shows sabr when a lesson is hard and he keeps trying. The Holy Quran teaches believers to seek help through patience and prayer. Truthfulness, trust and patience together make a person loved by Allah and by people.\n\n'
     'Urdu: سچائی، امانت اور صبر اچھے اخلاق کی بنیاد ہیں اور نبی کریم ﷺ کو الامين کہا جاتا تھا۔'),
    ('Social Studies', 7, 'The People & Cultures of Pakistan', 'پاکستان کے لوگ اور ثقافتیں',
     'Pakistan is home to many peoples and cultures. In Sindh, people speak Sindhi and wear the colourful ajrak and Sindhi topi. In Punjab, people speak Punjabi and enjoy foods like sarson ka saag. In Khyber Pakhtunkhwa, Pashto is widely spoken, and in Balochistan people speak Balochi, Brahui and Pashto. Gilgit-Baltistan and Azad Jammu and Kashmir have their own languages and mountain cultures. Urdu is our national language and joins all of us together.\n\n'
     'Each region has its own dress, food, music and crafts. Shalwar kameez is worn all over the country, but its style changes from place to place. Sindh is famous for ajrak and ralli quilts, Punjab for truck art and embroidery, and Khyber Pakhtunkhwa for Peshawari chappal. Festivals like Eid-ul-Fitr and Eid-ul-Adha are celebrated in every province with happiness.\n\n'
     "This variety is called 'unity in diversity': we are different in language and culture, yet we are one nation. Respecting each other's language, dress and customs makes Pakistan strong. When students from Sukkur, Lahore, Peshawar and Quetta meet, they learn from one another and feel proud to be Pakistani.\n\n"
     'Urdu: پاکستان میں کئی زبانیں اور ثقافتیں ہیں، مگر ہم سب ایک قوم ہیں اور اردو ہماری قومی زبان ہے۔'),
    ('Computer', 7, 'Internet, Email & Online Safety', 'انٹرنیٹ، ای میل اور آن لائن حفاظت',
     'The internet is a huge network that connects computers all over the world. With the internet, a student in a village can read books, watch lessons and talk to family far away. We use a program called a web browser to open websites. Every website has an address, just like every house in a mohalla has an address.\n\n'
     'Email is electronic mail sent through the internet. Every email address has the @ sign in it, for example ali.student@example.com. With email we can send letters, photos and school work in a few seconds. We should check the address carefully before sending, just as we check the name on a paper envelope.\n\n'
     'Staying safe online is very important. Keep your password secret and make it strong by mixing letters and numbers; never share your password or any OTP code with anyone. Do not chat with strangers, do not send your photo or home address to people you do not know, and if something online makes you uncomfortable, tell a parent or teacher at once. Download only from trusted websites so that harmful programs do not enter your computer.\n\n'
     'Urdu: انٹرنیٹ دنیا بھر کے کمپیوٹروں کو جوڑتا ہے، ای میل میں @ کا نشان ہوتا ہے اور پاس ورڈ کسی کو نہیں بتانا چاہیے۔'),
    ('Life Skills', 7, 'Money Skills: Budget & Saving', 'رقم کی سمجھ: بجٹ اور بچت',
     'Money should be spent wisely, whether it is pocket money from parents or earnings from work. The first step is to know the difference between needs and wants. Needs are things we must have, like food, school books and shoes. Wants are things we like but can live without, like a new toy or extra sweets from the bazaar. Wise people buy their needs first.\n\n'
     'A budget is a simple plan for money. It shows how much money comes in and how much goes out. For example, if you get 500 rupees of pocket money in a month, you can plan: 200 for school copies and pens, 150 for snacks, and 150 saved in a money box. Writing income and expenses in a small notebook helps you see where your money goes.\n\n'
     'Saving means keeping some money aside for the future instead of spending it all today. Saved money helps in an emergency, like buying medicine, and helps us reach goals, like buying a bicycle or new cricket bat. Even saving a small amount every week grows with time, and it keeps us away from borrowing money from others.\n\n'
     'Urdu: بجٹ رقم کا منصوبہ ہے، ضرورت پہلے پوری کرنی چاہیے اور تھوڑی رقم بچانا مستقبل کے لیے فائدہ مند ہے۔'),
    ('Maths', 8, 'Sets, Functions & Graphs', 'سیٹ، فنکشن اور گراف',
     'A set is a collection of clear, separate things written inside curly brackets. For example, the set of vowels in English is {a, e, i, o, u}. If a thing belongs to a set we write the symbol ∈. So a ∈ {a, e, i, o, u}, but b does not belong to this set. The number of things in a set is called its cardinal number.\n\n'
     'A function is a rule that gives exactly one output for every input, like a mango-juice machine: you put in mangoes and get juice, never two different results from the same input. We write f(x) = 2x + 3. If x = 4, then f(4) = 2 × 4 + 3 = 11. Here x is the input and 11 is the output.\n\n'
     'We can draw a function on graph paper. Each pair (x, y) is a point: first move right for x, then up for y. For f(x) = 2x + 3, points (0, 3), (1, 5) and (2, 7) lie on one straight line. Graphs help us see patterns quickly, for example how cricket runs grow over by over.\n\n'
     'Urdu: سیٹ چیزوں کا مجموعہ ہے، فنکشن ہر ان پٹ کو ایک ہی آؤٹ پٹ دیتا ہے، اور گراف اس تعلق کو تصویر میں دکھاتا ہے۔'),
    ('English', 8, 'Essay, Dialogue & Debate Writing', 'مضمون، مکالمہ اور مباحثہ لکھنا',
     "A good essay has three parts: an introduction that tells the topic, body paragraphs that give reasons and examples, and a conclusion that sums up your main idea. Write one main idea in each paragraph. For example, an essay on 'My Village' can have paragraphs on its people, its fields near the Indus River, and its school.\n\n"
     "A dialogue is a written conversation between two people. Write each speaker's name, then a colon, then their words. For example: Ahmed: 'Assalam-o-Alaikum, have you finished the homework?' Bilal: 'Yes, I finished it last night.' Keep the words natural, as people really speak in the bazaar or at school.\n\n"
     'In a debate, one side speaks for a topic and the other side speaks against it. State your opinion clearly, give two or three strong reasons, listen to the other side, and answer politely. Never shout or make fun of anyone. Good debaters use facts, not anger.\n\n'
     'Urdu: اچھے مضمون میں تعارف، درمیانی پیراگراف اور نتیجہ ہوتا ہے، مکالمہ دو لوگوں کی گفتگو ہے اور مباحثے میں دلیل سے بات کی جاتی ہے۔'),
    ('Science', 8, 'Atoms and Elements: First Steps', 'ایٹم اور عناصر: پہلے قدم',
     'Everything around us — water, air, a roti, even our bodies — is made of tiny particles called atoms. An atom is so small that millions of them can fit on the full stop at the end of this sentence. Atoms have a centre called the nucleus, which contains protons and neutrons, and tiny electrons move around the nucleus.\n\n'
     'An element is a pure substance made of only one kind of atom. Oxygen, iron, gold and carbon are elements. Each element has a symbol: O for oxygen, Fe for iron, Au for gold and C for carbon. The number of protons in an atom is its atomic number, and this number decides which element it is. Hydrogen has 1 proton, so its atomic number is 1.\n\n'
     'Scientists arrange all known elements in a table called the periodic table. Elements in the same column often behave in similar ways. When atoms of different elements join together, they form compounds, such as water, which is made of hydrogen and oxygen atoms joined together.\n\n'
     'Urdu: ہر چیز ایٹموں سے بنی ہے، عنصر ایک ہی قسم کے ایٹموں سے بنتا ہے اور تمام عناصر کو پیریاڈک ٹیبل میں ترتیب دیا گیا ہے۔'),
    ('Urdu', 8, 'Urdu Grammar: Tarkeeb-e-Nahvi', 'اردو قواعد: ترکیبِ نحوی',
     "Tarkeeb-e-Nahvi means breaking a sentence into its parts to understand how each word works. In Urdu grammar, a sentence (jumla) is mainly made of two parts: musnad ilaih, the person or thing we talk about, and musnad, what is said about it. In 'Ahmed school gaya', 'Ahmed' is the musnad ilaih and 'school gaya' is the musnad.\n\n"
     "Words in a sentence have jobs. Ism is a naming word, like kitaab, ustad or gaon. Fail is an action word, like parhna, likhna or khelna. Sifat describes an ism, like 'meetha aam' — meetha tells us what kind of mango it is. Harf joins words or shows relation, like 'mein', 'par' and 'aur'.\n\n"
     "Let us do tarkeeb of 'Meetha aam darakht par laga hai.' Here 'aam' is ism, 'meetha' is sifat, 'darakht par' shows place with the harf 'par', and 'laga hai' is the fail. Doing tarkeeb helps us write correct Urdu and understand poetry and prose better.\n\n"
     'Urdu: ترکیبِ نحوی میں جملے کو مسند الیہ اور مسند میں بانٹ کر ہر لفظ کا کام سمجھا جاتا ہے۔'),
    ('Sindhi', 8, 'Sindhi Grammar: Fail ja Qism', 'سنڌي گرامر: فعل جا قسم',
     "In Sindhi grammar, fail is the action word, like parhan (to read), likhan (to write) and khedan (to play). A fail tells us what a person or thing does. Without a fail, a sentence feels incomplete: 'Ahmed school' does not tell us what Ahmed did, but 'Ahmed school viyo' (Ahmed went to school) is complete.\n\n"
     "Fail has types according to time, called zamana. Fail-e-Mazi tells about the past: 'Maan kitaab parhi' (I read the book). Fail-e-Haal tells about the present: 'Maan kitaab parhaan tho' (I am reading the book). Fail-e-Mustaqbil tells about the future: 'Maan kitaab parhandus' (I will read the book).\n\n"
     "Fail can also be lazim or muta'addi. A lazim fail does not need an object: 'Bar kheday tho' (The child plays). A muta'addi fail needs an object: 'Bar ball kheday tho' — here 'ball' is the object. Learning these types helps us speak and write correct Sindhi in school and at home.\n\n"
     'Sindhi: فعل ڪم ٻڌائي ٿو، ان جا زمانا ماضي، حال ۽ مستقبل آهن، ۽ فعل لازم يا متعدي ٿي سگهي ٿو۔'),
    ('Islamiat', 8, 'The Muslim Scientists & Their Discoveries', 'مسلمان سائنسدان اور ان کی دریافتیں',
     "Islam encourages seeking knowledge, and Muslim scientists made great discoveries that still help the world today. Muhammad ibn Musa al-Khwarizmi, who lived in Baghdad about 1,200 years ago, wrote books on algebra. The word 'algebra' comes from his book Al-Kitab al-Mukhtasar fi Hisab al-Jabr, and the word 'algorithm', used in computers today, comes from his name.\n\n"
     'Ibn al-Haytham studied light and vision. He showed through experiments that we see because light enters our eyes, not because light goes out of our eyes. He is often called a father of optics, the science of light. Jabir ibn Hayyan is known for his work in chemistry and for improving methods like distillation.\n\n'
     'Al-Biruni measured the Earth and studied astronomy, geography and mathematics. Ibn Sina wrote Al-Qanun fi al-Tibb (The Canon of Medicine), which was taught in medical schools in Europe for hundreds of years. These scientists show that faith and careful observation can go together.\n\n'
     'Urdu: الخوارزمی، ابن الہیثم، البیرونی اور ابن سینا جیسے مسلمان سائنسدانوں نے الجبرا، روشنی، زمین اور طب میں بڑی دریافتیں کیں۔'),
    ('Social Studies', 8, "Pakistan's Economy: Farming & Industry", 'پاکستان کی معیشت: زراعت اور صنعت',
     'An economy is how a country earns money and provides jobs and goods for its people. In Pakistan, farming (agriculture) is very important. Many families in Sindh and Punjab grow wheat, rice, cotton and sugarcane. The Indus River and its canals give water for irrigation, without which crops in dry areas could not grow.\n\n'
     "Industry means making goods in factories and workshops. Pakistan makes cloth and clothes from cotton, cement, fertiliser, sugar and many other products. Textiles — cloth and garments — are among Pakistan's biggest exports, which means they are sold to other countries and earn foreign exchange.\n\n"
     "Farming and industry help each other. Farms supply cotton to textile mills and sugarcane to sugar mills, while factories supply fertiliser, tools and machines to farmers. When both grow, more people get jobs, villages and cities develop, and Pakistan's economy becomes stronger.\n\n"
     'Urdu: پاکستان کی معیشت میں زراعت اور صنعت دونوں اہم ہیں اور دونوں ایک دوسرے کی مدد کرتے ہیں۔'),
    ('Computer', 8, 'Programming Basics: Variables & Loops', 'پروگرامنگ کی بنیادیں: ویری ایبل اور لوپ',
     'A computer program is a list of clear instructions that the computer follows step by step. A variable is like a labelled box in which we store a value that can change. For example, score = 10 stores the number 10 in a box named score. Later, score = score + 5 changes the value to 15, just like a cricket score growing during a match.\n\n'
     "A loop repeats instructions many times without writing them again and again. A for loop repeats a fixed number of times: print 'Assalam-o-Alaikum' 5 times. A while loop repeats while a condition is true: while water is less than full, keep filling the bucket. Loops save time and make programs shorter.\n\n"
     'Good programmers plan before they type. They write the steps in simple words first, then turn them into code, then test the program and fix mistakes, called bugs. Even a small program, like adding marks of five subjects, uses variables, loops and careful checking.\n\n'
     'Urdu: ویری ایبل قدر رکھنے والا نام والا خانہ ہے اور لوپ ہدایات کو بار بار دہراتا ہے۔'),
    ('Life Skills', 8, 'Communication & Teamwork', 'رابطہ اور ٹیم ورک',
     'Communication means sharing ideas clearly so others understand you. Good communication has two parts: speaking clearly and listening carefully. When a classmate speaks, look at them, do not interrupt, and ask questions if something is not clear. Respectful words, like please and thank you, make people want to work with you.\n\n'
     'Teamwork means working together for a shared goal, like a cricket team where the batsman, bowler and fielder all have different jobs. In a school group project, divide the work fairly: one student collects information, one writes, one draws, and one presents. Everyone should finish their part on time.\n\n'
     'Disagreements can happen in any team. Solve them calmly: listen to each side, think about what is best for the team, and decide together. Never blame or shout. Teams that communicate well and help each other finish work faster and learn more.\n\n'
     'Urdu: اچھا رابطہ واضح بولنے اور غور سے سننے سے بنتا ہے، اور ٹیم ورک میں سب مل کر مشترکہ مقصد کے لیے کام کرتے ہیں۔'),
]

QUESTIONS_6_8_EXTRA = {
    'Integers & Number Line': [
        (1, 'Which of these is a negative integer?', ['5', '0', '-3', '12'], 'C', 'Negative integers are less than zero and are written with a minus sign, like -3.'),
        (1, 'On a number line, which number is smaller?', ['-5', '-2', '0', '3'], 'A', 'Numbers become smaller towards the left, so -5 is smaller than -2.'),
        (1, 'What is -3 + 5?', ['-8', '-2', '8', '2'], 'D', 'Starting at -3 and moving 5 steps right gives 2.'),
        (1, 'What is 4 + (-4)?', ['8', '0', '-8', '4'], 'B', '4 and -4 are opposites, and opposites add up to 0.'),
    ],
    'Nouns, Pronouns & Adjectives': [
        (1, "In 'Ahmed bought a mango in Sukkur', which word is a proper noun?", ['bought', 'Sukkur', 'mango', 'a'], 'B', 'Sukkur is the name of a particular place, so it is a proper noun.'),
        (1, 'Which word is a pronoun?', ['river', 'school', 'she', 'sweet'], 'C', 'She is used instead of a noun, so it is a pronoun.'),
        (1, "In 'a big, sweet mango', which words are adjectives?", ['big and sweet', 'a and mango', 'mango only', 'a only'], 'A', 'Big and sweet describe the mango, so they are adjectives.'),
        (1, 'Why do we use pronouns?', ['To make sentences longer', 'To name a place', 'To describe a noun', 'To avoid repeating a noun'], 'D', 'Pronouns replace nouns so we do not repeat the same name again and again.'),
    ],
    'Food, Diet & Human Health': [
        (1, 'Which foods mainly give us energy?', ['Dal and eggs', 'Roti and rice', 'Oranges and guavas', 'Oil and ghee only'], 'B', 'Roti and rice contain carbohydrates, which give the body energy.'),
        (1, 'What do proteins from dal, eggs and milk do?', ['Build and repair the body', 'Make food sweet', 'Replace drinking water', 'Give only vitamins'], 'A', 'Proteins build and repair the body and help us grow.'),
        (1, 'Which fruit is rich in vitamin C?', ['Potato', 'Rice', 'Orange', 'Wheat'], 'C', 'Oranges and guavas are rich in vitamin C.'),
        (1, 'Which habit helps keep germs away from food?', ['Eating with dirty hands', 'Drinking fizzy drinks daily', 'Eating stale food', 'Washing hands before eating'], 'D', 'Washing hands before eating helps keep germs away.'),
    ],
    'Urdu Kahani aur Sabaq': [
        (1, 'What are the people in a story called?', ['Sabaq', 'Kirdar', 'Khulasa', 'Mazmoon'], 'B', 'The characters in a story are called kirdar.'),
        (1, 'What lesson does the story of the honest woodcutter teach?', ['Honesty is the best way', 'Sleeping is good', 'Running fast always wins', 'Never work hard'], 'A', 'The woodcutter was rewarded for telling the truth, so honesty is the lesson.'),
        (1, 'A story usually has which three parts?', ['Title, price and page', 'Question, answer and mark', 'Beginning, middle and end', 'Morning, noon and night only'], 'C', 'A story usually has a beginning, a middle and an end.'),
        (1, 'What is a summary of a story?', ['Copying every word', 'Writing only the title', 'Adding new events', 'Writing the main events in your own words'], 'D', 'A summary keeps only the main events, written in your own words.'),
    ],
    'Sindhi Adab: Kahaniyun aur Lok Kathaen': [
        (1, 'What are lok kathaen?', ['Folk tales', 'Maths sums', 'Newspaper reports', 'School timetables'], 'A', 'Lok kathaen are folk tales told by the people.'),
        (1, 'The tale of Umar Marvi teaches love for what?', ['Money', "One's homeland", 'Fame', 'Travel to far cities'], 'B', "Marvi's story teaches love for her homeland."),
        (1, 'In which book did Shah Abdul Latif Bhittai retell many folk tales in poetry?', ['Shah Jo Risalo', 'A maths textbook', 'A dictionary', 'A school register'], 'C', 'Shah Abdul Latif Bhittai retold folk tales in Shah Jo Risalo.'),
        (1, 'How did folk tales pass to the next generation before books?', ['Through television', 'Through mobile phones', 'Through printed newspapers', 'Elders told them to children'], 'D', 'Elders told the stories to children, who remembered and retold them.'),
    ],
    'The Life of the Prophet in Madinah': [
        (1, 'In which year did the Hijrah to Madinah take place?', ['570 CE', '622 CE', '632 CE', '750 CE'], 'B', 'The Hijrah took place in 622 CE, and the Islamic calendar begins from that year.'),
        (1, 'What was the first task in Madinah?', ['Building a market', 'Building a palace', 'Building Masjid-e-Nabawi', 'Building a fort'], 'C', 'Masjid-e-Nabawi was built as a place of prayer, learning and meeting.'),
        (1, 'Who were the Ansar?', ['The people of Madinah who helped the Muhajireen', 'Traders from Syria', 'Soldiers from Persia', 'Visitors from Abyssinia'], 'A', 'The Ansar were the people of Madinah who welcomed and helped the Muhajireen.'),
        (1, 'What did the Charter of Madinah help people do?', ['Trade with Makkah', 'Build bigger houses', 'Pay more tax', 'Live together in peace and protect the city'], 'D', 'The Charter helped all the people of Madinah live in peace and protect the city together.'),
    ],
    'Rivers, Mountains & Climate of Sindh': [
        (1, 'Which river flows through Sindh to the Arabian Sea?', ['Jhelum', 'Indus', 'Chenab', 'Ravi'], 'B', 'The Indus River flows through Sindh and falls into the Arabian Sea near Thatta.'),
        (1, 'Which mountains are in the west of Sindh?', ['Himalayas', 'Hindu Kush', 'Kirthar Mountains', 'Salt Range'], 'C', 'The Kirthar Mountains in the west separate Sindh from Balochistan.'),
        (1, 'What is in the east of Sindh?', ['Thar Desert', 'Arabian Sea', 'Kirthar Mountains', 'Mangrove forests'], 'A', 'The Thar Desert, where rain is very little, is in the east of Sindh.'),
        (1, 'In which months does most rain come to Sindh?', ['December and January', 'March and April', 'October and November', 'July and August'], 'D', 'Most rain comes in the monsoon months of July and August.'),
    ],
    'Input, Output & Storage Devices': [
        (1, 'Which of these is an input device?', ['Monitor', 'Keyboard', 'Printer', 'Speaker'], 'B', 'A keyboard sends data into the computer, so it is an input device.'),
        (1, 'Which device prints words and pictures on paper?', ['Scanner', 'Mouse', 'Printer', 'Microphone'], 'C', 'A printer is an output device that prints on paper.'),
        (1, 'Which device lets us carry homework from one computer to another?', ['USB flash drive', 'Monitor', 'Speaker', 'Keyboard'], 'A', 'A USB flash drive stores files so we can carry them between computers.'),
        (1, 'What happens to work held only in RAM when the computer is switched off?', ['It is printed automatically', 'It moves to the monitor', 'It is saved forever', 'It is lost if not saved to storage'], 'D', 'RAM holds work only while the computer is on, so files must be saved to storage.'),
    ],
    'Saving Water & Caring for Nature': [
        (1, 'Why is saving water important in much of Sindh?', ['Rain is very heavy all year', 'Rain is little and canal water is limited', 'Water is never used for crops', 'Rivers never dry up'], 'B', 'Rain is little in much of Sindh and canal water does not reach every village all year.'),
        (1, 'Which habit saves water?', ['Leaving the tap running', 'Washing with a running hose', 'Closing the tap while brushing teeth', 'Ignoring a leaking pipe'], 'C', 'Closing the tap while brushing teeth saves a lot of water.'),
        (1, 'What can we do with water used to wash vegetables?', ['Give it to plants', 'Throw it in the street', 'Pour it into a canal with plastic', 'Waste it on the road'], 'A', 'Water used to wash vegetables can be given to plants instead of being wasted.'),
        (1, 'Why should we plant and protect trees like neem?', ['They use up all the water', 'They make the air dirty', 'They block canals', 'They give shade and clean air'], 'D', 'Trees like neem give shade and clean air and keep people healthy.'),
    ],
    'Percentage, Profit & Loss': [
        (2, 'What is 25% of 200 rupees?', ['25 rupees', '50 rupees', '75 rupees', '100 rupees'], 'B', '200 x 25 / 100 = 50 rupees.'),
        (2, 'A shirt costs 1,000 rupees and there is a 20% discount. How much do you pay?', ['800 rupees', '200 rupees', '980 rupees', '1,200 rupees'], 'A', '20% of 1,000 is 200, so you pay 1,000 - 200 = 800 rupees.'),
        (2, 'A shopkeeper buys mangoes for 40 rupees a kilo and sells them for 50 rupees. What is his profit?', ['90 rupees', '5 rupees', '10 rupees', '40 rupees'], 'C', 'Profit = selling price - cost price = 50 - 40 = 10 rupees.'),
        (2, 'When does a shopkeeper have a loss?', ['When he sells at the same price he bought', 'When he sells for more than the cost price', 'When he gives a discount of 0%', 'When he sells for less than the cost price'], 'D', 'Loss happens when the selling price is less than the cost price.'),
    ],
    'Active and Passive Voice: First Steps': [
        (2, 'Which sentence is in passive voice?', ['Ali writes a letter.', 'A letter is written by Ali.', 'Ali is writing a letter.', 'Write a letter, Ali.'], 'B', "In passive voice the subject receives the action: 'A letter is written by Ali.'"),
        (2, "What is the passive voice of 'She makes tea'?", ['Tea is made by her.', 'She is made by tea.', 'Tea makes her.', 'She made tea yesterday.'], 'A', "We use 'is' with the past participle 'made': 'Tea is made by her.'"),
        (2, "What is the past participle of 'write'?", ['wrote', 'writing', 'written', 'writes'], 'C', "The past participle of 'write' is 'written'."),
        (2, 'In active voice, who does the action?', ['The object', 'Nobody', 'The verb', 'The subject'], 'D', "In active voice, the subject does the action, as in 'Ali writes a letter.'"),
    ],
    'Human Digestive & Respiratory Systems': [
        (2, 'Where does digestion of food begin?', ['In the stomach', 'In the mouth', 'In the small intestine', 'In the lungs'], 'B', 'Digestion begins in the mouth, where teeth chew food and saliva makes it soft.'),
        (2, 'In which part are nutrients absorbed into the blood?', ['Large intestine', 'Oesophagus', 'Small intestine', 'Windpipe'], 'C', 'Tiny finger-like parts in the small intestine absorb nutrients into the blood.'),
        (2, 'Where does oxygen pass from the air into the blood?', ['In the alveoli of the lungs', 'In the stomach', 'In the nose', 'In the diaphragm'], 'A', 'Oxygen passes into the blood in the tiny air sacs called alveoli.'),
        (2, 'What is the diaphragm?', ['A tube carrying food', 'A juice in the stomach', 'A bone in the chest', 'A sheet of muscle below the lungs that helps us breathe'], 'D', 'The diaphragm moves up and down to help us breathe in and out.'),
    ],
    'Urdu Grammar: Muhavare aur Kahawaten': [
        (2, "What does the muhavara 'aankhon ka tara' mean?", ['A star in the sky', 'A very dear and loved person', 'A person with weak eyes', 'A bright lamp'], 'B', "'Aankhon ka tara' means a very dear and loved person, not a real star."),
        (2, 'What is a muhavara?', ['A long story', 'A poem of two lines', 'Words whose meaning is different from their plain meaning', 'The name of a book'], 'C', 'In a muhavara, the meaning is different from the plain meaning of each word.'),
        (2, "What does the kahawat 'Ek aur ek gyarah' teach us?", ['Unity makes us strong', 'Maths is difficult', 'Always count your money', 'Eleven is a lucky number'], 'A', "'Ek aur ek gyarah' teaches that unity makes us strong."),
        (2, "What does 'Jaisi karni, waisi bharni' mean?", ['Work hard in the fields', 'Rain comes after clouds', 'Share food with guests', 'We get the result of our own actions'], 'D', 'It means we get the result of our own actions, good or bad.'),
    ],
    'Sachal Sarmast aur Sindhi Sufi Shairi': [
        (2, 'Where was Sachal Sarmast born?', ['In Karachi', 'In Daraza, near Khairpur', 'In Lahore', 'In Hyderabad'], 'B', 'Sachal Sarmast was born in the village of Daraza, near Khairpur.'),
        (2, 'In which languages did Sachal Sarmast write poetry?', ['Only in English', 'Only in Arabic', 'In Sindhi, Saraiki, Urdu and Persian', 'Only in Punjabi'], 'C', 'He wrote poetry in Sindhi, Saraiki, Urdu and Persian.'),
        (2, "What is the main message of Sachal Sarmast's poetry?", ['Love, peace and tolerance', 'Fighting with neighbours', 'Collecting wealth', 'Travelling to far countries'], 'A', 'His poetry teaches love, peace and tolerance for all human beings.'),
        (2, "Why was he called 'Sachal'?", ['Because he was a farmer', 'Because he lived near a river', 'Because he was very rich', 'Because he always spoke the truth'], 'D', "People called him 'Sachal' because he always spoke the truth."),
    ],
    'Akhlaq: Sachai, Amanat aur Sabr': [
        (2, "What does 'Al-Amin' mean?", ['The strong one', 'The trustworthy one', 'The rich one', 'The brave one'], 'B', "'Al-Amin' means the trustworthy one."),
        (2, 'Your friend gives you his book to keep for a day. What does amanat require?', ['Keep it for yourself', 'Give it to someone else', 'Return it safely and on time', 'Hide it at home'], 'C', "Amanat means keeping another person's thing safe and returning it honestly."),
        (2, 'Which action shows sabr?', ['Shouting when a lesson is hard', 'Giving up at once', 'Blaming others for a mistake', 'Staying calm and continuing to try in difficulty'], 'D', 'Sabr means staying calm and strong in difficulty instead of giving up.'),
        (2, 'Why do people respect a truthful person?', ['Because they can trust him', 'Because he is always rich', 'Because he speaks loudly', 'Because he never goes to school'], 'A', 'People trust and respect a person who speaks the truth.'),
    ],
    'The People & Cultures of Pakistan': [
        (2, 'What is the national language of Pakistan?', ['Sindhi', 'Punjabi', 'Urdu', 'Pashto'], 'C', 'Urdu is the national language and joins all Pakistanis together.'),
        (2, 'Ajrak and the Sindhi topi are famous in which province?', ['Punjab', 'Sindh', 'Balochistan', 'Gilgit-Baltistan'], 'B', 'The colourful ajrak and Sindhi topi belong to Sindh.'),
        (2, 'Pashto is widely spoken in which province?', ['Sindh', 'Punjab', 'Azad Jammu and Kashmir', 'Khyber Pakhtunkhwa'], 'D', 'Pashto is widely spoken in Khyber Pakhtunkhwa.'),
        (2, "What does 'unity in diversity' mean?", ['Everyone must speak one language only', 'We are different in culture yet one nation', 'Every province should live separately', 'Only one dress should be worn'], 'B', 'We differ in language and culture, yet we are one nation.'),
    ],
    'Internet, Email & Online Safety': [
        (2, 'What is the internet?', ['A single computer', 'A type of mobile phone', 'A huge network connecting computers all over the world', 'A program for drawing'], 'C', 'The internet connects computers all over the world.'),
        (2, 'Which sign is present in every email address?', ['#', '@', '%', '&'], 'B', 'Every email address has the @ sign, like ali.student@example.com.'),
        (2, 'What should you do with your password and OTP code?', ['Share them with friends', 'Write them on the classroom wall', 'Tell them to anyone who asks', 'Keep them secret and never share them'], 'D', 'Passwords and OTP codes must always be kept secret.'),
        (2, 'A stranger online asks for your photo and home address. What should you do?', ['Send both at once', 'Tell a parent or teacher and not send them', 'Ask the stranger for money', 'Invite the stranger home'], 'B', 'Never send your photo or address to strangers; tell a parent or teacher.'),
    ],
    'Money Skills: Budget & Saving': [
        (2, 'Which of these is a need?', ['A new toy', 'Extra sweets', 'School books', 'A video game'], 'C', 'School books are a need; toys and sweets are wants.'),
        (2, 'What is a budget?', ['A bag for keeping money', 'A simple plan showing money coming in and going out', 'A loan from a shopkeeper', 'A list of toys'], 'B', 'A budget is a plan for how much money comes in and how much goes out.'),
        (2, 'Why is saving money useful?', ['It helps in an emergency and to reach goals', 'It makes money disappear', 'It is only for rich people', 'It stops us from studying'], 'A', 'Saved money helps in emergencies and in reaching goals like buying a bicycle.'),
        (2, 'Ali gets 500 rupees pocket money and saves 150 rupees. How much does he spend or keep for other uses?', ['150 rupees', '500 rupees', '650 rupees', '350 rupees'], 'D', '500 - 150 = 350 rupees remain for other uses.'),
    ],
    'Sets, Functions & Graphs': [
        (2, 'Which of these is the set of English vowels?', ['{a, b, c, d, e}', '{a, e, i, o, u}', '{1, 2, 3, 4, 5}', '{x, y, z}'], 'B', 'The vowels are a, e, i, o, u.'),
        (2, 'If f(x) = 2x + 3, what is f(4)?', ['9', '10', '11', '14'], 'C', 'f(4) = 2 × 4 + 3 = 11.'),
        (2, 'What does a function give for every input?', ['Exactly one output', 'Two outputs', 'No output', 'A random output'], 'A', 'A function gives exactly one output for every input.'),
        (2, 'For the point (2, 7) on graph paper, how do you plot it?', ['Move up 2, then right 7', 'Move left 2, then down 7', 'Move right 7, then up 2', 'Move right 2, then up 7'], 'D', 'First move right for x (2), then up for y (7).'),
    ],
    'Essay, Dialogue & Debate Writing': [
        (2, 'What are the three parts of a good essay?', ['Title, picture and price', 'Introduction, body paragraphs and conclusion', 'Question, answer and marks', 'Beginning, middle and song'], 'B', 'An essay has an introduction, body paragraphs and a conclusion.'),
        (2, "In a dialogue, what is written before each person's words?", ['The page number', 'The date', "The speaker's name and a colon", 'A drawing'], 'C', "Write the speaker's name, then a colon, then their words."),
        (2, 'How many main ideas should each body paragraph of an essay have?', ['One main idea', 'Five main ideas', 'No main idea', 'As many as possible'], 'A', 'Write one main idea in each paragraph.'),
        (2, 'What should a good debater do?', ['Shout at the other side', 'Make fun of others', 'Refuse to listen', 'Give reasons and answer politely'], 'D', 'Good debaters use facts, listen, and answer politely.'),
    ],
    'Atoms and Elements: First Steps': [
        (2, 'What is at the centre of an atom?', ['An electron', 'The nucleus', 'A molecule', 'A compound'], 'B', 'The nucleus is at the centre and contains protons and neutrons.'),
        (2, 'What is the symbol for iron?', ['Ir', 'In', 'Fe', 'Au'], 'C', 'The symbol for iron is Fe; Au is gold.'),
        (2, 'What decides which element an atom is?', ['Its colour', 'Its size', 'The number of neutrons only', 'The number of protons'], 'D', 'The number of protons is the atomic number and decides the element.'),
        (2, 'What is an element?', ['A pure substance made of only one kind of atom', 'A mixture of many substances', 'Anything found in a bazaar', 'Water mixed with salt'], 'A', 'An element is made of only one kind of atom, like oxygen or carbon.'),
    ],
    'Urdu Grammar: Tarkeeb-e-Nahvi': [
        (2, "In the sentence 'Ahmed school gaya', what is 'Ahmed'?", ['Musnad ilaih', 'Musnad', 'Sifat', 'Harf'], 'A', 'Ahmed is the person we talk about, so he is the musnad ilaih.'),
        (2, "Which word is a sifat in 'meetha aam'?", ['Aam', 'Meetha', 'Both words', 'Neither word'], 'B', 'Meetha describes the mango, so it is the sifat.'),
        (2, 'Which of these is a fail (action word)?', ['Kitaab', 'Gaon', 'Parhna', 'Ustad'], 'C', 'Parhna is an action, so it is a fail.'),
        (2, 'What does tarkeeb-e-nahvi mean?', ['Writing a poem', 'Memorising a story', 'Drawing a picture', "Breaking a sentence into its parts to understand each word's job"], 'D', 'Tarkeeb-e-nahvi breaks a sentence into parts to show how each word works.'),
    ],
    'Sindhi Grammar: Fail ja Qism': [
        (2, 'In Sindhi grammar, what is a fail?', ['A naming word', 'An action word', 'A describing word', 'A joining word'], 'B', 'Fail is the action word, like parhan or khedan.'),
        (2, 'Which sentence is in Fail-e-Mazi (past)?', ['Maan kitaab parhaan tho', 'Maan kitaab parhandus', 'Maan kitaab parhi', 'Maan kitaab parhan'], 'C', "'Maan kitaab parhi' tells about the past."),
        (2, 'What does Fail-e-Mustaqbil tell about?', ['The future', 'The past', 'The present', 'A place'], 'A', 'Fail-e-Mustaqbil tells about the future.'),
        (2, "In 'Bar ball kheday tho', why is the fail muta'addi?", ['It has no object', 'It is in the past', 'It is a question', "It needs an object, 'ball'"], 'D', "A muta'addi fail needs an object; here the object is ball."),
    ],
    'The Muslim Scientists & Their Discoveries': [
        (2, 'Which Muslim scientist is linked with algebra and the word algorithm?', ['Ibn Sina', 'Al-Khwarizmi', 'Al-Biruni', 'Jabir ibn Hayyan'], 'B', "Al-Khwarizmi wrote on algebra, and 'algorithm' comes from his name."),
        (2, 'What did Ibn al-Haytham show about seeing?', ['Light goes out of our eyes', 'We see only in darkness', 'Light enters our eyes', 'Eyes make their own light'], 'C', 'He showed we see because light enters our eyes.'),
        (2, 'Who wrote Al-Qanun fi al-Tibb, The Canon of Medicine?', ['Ibn Sina', 'Al-Khwarizmi', 'Ibn al-Haytham', 'Jabir ibn Hayyan'], 'A', 'Ibn Sina wrote The Canon of Medicine.'),
        (2, 'Jabir ibn Hayyan is known for work in which science?', ['Astronomy only', 'Geography only', 'Poetry', 'Chemistry'], 'D', 'Jabir ibn Hayyan is known for chemistry and distillation.'),
    ],
    "Pakistan's Economy: Farming & Industry": [
        (2, 'Which river and its canals give water for irrigation in Pakistan?', ['The Ravi only', 'The Indus River', 'The Kabul River only', 'The sea'], 'B', 'The Indus River and its canals give irrigation water.'),
        (2, "What does 'export' mean?", ['Buying from another country', 'Growing crops', 'Selling goods to other countries', 'Making cloth at home'], 'C', 'Exports are goods sold to other countries.'),
        (2, "Which of these is among Pakistan's biggest exports?", ['Textiles — cloth and garments', 'Snow', 'Petrol from Sindh villages', 'Computers made in villages'], 'A', "Textiles are among Pakistan's biggest exports."),
        (2, 'How do farming and industry help each other?', ['They never meet', 'Farms close factories', 'Factories stop farming', 'Farms supply cotton and sugarcane; factories supply fertiliser and machines'], 'D', 'Farms supply raw material and factories supply fertiliser, tools and machines.'),
    ],
    'Programming Basics: Variables & Loops': [
        (2, 'What is a variable in programming?', ['A labelled box that stores a value that can change', 'A computer screen', 'A type of keyboard', 'A mistake in a program'], 'A', 'A variable is like a labelled box storing a changeable value.'),
        (2, 'If score = 10 and then score = score + 5, what is score now?', ['10', '15', '5', '50'], 'B', '10 + 5 = 15.'),
        (2, 'What does a loop do?', ['Deletes the program', 'Turns off the computer', 'Repeats instructions many times', 'Draws a picture only'], 'C', 'A loop repeats instructions without writing them again.'),
        (2, 'What is a bug in programming?', ['An insect in the computer', 'A correct answer', 'A type of variable', 'A mistake in a program'], 'D', 'Bugs are mistakes that programmers test for and fix.'),
    ],
    'Communication & Teamwork': [
        (2, 'What are the two parts of good communication?', ['Speaking clearly and listening carefully', 'Shouting and interrupting', 'Writing fast and running', 'Talking and ignoring'], 'A', 'Good communication is clear speaking and careful listening.'),
        (2, 'In a school group project, what should a team do with the work?', ['Give all work to one student', 'Divide the work fairly', 'Wait until the last day', 'Let no one present'], 'B', 'Divide the work fairly so everyone has a part.'),
        (2, 'What is the best way to solve a disagreement in a team?', ['Blame others', 'Shout loudly', 'Listen to each side and decide together', 'Leave the team at once'], 'C', 'Listen calmly and decide together what is best for the team.'),
        (2, 'Why is a cricket team a good example of teamwork?', ['Only one player matters', 'Everyone does the same job', 'No one needs to practise', 'Players have different jobs but a shared goal'], 'D', 'Batsman, bowler and fielder have different jobs for one shared goal.'),
    ],
}
