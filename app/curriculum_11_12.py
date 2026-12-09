"""Curriculum: Classes 11-12 (Intermediate / FSc Pre-Medical & Pre-Engineering
flavour), 8 subjects per class (16 lessons, 64 questions).

Difficulty 3, following the existing convention. Content is real Pakistan
National Curriculum / Sindh Textbook Board material for the Intermediate
examinations, written in simple English with a short Urdu line at the end.
"""
# subject, level, title, second-language title, body
LESSONS_11_12 = [
    ("Physics", 11, "Vectors & Projectile Motion", "ویکٹر اور پرتابی حرکت",
     "A scalar has only size (magnitude): mass, speed, time, temperature. A vector has size and direction: "
     "displacement, velocity, acceleration, force. A vector is written with an arrow over its letter, and two vectors "
     "are added by putting them head-to-tail — the sum is the arrow from the start of the first to the end of the second.\n\n"
     "A projectile is an object thrown into the air that moves under gravity alone, like a cricket ball or a stone. "
     "Its motion has two parts: horizontal motion at steady speed, and vertical motion that speeds up as it falls. "
     "The two parts are independent — that is why a bullet fired sideways and a ball dropped from the same height hit the ground together.\n\n"
     "The path of a projectile is a parabola. Its range (how far it goes) is greatest when it is launched at 45° "
     "to the ground. The time of flight depends only on the vertical part: t = 2u·sinθ / g, where u is the launch speed and g is 9.8 m/s².\n\n"
     "Urdu: اسکیلر میں صرف مقدار ہوتی ہے، ویکٹر میں مقدار اور سمت دونوں۔ پرتابی حرکت کا راستہ پیرابولا ہوتا ہے۔"),
    ("Chemistry", 11, "Stoichiometry & Chemical Bonding", "اسٹائیکیومیٹری اور کیمیائی بانڈ",
     "Stoichiometry is the maths of chemical reactions: how much of each substance reacts and is made. "
     "One mole of any substance has 6.02 × 10²³ particles (Avogadro's number) and weighs as many grams as its "
     "relative atomic mass. So 1 mole of carbon weighs 12 g, and 1 mole of water (H2O) weighs 18 g.\n\n"
     "To find how much product a reaction makes, write the balanced equation and compare the moles. "
     "For 2H2 + O2 → 2H2O, 4 g of hydrogen reacts with 32 g of oxygen to make 36 g of water. "
     "The reactant that runs out first is the limiting reactant — it decides how much product can form.\n\n"
     "Atoms bond to become stable. An ionic bond forms when one atom gives electrons to another — sodium gives one "
     "electron to chlorine to make NaCl. A covalent bond forms when atoms share electrons — two hydrogen atoms share "
     "with oxygen in water. A metallic bond holds metal atoms together in a 'sea' of shared electrons, which is why metals conduct electricity.\n\n"
     "Urdu: ایک مول میں 6.02 × 10²³ ذرات ہوتے ہیں۔ آئنی بانڈ میں الیکٹران دیے جاتے ہیں، ہم بانڈ میں بانٹے جاتے ہیں۔"),
    ("Biology", 11, "Human Physiology: Digestion & Blood Circulation", "انسانی فعلیات: ہضم اور دوران خون",
     "Digestion breaks food into small molecules the body can absorb. It starts in the mouth, where teeth cut food "
     "and saliva begins to break down starch. In the stomach, acid and enzymes break down proteins. "
     "Most digestion and absorption happen in the small intestine, helped by bile from the liver and enzymes from the pancreas.\n\n"
     "The absorbed food travels in the blood to the cells, where respiration releases its energy. "
     "Undigested food passes into the large intestine, where water is absorbed, and the rest leaves the body as waste.\n\n"
     "Blood circulation is driven by the heart, a double pump with four chambers. The right side pumps blood to the lungs "
     "to pick up oxygen; the left side pumps oxygen-rich blood to the whole body. Arteries carry blood away from the heart, "
     "veins carry it back, and tiny capillaries let oxygen and food pass into the tissues. A healthy adult heart beats about 72 times a minute.\n\n"
     "Urdu: ہضم منہ سے شروع ہوتا ہے اور چھوٹی آنت میں مکمل ہوتا ہے۔ دل خون کو پھیپھڑوں اور جسم تک پمپ کرتا ہے۔"),
    ("Maths", 11, "Functions, Limits & Differentiation", "فنکشن، حد اور تفریق",
     "A function is a rule that gives each input exactly one output, written y = f(x). "
     "For f(x) = 2x + 3, f(4) = 11. The set of inputs is the domain; the set of outputs is the range. "
     "A graph is a function only if every vertical line cuts it at most once — the vertical line test.\n\n"
     "A limit describes what a function approaches as x gets close to a value. The limit of (x² − 1)/(x − 1) "
     "as x approaches 1 is 2, even though the function is not defined at x = 1 itself. Limits are the foundation of calculus.\n\n"
     "Differentiation finds the rate of change — the slope of a curve. The derivative of xⁿ is n·xⁿ⁻¹, so the derivative "
     "of x² is 2x. The derivative of a constant is zero. Differentiation tells us, for example, how fast a car is "
     "going at one instant, or where a curve reaches its highest point.\n\n"
     "Urdu: فنکشن ہر ان پٹ کو ایک آؤٹ پٹ دیتا ہے۔ تفریق کسی منحنی کی ڈھلان بتاتی ہے۔"),
    ("English", 11, "Advanced Composition & Rhetoric", "اعلیٰ مضمون نویسی اور بلاغت",
     "Advanced composition means writing that is clear, organised and persuasive. Every paragraph has one main idea, "
     "stated in its first sentence (the topic sentence), then supported with facts, examples or reasons. "
     "Linking words — however, therefore, moreover, on the other hand — join ideas smoothly so the reader never gets lost.\n\n"
     "Rhetoric is the art of persuading with words. The three appeals are ethos (trust in the speaker), pathos "
     "(feeling in the listener) and logos (logic and facts). A good speech uses all three: 'I have taught here for twenty years' "
     "(ethos), 'Think of your children's future' (pathos), 'Our results rose by 20% last year' (logos).\n\n"
     "Common figures of speech to know: simile ('brave as a lion'), metaphor ('he is a lion'), personification "
     "('the wind whispered'), and alliteration ('sweet silent sleep'). In the exam, identify the figure and explain its effect in one line.\n\n"
     "Urdu: اچھے مضمون میں ہر پیراگراف کا ایک مرکزی خیال ہوتا ہے۔ بلاغت الفاظ سے قائل کرنے کا فن ہے۔"),
    ("Urdu", 11, "Classical Urdu Literature", "کلاسیکی اردو ادب",
     "Classical Urdu literature begins in the Deccan and Delhi in the 1700s. Wali Dakkani (1667–1707) is called "
     "the father of Urdu poetry — he brought Persian themes into simple Urdu ghazals. In Delhi, Mir Taqi Mir and "
     "Mirza Ghalib raised the ghazal to its highest art.\n\n"
     "The Lucknow school, led by poets like Mir Anees, made the marsiya (مرثیہ, elegy) great — long poems mourning "
     "the martyrs of Karbala, recited with deep feeling. Mir Anees is still called the greatest marsiya writer of Urdu.\n\n"
     "In prose, the dastan (داستان) — long romantic tales like Bagh-o-Bahar — entertained Delhi and Lucknow for generations. "
     "Later, Sir Syed Ahmed Khan's plain, clear prose began modern Urdu nasr, and the novel took root with "
     "Deputy Nazir Ahmed's 'Mirat-ul-Uroos' (1869), the first famous Urdu novel.\n\n"
     "Urdu: ولی دکنی اردو شاعری کے باپ کہلاتے ہیں۔ میر انیس مرثیے کے سب سے بڑے شاعر ہیں۔"),
    ("Pakistan Studies", 11, "Pakistan's Foreign Policy & Economy", "پاکستان کی خارجہ پالیسی اور معیشت",
     "Foreign policy is how a country deals with other countries. Pakistan's foreign policy rests on a few principles: "
     "friendship with all, especially Muslim countries; respect for the sovereignty of others; and support for the right "
     "of peoples (like Kashmiris and Palestinians) to decide their own future. Pakistan is a member of the United Nations, "
     "the OIC and the Commonwealth.\n\n"
     "Pakistan's most important relationships are with China — the China-Pakistan Economic Corridor (CPEC), started in 2013, "
     "builds roads, ports and power plants — and with its neighbours, including Afghanistan, Iran and India. "
     "The Kashmir dispute, unresolved since 1947, remains the central issue with India.\n\n"
     "Pakistan's economy is based on agriculture (cotton, wheat, rice, sugarcane), textiles (the biggest export), "
     "and remittances sent home by Pakistanis working abroad. The biggest economic challenges are a shortage of "
     "foreign exchange, energy shortfalls, and a narrow tax base — too few people pay taxes.\n\n"
     "Urdu: پاکستان کی خارجہ پالیسی دوستی اور خودمختاری کے احترام پر مبنی ہے۔ سی پیک 2013 میں شروع ہوا۔"),
    ("Computer Science", 11, "Data Structures & Algorithms", "ڈیٹا اسٹرکچر اور الگورتھم",
     "A data structure is a way of organising data so it can be used well. An array stores items in a row, each with "
     "an index number — fast to read, slow to insert in the middle. A stack works like a pile of plates: last in, "
     "first out (LIFO) — the undo button in a program uses a stack. A queue works like a line at a shop: first in, "
     "first out (FIFO) — printers use queues.\n\n"
     "An algorithm is a step-by-step method for solving a problem. Linear search checks each item one by one — "
     "simple but slow for big lists. Binary search, on a sorted list, cuts the list in half each time — much faster. "
     "Searching a million-item sorted list takes at most 20 steps with binary search.\n\n"
     "Sorting puts data in order. Bubble sort compares neighbours and swaps them, again and again — easy to understand, "
     "slow for large data. Choosing the right structure and the right algorithm is what makes a program fast, and it is "
     "a favourite topic in programming interviews and exams.\n\n"
     "Urdu: اسٹیک آخری آیا پہلے نکلا، قطار پہلا آیا پہلے نکلا۔ بائنری سرچ فہرست کو آدھا کرتی جاتی ہے۔"),
    ("Physics", 12, "Electric Fields, Capacitors & Current", "برقی میدان، کیپیسٹر اور کرنٹ",
     "An electric field is the region around a charge where another charge feels a force. "
     "The field strength E at a distance r from a point charge Q is E = kQ/r², where k is 9 × 10⁹ N·m²/C². "
     "Field lines point away from positive charges and towards negative charges, and they never cross each other.\n\n"
     "A capacitor stores charge. It is two metal plates separated by an insulator (dielectric). "
     "Its capacitance is C = Q/V, measured in farads (F). A bigger plate area or a smaller gap gives a bigger capacitance. "
     "Capacitors smooth the output of power supplies, store energy in camera flashes, and tune radios.\n\n"
     "Current electricity in metals is the flow of free electrons. The drift velocity of electrons is very slow — "
     "millimetres per second — but the electric signal travels almost at the speed of light, which is why a bulb "
     "lights the instant you switch it on. Resistance rises with temperature in metals, because hotter atoms vibrate more and block the electrons.\n\n"
     "Urdu: برقی میدان چارج کے گرد وہ علاقہ ہے جہاں قوت محسوس ہوتی ہے۔ کیپیسٹر چارج محفوظ کرتا ہے۔"),
    ("Chemistry", 12, "Organic Chemistry: Hydrocarbons", "نامیاتی کیمیا: ہائیڈرو کاربن",
     "Organic chemistry is the chemistry of carbon compounds. Carbon is special because each atom can form four bonds "
     "and can join to other carbon atoms in long chains and rings — that is why there are millions of organic compounds, "
     "from fuels to medicines to plastics.\n\n"
     "Hydrocarbons contain only carbon and hydrogen. Alkanes (methane CH4, ethane C2H6) have only single bonds and are "
     "saturated. Alkenes (ethene C2H4) have a double bond and are unsaturated — they can add bromine water, turning its "
     "orange colour clear, which is a test for a double bond. Alkynes have a triple bond.\n\n"
     "When hydrocarbons burn completely in oxygen they make carbon dioxide and water, releasing heat — this is why "
     "natural gas (mostly methane) is used as a fuel. Incomplete burning makes carbon monoxide, a poisonous gas, "
     "and soot. Functional groups, like –OH in alcohols and –COOH in carboxylic acids, give each family its own reactions.\n\n"
     "Urdu: نامیاتی کیمیا کاربن کے مرکبات کی کیمیا ہے۔ الکین میں دوہرا بانڈ ہوتا ہے اور وہ برومین پانی کا رنگ ختم کرتا ہے۔"),
    ("Biology", 12, "Biotechnology & Human Health", "بائیو ٹیکنالوجی اور انسانی صحت",
     "Biotechnology uses living things to make useful products. Fermentation is the oldest example: yeast makes bread "
     "rise and turns sugar into alcohol. Modern biotechnology uses genetic engineering — cutting and joining DNA — "
     "to make medicines like insulin for diabetes, which is now made by bacteria carrying the human insulin gene.\n\n"
     "Vaccines protect us by training the immune system. A vaccine contains a weakened or dead germ, or a part of it; "
     "the body learns to recognise it and makes antibodies, so the real disease cannot take hold. "
     "Pakistan's immunisation programme (EPI) gives children vaccines against polio, measles, tuberculosis and hepatitis.\n\n"
     "Health also depends on clean water, good food and hygiene. Water-borne diseases like cholera and typhoid spread "
     "through dirty water; boiling water and washing hands stop them. Biotechnology also helps farming: "
     "genetically improved crops can resist pests and grow with less water.\n\n"
     "Urdu: بائیو ٹیکنالوجی جانداروں سے مفید مصنوعات بناتی ہے۔ ویکسین مدافعتی نظام کو تربیت دیتی ہے۔"),
    ("Maths", 12, "Integration & Its Applications", "تکامل اور اس کے استعمالات",
     "Integration is the reverse of differentiation. If the derivative of x² is 2x, then the integral of 2x is x² + C, "
     "where C is a constant. The basic rule: the integral of xⁿ is xⁿ⁺¹/(n+1) + C. So the integral of x³ is x⁴/4 + C.\n\n"
     "A definite integral, from a to b, gives the exact area under a curve between those two points. "
     "The area under y = x from 0 to 2 is a triangle of area 2 — and the integral ∫₀² x dx = [x²/2]₀² = 2 agrees.\n\n"
     "Integration has real uses: finding the distance travelled from a speed graph, the volume of a solid made by "
     "rotating a curve, and the total amount from a rate of change. Engineers use it to find the area of irregular "
     "shapes, and economists use it to find total cost from marginal cost.\n\n"
     "Urdu: تکامل تفریق کا الٹ ہے۔ معین تکامل منحنی کے نیچے رقبہ دیتا ہے۔"),
    ("English", 12, "Literature: Poetry & Prose Analysis", "ادب: شاعری اور نثر کا تجزیہ",
     "Analysing a poem means looking at what it says and how it says it. First, read for the literal meaning: "
     "who is speaking, and what is happening? Then look at the theme — the big idea, like love, death, nature or freedom. "
     "Then study the poet's tools: imagery (word pictures), rhyme and rhythm, and figures of speech.\n\n"
     "William Wordsworth's 'Daffodils' is a favourite board poem: the poet, lonely as a cloud, sees a crowd of "
     "golden daffodils beside a lake, and their memory later fills his heart with pleasure — 'the bliss of solitude'. "
     "The poem's theme is that nature heals and cheers the human heart.\n\n"
     "Prose analysis is the same skill applied to a passage: find the main idea, the author's tone (serious, humorous, angry), "
     "and the evidence the author uses. In the exam, quote one short line from the text to support each point you make, "
     "and write in your own words — never copy whole paragraphs.\n\n"
     "Urdu: شعر کا تجزیہ معنی، موضوع اور شاعر کے اوزاروں کو دیکھتا ہے۔ 'ڈیفوڈلز' میں فطرت دل کو خوش کرتی ہے۔"),
    ("Urdu", 12, "Urdu Adab: Afsana aur Drama", "اردو ادب: افسانہ اور ڈراما",
     "The afsana (افسانہ, short story) is the most popular form of modern Urdu nasr. It tells one complete story "
     "in a few pages, with a few characters and one strong idea. Premchand (1880–1936), who wrote in both Urdu and Hindi, "
     "is the master of the afsana: his stories like 'Kafan' and 'Namak ka Daroga' show the lives of poor farmers with honesty and pity.\n\n"
     "Saadat Hasan Manto (1912–1955) wrote afsane that shocked his time — short, sharp stories about Partition and "
     "ordinary people, like 'Toba Tek Singh'. Ismat Chughtai wrote boldly about women's lives. "
     "A good afsana has a clear plot, living characters, and an ending that makes the reader think.\n\n"
     "Urdu drama (ڈراما) grew on stage and radio: Agha Hashar Kashmiri wrote famous stage plays, and later "
     "television dramas brought Urdu storytelling into every home. In the exam, you may be asked to summarise an afsana "
     "or to explain its central idea (markazi khayal, مرکزی خیال) in your own words.\n\n"
     "Urdu: افسانہ ایک مکمل کہانی چند صفحوں میں بتاتا ہے۔ پریم چند افسانے کے استاد ہیں۔"),
    ("Pakistan Studies", 12, "Pakistan Since 1947: Challenges & Progress", "1947 سے پاکستان: چیلنجز اور ترقی",
     "At independence in 1947, Pakistan faced enormous problems: millions of refugees to settle, almost no industry, "
     "a shortage of trained officers, and the division of assets with India. The new state also had to build "
     "its capital, its army and its administration from almost nothing — yet it survived, and that itself was an achievement.\n\n"
     "Pakistan's progress since then is real: the Indus Waters Treaty (1960) secured water for farming; "
     "the Mangla and Tarbela dams gave water and electricity; the Green Revolution of the 1960s raised wheat and rice output; "
     "and the nuclear programme, completed in 1998, made Pakistan's defence secure.\n\n"
     "The challenges remain: a growing population, water shortage, energy shortfalls, and the need for better education "
     "and health for all. The lesson of 1947 is that Pakistan's greatest strength has always been its people — "
     "their hard work, their faith and their willingness to sacrifice for the country.\n\n"
     "Urdu: 1947 میں پاکستان کو بے شمار مسائل کا سامنا تھا۔ منگلا اور تربیلا ڈیموں نے پانی اور بجلی دی۔"),
    ("Computer Science", 12, "Databases & Computer Networks", "ڈیٹا بیس اور کمپیوٹر نیٹ ورک",
     "A database management system (DBMS) is software that stores and manages data: MySQL, Oracle and SQLite are examples. "
     "Data is stored in tables, linked by keys: a primary key identifies each row uniquely (like a student roll number), "
     "and a foreign key links one table to another (a marks table points to the student table by roll number).\n\n"
     "SQL (Structured Query Language) is the language of databases. SELECT * FROM students WHERE class = 10; "
     "finds all Class 10 students. INSERT adds a row, UPDATE changes one, and DELETE removes one. "
     "Good database design removes repeated data (normalisation), so a student's name is stored once, not in every table.\n\n"
     "A computer network connects computers to share data. A LAN connects computers in one building; a WAN, like the "
     "internet, connects networks across the world. The internet runs on the TCP/IP protocol, and every device has an "
     "IP address. A router joins networks together, and a firewall blocks unwanted traffic to keep a network safe.\n\n"
     "Urdu: پرائمری کی وہ کلید ہے جو ہر قطار کو منفرد بناتی ہے۔ SQL ڈیٹا بیس کی زبان ہے۔ انٹرنیٹ TCP/IP پر چلتا ہے۔"),
]

# title -> list of (difficulty, question, [A, B, C, D], correct, explanation)
QUESTIONS_11_12 = {
    "Vectors & Projectile Motion": [
        (3, "Which one is a vector?", ["Mass", "Speed", "Force", "Temperature"], "C", "Force has size and direction — it is a vector. Mass, speed and temperature are scalars."),
        (3, "How are two vectors added?", ["By multiplying them", "Head-to-tail: the sum goes from the start of the first to the end of the second", "By subtracting them", "They cannot be added"], "B", "Vectors add head-to-tail."),
        (3, "At what angle is the range of a projectile greatest?", ["30°", "45°", "60°", "90°"], "B", "The range is greatest at a 45° launch angle."),
        (3, "What is the path of a projectile?", ["A straight line", "A circle", "A parabola", "A square"], "C", "A projectile follows a parabolic path."),
    ],
    "Stoichiometry & Chemical Bonding": [
        (3, "How many particles are in one mole?", ["6.02 × 10²³", "6.02 × 10²²", "1.6 × 10⁻¹⁹", "9.0 × 10⁹"], "A", "One mole has Avogadro's number of particles: 6.02 × 10²³."),
        (3, "What does 1 mole of water (H2O) weigh?", ["10 g", "16 g", "18 g", "20 g"], "C", "H2O = 2(1) + 16 = 18 g per mole."),
        (3, "In 2H2 + O2 → 2H2O, how much water is made from 4 g of hydrogen?", ["18 g", "32 g", "36 g", "40 g"], "C", "4 g H2 (2 moles) makes 2 moles of water = 36 g."),
        (3, "How does an ionic bond form?", ["Atoms share electrons", "One atom gives electrons to another", "Atoms melt together", "Atoms repel each other"], "B", "An ionic bond forms when one atom gives electrons to another, e.g. Na gives one to Cl."),
    ],
    "Human Physiology: Digestion & Blood Circulation": [
        (3, "Where does most digestion and absorption happen?", ["Stomach", "Small intestine", "Large intestine", "Mouth"], "B", "Most digestion and absorption happen in the small intestine."),
        (3, "Which organ makes bile?", ["Pancreas", "Liver", "Stomach", "Kidney"], "B", "Bile is made by the liver."),
        (3, "How many chambers does the human heart have?", ["Two", "Three", "Four", "Five"], "C", "The heart has four chambers — two atria and two ventricles."),
        (3, "What do arteries do?", ["Carry blood back to the heart", "Carry blood away from the heart", "Filter the blood", "Make blood cells"], "B", "Arteries carry blood away from the heart; veins carry it back."),
    ],
    "Functions, Limits & Differentiation": [
        (3, "For f(x) = 2x + 3, what is f(4)?", ["8", "10", "11", "14"], "C", "f(4) = 2(4) + 3 = 11."),
        (3, "What is the derivative of x²?", ["x", "2x", "x²", "2"], "B", "The derivative of xⁿ is n·xⁿ⁻¹, so d/dx(x²) = 2x."),
        (3, "What is the derivative of a constant?", ["The constant", "1", "Zero", "x"], "C", "The derivative of a constant is zero."),
        (3, "What is the limit of (x² − 1)/(x − 1) as x approaches 1?", ["0", "1", "2", "Undefined"], "C", "(x² − 1)/(x − 1) = x + 1, so the limit as x → 1 is 2."),
    ],
    "Advanced Composition & Rhetoric": [
        (3, "What is a topic sentence?", ["The last sentence", "The first sentence of a paragraph, stating its main idea", "A question", "A title"], "B", "The topic sentence states the paragraph's main idea, usually first."),
        (3, "Which appeal is about logic and facts?", ["Ethos", "Pathos", "Logos", "Mythos"], "C", "Logos is the appeal to logic and facts."),
        (3, "What is personification?", ["Comparing with 'like'", "Giving human qualities to a non-human thing", "Repeating a sound", "Exaggerating"], "B", "Personification gives human qualities to non-human things: 'the wind whispered'."),
        (3, "'Brave as a lion' is an example of…", ["Metaphor", "Simile", "Personification", "Alliteration"], "B", "'Brave as a lion' compares with 'as' — it is a simile."),
    ],
    "Classical Urdu Literature": [
        (3, "Who is called the father of Urdu poetry?", ["Mir Taqi Mir", "Wali Dakkani", "Mirza Ghalib", "Mir Anees"], "B", "Wali Dakkani is called the father of Urdu poetry."),
        (3, "What is a marsiya (مرثیہ)?", ["A love song", "An elegy mourning the martyrs of Karbala", "A comic poem", "A children's rhyme"], "B", "A marsiya is an elegy mourning the martyrs of Karbala."),
        (3, "Who is the greatest marsiya writer of Urdu?", ["Wali Dakkani", "Mir Anees", "Mirza Ghalib", "Deputy Nazir Ahmed"], "B", "Mir Anees is the greatest marsiya writer of Urdu."),
        (3, "What was the first famous Urdu novel?", ["Bagh-o-Bahar", "Mirat-ul-Uroos", "Kafan", "Toba Tek Singh"], "B", "'Mirat-ul-Uroos' (1869) by Deputy Nazir Ahmed was the first famous Urdu novel."),
    ],
    "Pakistan's Foreign Policy & Economy": [
        (3, "When did CPEC start?", ["1947", "1960", "2013", "2020"], "C", "The China-Pakistan Economic Corridor started in 2013."),
        (3, "Which is Pakistan's biggest export?", ["Wheat", "Textiles", "Rice", "Cotton only"], "B", "Textiles are Pakistan's biggest export."),
        (3, "Which organisations is Pakistan a member of?", ["UN, OIC and the Commonwealth", "NATO only", "EU only", "None"], "A", "Pakistan is a member of the United Nations, the OIC and the Commonwealth."),
        (3, "What is Pakistan's central unresolved dispute with India?", ["Water", "Kashmir", "Trade", "Cricket"], "B", "The Kashmir dispute, unresolved since 1947, is the central issue with India."),
    ],
    "Data Structures & Algorithms": [
        (3, "What is a stack?", ["First in, first out", "Last in, first out (LIFO)", "Sorted data", "A tree"], "B", "A stack is last in, first out — like a pile of plates."),
        (3, "What is a queue?", ["Last in, first out", "First in, first out (FIFO)", "A sorted list", "A graph"], "B", "A queue is first in, first out — like a line at a shop."),
        (3, "How many steps does binary search need at most for a million-item sorted list?", ["A million", "1000", "20", "100"], "C", "Binary search halves the list each time — about 20 steps for a million items."),
        (3, "What does linear search do?", ["Cuts the list in half", "Checks each item one by one", "Sorts the list", "Deletes the list"], "B", "Linear search checks each item one by one — simple but slow for big lists."),
    ],
    "Electric Fields, Capacitors & Current": [
        (3, "Where do electric field lines point?", ["Away from positive charges", "Towards positive charges", "In circles only", "They have no direction"], "A", "Field lines point away from positive charges and towards negative charges."),
        (3, "What is capacitance measured in?", ["Ohms", "Volts", "Amperes", "Farads"], "D", "Capacitance C = Q/V is measured in farads (F)."),
        (3, "What does a capacitor do?", ["Stores charge", "Makes charge", "Destroys charge", "Changes AC to DC"], "A", "A capacitor stores charge on its two plates."),
        (3, "Why does a bulb light instantly when you switch it on?", ["Electrons move very fast", "The electric signal travels almost at the speed of light", "The bulb stores light", "The switch makes light"], "B", "Electrons drift slowly, but the electric signal travels almost at the speed of light."),
    ],
    "Organic Chemistry: Hydrocarbons": [
        (3, "What is the formula of methane?", ["CH4", "C2H6", "C2H4", "CH3"], "A", "Methane is CH4 — the first alkane."),
        (3, "Which hydrocarbon has a double bond?", ["Methane", "Ethane", "Ethene", "Propane"], "C", "Ethene (C2H4) has a double bond — it is an alkene."),
        (3, "What happens to bromine water with an alkene?", ["It stays orange", "Its orange colour turns clear", "It turns blue", "It explodes"], "B", "An alkene adds bromine, turning bromine water's orange colour clear — a test for a double bond."),
        (3, "What does complete burning of a hydrocarbon make?", ["Carbon monoxide and soot", "Carbon dioxide and water", "Only water", "Only carbon"], "B", "Complete burning makes carbon dioxide and water, releasing heat."),
    ],
    "Biotechnology & Human Health": [
        (3, "What is genetic engineering?", ["Cutting and joining DNA to make useful products", "Growing plants only", "Making robots", "Boiling water"], "A", "Genetic engineering cuts and joins DNA — for example, bacteria making human insulin."),
        (3, "How does a vaccine protect us?", ["It kills all germs at once", "It trains the immune system to recognise the germ", "It makes the blood thicker", "It stops all disease forever"], "B", "A vaccine trains the immune system to recognise the germ and make antibodies."),
        (3, "Which disease is spread through dirty water?", ["Polio only", "Cholera", "Measles", "Diabetes"], "B", "Cholera (and typhoid) spread through dirty water; boiling water stops them."),
        (3, "What is the oldest example of biotechnology?", ["Computers", "Fermentation — yeast making bread rise", "Vaccines", "X-rays"], "B", "Fermentation is the oldest biotechnology: yeast makes bread rise and turns sugar into alcohol."),
    ],
    "Integration & Its Applications": [
        (3, "What is the integral of x³?", ["3x²", "x⁴/4 + C", "x²/2 + C", "4x³"], "B", "∫x³ dx = x⁴/4 + C, by the rule ∫xⁿ dx = xⁿ⁺¹/(n+1) + C."),
        (3, "What does a definite integral give?", ["The slope of a curve", "The exact area under a curve", "The highest point", "The derivative"], "B", "A definite integral gives the exact area under a curve between two points."),
        (3, "What is ∫₀² x dx?", ["1", "2", "4", "0"], "B", "[x²/2]₀² = 4/2 − 0 = 2."),
        (3, "Integration is the reverse of…", ["addition", "differentiation", "multiplication", "division"], "B", "Integration is the reverse of differentiation."),
    ],
    "Literature: Poetry & Prose Analysis": [
        (3, "In Wordsworth's 'Daffodils', what cheers the poet's heart?", ["Money", "The memory of golden daffodils", "A long journey", "A friend's letter"], "B", "The memory of the daffodils fills his heart with pleasure — 'the bliss of solitude'."),
        (3, "What is the theme of 'Daffodils'?", ["War", "Nature heals and cheers the human heart", "Cities are best", "Money buys happiness"], "B", "The theme is that nature heals and cheers the human heart."),
        (3, "What should you do to support a point in prose analysis?", ["Copy whole paragraphs", "Quote one short line from the text", "Guess", "Write nothing"], "B", "Quote one short line from the text to support each point."),
        (3, "What is imagery in a poem?", ["The rhyme scheme", "Word pictures the poet creates", "The poet's name", "The number of lines"], "B", "Imagery is the word pictures a poet creates."),
    ],
    "Urdu Adab: Afsana aur Drama": [
        (3, "Who is the master of the Urdu afsana?", ["Mir Taqi Mir", "Premchand", "Agha Hashar", "Wali Dakkani"], "B", "Premchand is the master of the afsana — 'Kafan' and 'Namak ka Daroga' are his famous stories."),
        (3, "What is an afsana?", ["A long novel", "A short story telling one complete story in a few pages", "A poem", "A play"], "B", "An afsana tells one complete story in a few pages, with few characters and one strong idea."),
        (3, "Who wrote 'Toba Tek Singh'?", ["Premchand", "Saadat Hasan Manto", "Ismat Chughtai", "Deputy Nazir Ahmed"], "B", "'Toba Tek Singh' is Saadat Hasan Manto's famous afsana about Partition."),
        (3, "What is the central idea of an afsana called?", ["Markazi khayal (مرکزی خیال)", "Qafia", "Matla", "Takhallus"], "A", "The central idea is the markazi khayal."),
    ],
    "Pakistan Since 1947: Challenges & Progress": [
        (3, "When was the Indus Waters Treaty signed?", ["1947", "1960", "1973", "1998"], "B", "The Indus Waters Treaty was signed in 1960 and secured water for farming."),
        (3, "Which dams gave Pakistan water and electricity?", ["Mangla and Tarbela", "Warsak only", "Hub only", "None"], "A", "The Mangla and Tarbela dams gave water and electricity."),
        (3, "In which year did Pakistan's nuclear programme complete its tests?", ["1960", "1973", "1998", "2013"], "C", "Pakistan's nuclear tests in 1998 made its defence secure."),
        (3, "What was one of Pakistan's biggest problems at independence in 1947?", ["Too many factories", "Millions of refugees to settle", "Too much electricity", "Too many officers"], "B", "Millions of refugees had to be settled, with almost no industry or trained officers."),
    ],
    "Databases & Computer Networks": [
        (3, "What is a primary key?", ["A password", "A field that identifies each row uniquely", "The first table", "A kind of cable"], "B", "A primary key, like a roll number, identifies each row uniquely."),
        (3, "What does SELECT * FROM students WHERE class = 10; do?", ["Deletes Class 10", "Finds all Class 10 students", "Adds a student", "Changes the table"], "B", "SELECT finds rows — here, all Class 10 students."),
        (3, "What is a LAN?", ["A network across the world", "A network connecting computers in one building", "A kind of cable", "A website"], "B", "A LAN connects computers in one building; a WAN connects networks across the world."),
        (3, "What does a firewall do?", ["Speeds up the internet", "Blocks unwanted traffic to keep a network safe", "Stores data", "Prints pages"], "B", "A firewall blocks unwanted traffic to keep a network safe."),
    ],
}
