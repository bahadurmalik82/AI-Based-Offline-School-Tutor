"""Curriculum: Classes 9-10 (Matric), second lessons (16 lessons, 64 questions).

Difficulty 3 for all Matric lessons, following the existing convention
(classes 3-5 already use difficulty 3). Content is real Pakistan
National Curriculum / Sindh Textbook Board material for the Matric
examinations, written in simple English with a short Urdu line at the end.
These are second lessons for each subject, on topics different from
curriculum_9_10.py.
"""
# subject, level, title, second-language title, body
LESSONS_9_10_EXTRA = [
    ("Physics", 9, "Work, Energy & Power: The Basics", "کام، توانائی اور طاقت",
     "Work is done when a force moves an object in the direction of the force. Work equals force times distance: "
     "W = F × d. If you push a box with a force of 50 N and it moves 4 m, you do 50 × 4 = 200 joules (J) of work. "
     "If the object does not move, no work is done, however hard you push.\n\n"
     "Energy is the ability to do work. A moving object has kinetic energy: KE = ½mv². A 2 kg ball moving at 3 m/s "
     "has KE = ½ × 2 × 9 = 9 J. A raised object has gravitational potential energy: PE = mgh. Taking g = 10 m/s², "
     "a 5 kg bag lifted 2 m gains PE = 5 × 10 × 2 = 100 J. Energy changes form but is never created or destroyed.\n\n"
     "Power is the rate of doing work: Power = Work ÷ Time, measured in watts (W). Doing 600 J of work in 3 seconds "
     "needs a power of 200 W. A more powerful machine does the same work in less time.\n\n"
     "Urdu: کام قوت ضرب فاصلہ ہے۔ طاقت کام کرنے کی شرح ہے اور اس کی اکائی واٹ ہے۔"),
    ("Chemistry", 9, "Chemical Bonding & Writing Formulas", "کیمیائی بندش اور فارمولے لکھنا",
     "Atoms join together by chemical bonds so that their outer shells become full and stable. "
     "In an ionic bond, electrons are transferred from one atom to another. Sodium gives one electron to chlorine, "
     "forming positive sodium ions and negative chloride ions, which attract each other in sodium chloride, NaCl.\n\n"
     "In a covalent bond, atoms share pairs of electrons instead of transferring them. In methane, CH4, "
     "one carbon atom shares electrons with four hydrogen atoms. Water, H2O, and carbon dioxide, CO2, are also covalent compounds. "
     "Covalent compounds usually have low melting points, while ionic compounds have high melting points.\n\n"
     "To write a formula, first write the symbols with their valencies (combining powers), then cross the valency numbers over. "
     "Calcium has valency 2 and chlorine has valency 1, so calcium chloride is CaCl2. "
     "Aluminium (valency 3) and oxygen (valency 2) make aluminium oxide, Al2O3.\n\n"
     "Urdu: آئونی بندش میں الیکٹران منتقل ہوتے ہیں اور ہم آہنگ بندش میں الیکٹران مشترک ہوتے ہیں۔"),
    ("Biology", 9, "Nutrition, Enzymes & the Digestive System", "غذائیت، خامرے اور نظامِ ہضم",
     "Food must be broken into small, soluble molecules before the body can absorb it. This is digestion, "
     "and it is speeded up by enzymes — biological catalysts made of protein. Each enzyme works on only one kind of food "
     "and works best at a particular temperature and pH.\n\n"
     "Digestion starts in the mouth, where the enzyme amylase in saliva begins breaking starch into sugars. "
     "In the stomach, acid kills germs and the enzyme pepsin begins digesting proteins. "
     "The liver makes bile, which breaks large fat drops into small ones so enzymes can work on them faster; "
     "bile itself is not an enzyme.\n\n"
     "Most digestion is completed in the small intestine, whose walls have millions of tiny finger-like villi. "
     "The villi give a huge surface area, so digested food passes quickly into the blood. "
     "The large intestine absorbs water from the remaining material.\n\n"
     "Urdu: خامرے خوراک کو توڑنے کی رفتار بڑھاتے ہیں۔ چھوٹی آنت کی وِلی خوراک کو خون میں جذب کرتی ہیں۔"),
    ("Pakistan Studies", 9, "Geography of Pakistan: Land, Rivers & Climate", "پاکستان کا جغرافیہ: زمین، دریا اور آب و ہوا",
     "Pakistan lies in South Asia and has a varied land: high mountains in the north, the fertile Indus plain in the middle, "
     "and deserts and the Arabian Sea coast in the south. K2, in the Karakoram range, is 8,611 metres high — "
     "the second-highest mountain in the world.\n\n"
     "The River Indus is Pakistan's main river. It flows from the north through Khyber Pakhtunkhwa, Punjab and Sindh "
     "to the Arabian Sea, and its water irrigates the farms of the Indus plain through a large canal system. "
     "Its major tributaries include the Jhelum, Chenab, Ravi and Sutlej.\n\n"
     "Most of Pakistan has a hot, dry climate, with very hot summers. Most rain falls during the summer monsoon, "
     "mainly in July and August. The Thar desert lies in south-eastern Sindh, while the northern areas have cold, snowy winters. "
     "Pakistan has four provinces: Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan.\n\n"
     "Urdu: کے ٹو دنیا کی دوسری بلند ترین چوٹی ہے۔ دریائے سندھ پاکستان کا سب سے اہم دریا ہے۔"),
    ("Computer Science", 9, "Computer Hardware, Software & Storage", "کمپیوٹر ہارڈویئر، سافٹ ویئر اور اسٹوریج",
     "Hardware is every physical part of a computer you can touch: the keyboard, mouse, monitor, printer and the parts inside the case. "
     "Software is the set of instructions (programs) that tells the hardware what to do, such as an operating system or a word processor. "
     "A computer is useless without both.\n\n"
     "The CPU (central processing unit) is the brain of the computer. Its control unit directs all operations, "
     "and its arithmetic and logic unit (ALU) performs calculations and comparisons. "
     "Input devices, like a keyboard, mouse and scanner, send data into the computer; "
     "output devices, like a monitor, printer and speakers, show the results.\n\n"
     "RAM is temporary (volatile) memory: it holds programs and data while the computer is on, and loses them when the power goes off. "
     "Storage devices such as a hard disk drive (HDD) or solid-state drive (SSD) are non-volatile — they keep files even without power. "
     "That is why you must save your work to storage before switching off.\n\n"
     "Urdu: ہارڈویئر کمپیوٹر کے جسمانی حصے ہیں اور سافٹ ویئر پروگرام ہیں۔ ریم عارضی یادداشت ہے۔"),
    ("Maths", 9, "Exponents & Logarithms", "قوت نما اور لوگارِتھم",
     "An exponent (power) shows repeated multiplication: 2⁴ = 2 × 2 × 2 × 2 = 16. "
     "When multiplying powers of the same base, add the exponents: 2³ × 2⁴ = 2⁷ = 128. "
     "Any non-zero number raised to the power zero equals 1, so 5⁰ = 1.\n\n"
     "A logarithm is the inverse of a power. Since 10³ = 1000, we write log₁₀ 1000 = 3 — read as 'the log of 1000 to base 10 is 3'. "
     "In the same way, since 2⁵ = 32, log₂ 32 = 5. A logarithm answers the question: 'To what power must the base be raised?'\n\n"
     "Logarithms turn multiplication into addition: log(ab) = log a + log b. "
     "They also turn division into subtraction: log(a/b) = log a − log b, and powers into multiplication: log(aⁿ) = n log a. "
     "Before calculators, these rules made long calculations much easier.\n\n"
     "Urdu: لوگارِتھم قوت کا الٹ ہے۔ اگر دس کی طاقت تین ہزار کے برابر ہو تو لوگارِتھم تین ہے۔"),
    ("English", 9, "Tenses & Active and Passive Voice", "زمانے اور فعلِ معلوم و مجہول",
     "Tense shows the time of an action. In the present simple tense we state facts and habits: 'The sun rises in the east.' "
     "In the past simple tense we state finished actions: 'We visited Sukkur yesterday.' "
     "For future actions we use 'will': 'I will revise my notes tonight.' The helping verbs — is, are, was, were, has, have, will — "
     "are the clearest sign of the tense.\n\n"
     "In the active voice, the subject does the action: 'Ali writes a letter.' In the passive voice, the object becomes the subject "
     "and receives the action: 'A letter is written by Ali.' The passive is formed with a form of 'be' plus the past participle of the verb.\n\n"
     "The tense must stay the same when you change the voice. 'She wrote a letter' (past) becomes 'A letter was written by her.' "
     "'They will play a match' becomes 'A match will be played by them.' In the board exam, first find the tense, then change the voice.\n\n"
     "Urdu: زمانہ عمل کا وقت بتاتا ہے۔ مجہول جملے میں مفعول فاعل کی جگہ آ جاتا ہے۔"),
    ("Urdu", 9, "Urdu Nasr: Afsana, Novel aur Drama", "اردو نثر: افسانہ، ناول اور ڈراما",
     "Nasr (نثر, prose) is writing that is not in verse — stories, novels, essays and letters are all nasr. "
     "An afsana (افسانہ, short story) tells one short event or one part of a character's life, and can usually be read in one sitting. "
     "Munshi Premchand is one of the most famous Urdu afsana writers.\n\n"
     "A novel (ناول) is a long story told in chapters, with many characters and events. "
     "Deputy Nazir Ahmad's 'Mirat-ul-Uroos' (مراۃ العروس), published in 1869, is generally considered the first Urdu novel. "
     "A novel can show a whole society and the full life of its characters.\n\n"
     "A drama (ڈراما) is a story written to be performed on stage, mostly through the dialogue (مکالمے) of its characters. "
     "Unlike a novel, a drama has no narrator describing everything — the audience learns the story from what the characters say and do. "
     "In the board exam, questions on nasr ask about the writer, the characters and the lesson of the piece.\n\n"
     "Urdu: افسانہ مختصر کہانی ہے، ناول طویل کہانی اور ڈراما اسٹیج پر پیش کرنے کے لیے لکھا جاتا ہے۔"),
    ("Physics", 10, "Light: Reflection, Refraction & Lenses", "روشنی: انعکاس، انعطاف اور عدسے",
     "Light travels in straight lines at about 3 × 10⁸ metres per second in a vacuum — the fastest speed in the universe. "
     "When light hits a smooth surface like a mirror, it reflects. The law of reflection says the angle of incidence "
     "equals the angle of reflection, both measured from the normal (the line at right angles to the surface).\n\n"
     "Refraction is the bending of light when it passes from one material to another, such as from air into water. "
     "It happens because light changes speed in the new material. Refraction is why a stick in water looks bent "
     "and why a swimming pool looks shallower than it really is.\n\n"
     "A convex lens is thicker in the middle and converges (brings together) rays of light; it is used in magnifying glasses and cameras. "
     "A concave lens is thinner in the middle and diverges (spreads out) rays; it is used in spectacles for short-sightedness. "
     "The point where parallel rays meet after a convex lens is called the principal focus.\n\n"
     "Urdu: انعکاس میں زاویۂ وقوع زاویۂ انعکاس کے برابر ہوتا ہے۔ محدب عدسہ روشنی کو اکٹھا کرتا ہے۔"),
    ("Chemistry", 10, "Organic Chemistry: Introduction to Hydrocarbons", "نامیاتی کیمیا: ہائیڈروکاربن",
     "Organic chemistry is the study of carbon compounds. Hydrocarbons are compounds made of only carbon and hydrogen, "
     "and they are the main part of fuels like natural gas, petrol and diesel. "
     "Carbon is special because each carbon atom can form four covalent bonds, joining into long chains and rings.\n\n"
     "Alkanes are saturated hydrocarbons with only single bonds, with the general formula CₙH₂ₙ₊₂. "
     "Methane (CH4), the main gas in natural gas, is the first alkane; ethane is C2H6 and propane is C3H8. "
     "Alkanes burn in air to give carbon dioxide and water, releasing energy.\n\n"
     "Alkenes are unsaturated hydrocarbons with at least one double bond; ethene, C2H4, is the first alkene. "
     "Alkynes have at least one triple bond; ethyne, C2H2, is the first alkyne. "
     "Compounds with the same molecular formula but different structures are called isomers.\n\n"
     "Urdu: ہائیڈروکاربن صرف کاربن اور ہائیڈروجن سے بنتے ہیں۔ میتھین قدرتی گیس کا اہم حصہ ہے۔"),
    ("Biology", 10, "Coordination & Control: The Nervous System", "ہم آہنگی اور کنٹرول: نظامِ اعصاب",
     "The nervous system controls and coordinates the body using fast electrical signals. "
     "Its basic unit is the neuron (nerve cell), which has dendrites that receive signals, a cell body, "
     "and a long axon that carries the signal away. Neurons pass signals to each other across tiny gaps called synapses.\n\n"
     "The central nervous system is the brain and spinal cord. The cerebrum, the largest part of the brain, "
     "is responsible for thinking, memory and voluntary actions. Sensory neurons carry messages from sense organs to the central nervous system, "
     "and motor neurons carry instructions from it to muscles and glands.\n\n"
     "A reflex action is a fast, automatic response, such as pulling your hand away from something hot. "
     "The signal travels from the sense organ through the spinal cord and back to the muscle — a path called the reflex arc — "
     "without waiting for the brain to decide. Reflexes protect the body from harm.\n\n"
     "Urdu: نیورون نظامِ اعصاب کی بنیادی اکائی ہے۔ اضطراری عمل ریڑھ کی ہڈی کے ذریعے خودکار ہوتا ہے۔"),
    ("Pakistan Studies", 10, "Pakistan's Economy: Agriculture, Industry & Trade", "پاکستان کی معیشت: زراعت، صنعت اور تجارت",
     "Agriculture is a mainstay of Pakistan's economy, employing a large part of the workforce. "
     "Wheat is the staple food crop, while cotton is a major cash crop that supplies raw material to the textile industry. "
     "Rice, sugarcane and maize are also important crops, grown mainly with canal irrigation from the Indus river system.\n\n"
     "Industry turns raw materials into finished goods. Textiles — cloth and garments made largely from Pakistani cotton — "
     "are Pakistan's leading manufactured export. Other industries include cement, fertiliser, steel, sugar and sports goods, "
     "the last being famous from Sialkot.\n\n"
     "Trade connects Pakistan with the world. Karachi is the country's largest port city, handling much of its sea trade, "
     "and Port Qasim near Karachi also handles cargo. Exports earn foreign exchange, which Pakistan uses to pay for imports "
     "such as petroleum and machinery. A strong economy needs all three sectors — agriculture, industry and trade — to grow together.\n\n"
     "Urdu: گندم اہم غذائی فصل اور کپاس اہم نقد آور فصل ہے۔ کراچی پاکستان کی سب سے بڑی بندرگاہ ہے۔"),
    ("Computer Science", 10, "Functions & Arrays in C", "سی میں فنکشنز اور ایرے",
     "A function is a named block of code that does one job and can be reused many times. "
     "In C, a function has a return type, a name, and parameters in brackets, for example: int add(int a, int b) { return a + b; }. "
     "The values passed to a function when it is called are called arguments, and the return statement sends a result back to the caller.\n\n"
     "Breaking a big program into small functions makes it easier to write, test and correct. "
     "A function that returns nothing has the return type void, such as void printLine() which only prints. "
     "The main() function is where every C program starts running.\n\n"
     "An array stores many values of the same type under one name. The declaration int marks[5]; creates space for five integers. "
     "Array elements are numbered from 0, so the five elements are marks[0], marks[1], marks[2], marks[3] and marks[4]. "
     "Loops are used with arrays to read, add or print all the values one by one.\n\n"
     "Urdu: فنکشن کوڈ کا نامزد حصہ ہے جو بار بار استعمال ہو سکتا ہے۔ ایرے کی گنتی صفر سے شروع ہوتی ہے۔"),
    ("Maths", 10, "Arithmetic & Geometric Sequences", "حسابی اور ہندسی سلسلے",
     "A sequence is a list of numbers following a rule. In an arithmetic sequence, each term is found by adding the same number, "
     "called the common difference (d). In 3, 7, 11, 15, ... the common difference is 4. "
     "The nth term of an arithmetic sequence is aₙ = a + (n − 1)d, where a is the first term.\n\n"
     "For example, if the first term is 2 and the common difference is 3, the 10th term is 2 + (10 − 1) × 3 = 2 + 27 = 29. "
     "The sum of the first n terms of an arithmetic sequence is Sₙ = n/2 × (2a + (n − 1)d).\n\n"
     "In a geometric sequence, each term is found by multiplying by the same number, called the common ratio (r). "
     "In 2, 6, 18, 54, ... the common ratio is 3. The nth term of a geometric sequence is aₙ = a × rⁿ⁻¹. "
     "Geometric sequences grow very fast and are used for population growth and compound interest.\n\n"
     "Urdu: حسابی سلسلے میں ہر عدد میں ایک ہی فرق جمع ہوتا ہے اور ہندسی سلسلے میں ایک ہی نسبت سے ضرب ہوتی ہے۔"),
    ("English", 10, "Direct & Indirect Speech (Narration)", "براہ راست اور بالواسطہ کلام",
     "In direct speech we quote the speaker's exact words inside inverted commas: He said, \"I am busy.\" "
     "In indirect speech we report the meaning without inverted commas: He said that he was busy. "
     "Notice three changes: the pronoun 'I' became 'he', the verb 'am' became 'was', and 'that' joined the two parts.\n\n"
     "When the reporting verb is in the past tense (said, told), the verb in the reported speech usually moves one tense back: "
     "present simple becomes past simple, and 'will' becomes 'would'. Time words also change: 'today' becomes 'that day' "
     "and 'tomorrow' becomes 'the next day'.\n\n"
     "Questions and commands have their own rules. A yes/no question is reported with 'if' or 'whether': "
     "'Are you ready?' becomes 'He asked if I was ready.' A command is reported with 'to': "
     "'Close the door,' the teacher said, becomes 'The teacher ordered us to close the door.' "
     "First identify the sentence type, then apply its rule.\n\n"
     "Urdu: بالواسطہ کلام میں ضمیر اور زمانہ بدل جاتے ہیں اور الٹے کامے ختم ہو جاتے ہیں۔"),
    ("Urdu", 10, "Urdu Shairi ke Asnaaf: Hamd, Naat, Marsiya, Qasida", "اردو شاعری کی اصناف: حمد، نعت، مرثیہ، قصیدہ",
     "Urdu poetry has many forms (asnaaf, اصناف), each with its own subject. A hamd (حمد) is a poem in praise of Allah. "
     "A naat (نعت) is a poem in praise of the Holy Prophet Muhammad (peace be upon him). "
     "Both are recited with great respect at the start of gatherings and in school assemblies.\n\n"
     "A marsiya (مرثیہ) is an elegy — a poem of mourning. In Urdu, marsiya is most famous for describing the tragedy of Karbala "
     "and the martyrdom of Hazrat Imam Hussain (RA) and his companions. Mir Anis is the greatest Urdu marsiya writer, "
     "famous for his powerful and moving language.\n\n"
     "A qasida (قصیدہ) is a long poem written in praise of a king, patron or respected person, often hoping for a reward. "
     "It usually begins with a description of nature or love before coming to the praise. "
     "In the board exam, identify the form of a poem by its subject: praise of Allah is hamd, praise of the Prophet (PBUH) is naat, "
     "and mourning is marsiya.\n\n"
     "Urdu: حمد اللہ کی تعریف، نعت حضور ﷺ کی تعریف اور مرثیہ غم کی شاعری ہے۔"),
]

# title -> list of (difficulty, question, [A, B, C, D], correct, explanation)
QUESTIONS_9_10_EXTRA = {
    "Work, Energy & Power: The Basics": [
        (3, "A force of 50 N moves a box 4 m. How much work is done?", ["200 J", "12.5 J", "54 J", "400 J"], "A", "Work = force × distance = 50 × 4 = 200 J."),
        (3, "What is the kinetic energy of a 2 kg ball moving at 3 m/s?", ["6 J", "9 J", "12 J", "18 J"], "B", "KE = ½mv² = ½ × 2 × 9 = 9 J."),
        (3, "Taking g = 10 m/s², what potential energy does a 5 kg bag gain when lifted 2 m?", ["10 J", "25 J", "100 J", "50 J"], "C", "PE = mgh = 5 × 10 × 2 = 100 J."),
        (3, "600 J of work is done in 3 seconds. What is the power?", ["1800 W", "603 W", "100 W", "200 W"], "D", "Power = work ÷ time = 600 ÷ 3 = 200 W."),
    ],
    "Chemical Bonding & Writing Formulas": [
        (3, "In an ionic bond, what happens to electrons?", ["They are transferred from one atom to another", "They are shared", "They disappear", "They are destroyed"], "A", "In an ionic bond electrons are transferred, forming positive and negative ions."),
        (3, "What is the formula of methane?", ["CH2", "CH4", "C2H4", "CO2"], "B", "Methane is one carbon atom joined to four hydrogen atoms: CH4."),
        (3, "Calcium has valency 2 and chlorine valency 1. What is the formula of calcium chloride?", ["CaCl", "Ca2Cl", "CaCl2", "Ca2Cl2"], "C", "Crossing the valencies gives CaCl2."),
        (3, "Which compound is covalent?", ["NaCl", "CaCl2", "Al2O3", "H2O"], "D", "Water, H2O, is covalent — its atoms share electrons."),
    ],
    "Nutrition, Enzymes & the Digestive System": [
        (3, "Which enzyme in saliva begins digesting starch?", ["Amylase", "Pepsin", "Bile", "Insulin"], "A", "Amylase in saliva begins breaking starch into sugars."),
        (3, "Where does the enzyme pepsin digest proteins?", ["Mouth", "Stomach", "Liver", "Large intestine"], "B", "Pepsin works in the stomach, where acid also kills germs."),
        (3, "What is the job of the villi in the small intestine?", ["To make bile", "To store water", "To absorb digested food into the blood", "To kill germs"], "C", "Villi give a huge surface area for absorbing digested food into the blood."),
        (3, "Which statement about bile is correct?", ["Bile is an enzyme", "Bile is made in the stomach", "Bile digests proteins", "Bile breaks large fat drops into small ones"], "D", "Bile, made by the liver, breaks fat into small drops; it is not an enzyme."),
    ],
    "Geography of Pakistan: Land, Rivers & Climate": [
        (3, "How high is K2?", ["8,611 metres", "8,848 metres", "7,611 metres", "6,611 metres"], "A", "K2 is 8,611 metres high — the second-highest mountain in the world."),
        (3, "Which river is Pakistan's main river for irrigation?", ["River Ravi", "River Indus", "River Kabul only", "River Sutlej only"], "B", "The Indus and its canal system irrigate the farms of the Indus plain."),
        (3, "In which province does the Thar desert lie?", ["Punjab", "Balochistan", "Sindh", "Khyber Pakhtunkhwa"], "C", "The Thar desert lies in south-eastern Sindh."),
        (3, "When does most of Pakistan's rain fall?", ["In winter", "In spring only", "It never rains", "During the summer monsoon, mainly July and August"], "D", "Most rain falls in the summer monsoon, mainly in July and August."),
    ],
    "Computer Hardware, Software & Storage": [
        (3, "Which of these is software?", ["Operating system", "Keyboard", "Monitor", "Printer"], "A", "An operating system is software — a set of instructions, not a physical part."),
        (3, "What does the ALU in the CPU do?", ["Stores files permanently", "Performs calculations and comparisons", "Prints documents", "Connects to the internet"], "B", "The arithmetic and logic unit performs calculations and comparisons."),
        (3, "Which is an input device?", ["Printer", "Speakers", "Scanner", "Monitor"], "C", "A scanner sends data into the computer, so it is an input device."),
        (3, "Why must you save your work before switching off?", ["RAM keeps files forever", "The monitor erases files", "Saving makes the computer faster", "RAM is volatile and loses data without power"], "D", "RAM is volatile — it loses its contents when the power goes off."),
    ],
    "Exponents & Logarithms": [
        (3, "What is 2³ × 2⁴?", ["128", "2¹²", "64", "2"], "A", "Add the exponents: 2⁷ = 128."),
        (3, "What is log₂ 32?", ["4", "5", "6", "16"], "B", "2⁵ = 32, so log₂ 32 = 5."),
        (3, "What is 5⁰?", ["0", "5", "1", "25"], "C", "Any non-zero number to the power zero equals 1."),
        (3, "log(ab) equals…", ["log a × log b", "log a − log b", "log a ÷ log b", "log a + log b"], "D", "Logarithms turn multiplication into addition: log(ab) = log a + log b."),
    ],
    "Tenses & Active and Passive Voice": [
        (3, "Which sentence is in the past simple tense?", ["We visited Sukkur yesterday.", "We visit Sukkur every year.", "We will visit Sukkur.", "We are visiting Sukkur."], "A", "'Visited' with 'yesterday' shows a finished past action."),
        (3, "Change to passive: 'Ali writes a letter.'", ["A letter writes Ali.", "A letter is written by Ali.", "A letter was written by Ali.", "Ali is written by a letter."], "B", "Present simple passive: 'is' + past participle 'written'."),
        (3, "Change to passive: 'She wrote a letter.'", ["A letter is written by her.", "A letter will be written by her.", "A letter was written by her.", "She was written by a letter."], "C", "The tense stays past: 'was' + 'written'."),
        (3, "How is the passive voice formed?", ["Subject + verb + object", "Will + base verb", "Has + noun", "A form of 'be' + past participle"], "D", "The passive uses a form of 'be' plus the past participle."),
    ],
    "Urdu Nasr: Afsana, Novel aur Drama": [
        (3, "What is an afsana?", ["A short story", "A long novel", "A poem of praise", "A stage play"], "A", "An afsana is a short story, usually read in one sitting."),
        (3, "Which book is generally considered the first Urdu novel?", ["Diwan-e-Ghalib", "Mirat-ul-Uroos", "Bang-e-Dara", "Kulliyat-e-Mir"], "B", "Deputy Nazir Ahmad's 'Mirat-ul-Uroos' (1869) is considered the first Urdu novel."),
        (3, "Who is a famous Urdu afsana writer?", ["Mir Anis", "Allama Iqbal", "Munshi Premchand", "Mirza Ghalib"], "C", "Munshi Premchand is one of the most famous Urdu afsana writers."),
        (3, "How does a drama tell its story?", ["Through a narrator only", "Through rhyming couplets only", "Through pictures only", "Through the dialogue of its characters on stage"], "D", "A drama is performed on stage, mostly through the characters' dialogue."),
    ],
    "Light: Reflection, Refraction & Lenses": [
        (3, "A ray hits a mirror at an angle of incidence of 30°. What is the angle of reflection?", ["30°", "60°", "15°", "90°"], "A", "The angle of reflection equals the angle of incidence: 30°."),
        (3, "What is refraction?", ["Light bouncing off a mirror", "Light bending when it passes into another material", "Light being absorbed", "Light stopping"], "B", "Refraction is the bending of light as it changes speed in a new material."),
        (3, "Which lens converges rays of light?", ["Concave lens", "Flat glass", "Convex lens", "No lens"], "C", "A convex lens is thicker in the middle and converges rays."),
        (3, "What is the speed of light in a vacuum?", ["3 × 10⁶ m/s", "340 m/s", "1000 m/s", "3 × 10⁸ m/s"], "D", "Light travels at about 3 × 10⁸ metres per second in a vacuum."),
    ],
    "Organic Chemistry: Introduction to Hydrocarbons": [
        (3, "Hydrocarbons contain only which two elements?", ["Carbon and hydrogen", "Carbon and oxygen", "Hydrogen and oxygen", "Carbon and nitrogen"], "A", "Hydrocarbons are made of only carbon and hydrogen."),
        (3, "Using CₙH₂ₙ₊₂, what is the formula of propane (3 carbons)?", ["C3H6", "C3H8", "C3H4", "C3H10"], "B", "For n = 3: 2 × 3 + 2 = 8 hydrogens, so propane is C3H8."),
        (3, "Which is the main gas in natural gas?", ["Ethene", "Ethyne", "Methane", "Propane"], "C", "Methane, CH4, is the main gas in natural gas."),
        (3, "Ethene, C2H4, is an alkene because it has…", ["Only single bonds", "A triple bond", "No bonds", "A double bond"], "D", "Alkenes are unsaturated and contain at least one double bond."),
    ],
    "Coordination & Control: The Nervous System": [
        (3, "What is the basic unit of the nervous system?", ["The neuron", "The muscle", "The bone", "The gland"], "A", "The neuron (nerve cell) is the basic unit of the nervous system."),
        (3, "Which part of the brain is responsible for thinking and memory?", ["Spinal cord", "Cerebrum", "Axon", "Synapse"], "B", "The cerebrum, the largest part of the brain, handles thinking and memory."),
        (3, "In a reflex action, the signal passes through…", ["The cerebrum first", "The liver", "The spinal cord, without waiting for the brain", "The heart"], "C", "The reflex arc runs through the spinal cord, so the response is fast and automatic."),
        (3, "What is a synapse?", ["A type of muscle", "A bone in the skull", "A sense organ", "A tiny gap between two neurons"], "D", "Neurons pass signals to each other across tiny gaps called synapses."),
    ],
    "Pakistan's Economy: Agriculture, Industry & Trade": [
        (3, "Which is Pakistan's staple food crop?", ["Wheat", "Cotton", "Sugarcane", "Maize"], "A", "Wheat is the staple food crop; cotton is a cash crop."),
        (3, "Which is Pakistan's leading manufactured export?", ["Cars", "Textiles (cloth and garments)", "Aeroplanes", "Computers"], "B", "Textiles, made largely from Pakistani cotton, lead manufactured exports."),
        (3, "Which city is Pakistan's largest port city?", ["Lahore", "Islamabad", "Karachi", "Peshawar"], "C", "Karachi, on the Arabian Sea, is the largest port city."),
        (3, "Cotton is called a cash crop because…", ["It is eaten as food", "It grows without water", "It is made of cash", "It is grown mainly to sell and supply industry"], "D", "Cotton is grown for sale and supplies the textile industry."),
    ],
    "Functions & Arrays in C": [
        (3, "In int add(int a, int b) { return a + b; }, what does 'int' before add mean?", ["The function returns an integer", "The function is an array", "The function prints text", "The function never runs"], "A", "The return type 'int' means the function sends back an integer."),
        (3, "How many integers does int marks[5]; store?", ["4", "5", "6", "0"], "B", "int marks[5]; creates space for five integers."),
        (3, "What is the index of the first element of an array in C?", ["1", "−1", "0", "5"], "C", "Array elements are numbered from 0 in C."),
        (3, "What return type does a function have if it returns nothing?", ["int", "char", "float", "void"], "D", "A function that returns nothing has the return type void."),
    ],
    "Arithmetic & Geometric Sequences": [
        (3, "What is the next term of 3, 7, 11, 15, ...?", ["19", "17", "18", "20"], "A", "The common difference is 4, so the next term is 15 + 4 = 19."),
        (3, "First term 2, common difference 3. What is the 10th term?", ["30", "29", "32", "26"], "B", "a₁₀ = 2 + (10 − 1) × 3 = 2 + 27 = 29."),
        (3, "What is the common ratio of 2, 6, 18, 54, ...?", ["2", "4", "3", "6"], "C", "Each term is multiplied by 3, so the common ratio is 3."),
        (3, "What is the nth term of a geometric sequence?", ["a + (n − 1)d", "n/2 × (2a + (n − 1)d)", "a + r", "a × rⁿ⁻¹"], "D", "For a geometric sequence, aₙ = a × rⁿ⁻¹."),
    ],
    "Direct & Indirect Speech (Narration)": [
        (3, "Change to indirect: He said, \"I am busy.\"", ["He said that he was busy.", "He said that I am busy.", "He said, he is busy.", "He said that he is busy now."], "A", "The pronoun becomes 'he' and 'am' moves back to 'was'."),
        (3, "When the reporting verb is 'said', 'will' usually becomes…", ["shall", "would", "will still", "can"], "B", "In indirect speech, 'will' usually becomes 'would'."),
        (3, "Change to indirect: He asked, \"Are you ready?\"", ["He asked that you are ready.", "He asked, are you ready.", "He asked if I was ready.", "He told ready."], "C", "A yes/no question is reported with 'if' and the tense moves back."),
        (3, "In indirect speech, 'tomorrow' becomes…", ["today", "yesterday", "tomorrow still", "the next day"], "D", "Time words change: 'tomorrow' becomes 'the next day'."),
    ],
    "Urdu Shairi ke Asnaaf: Hamd, Naat, Marsiya, Qasida": [
        (3, "What is a hamd?", ["A poem in praise of Allah", "A poem of mourning", "A short story", "A letter"], "A", "A hamd is a poem in praise of Allah."),
        (3, "What is a naat?", ["A poem in praise of a king", "A poem in praise of the Holy Prophet (PBUH)", "An elegy", "A novel"], "B", "A naat is a poem in praise of the Holy Prophet Muhammad (peace be upon him)."),
        (3, "Who is the greatest Urdu marsiya writer?", ["Mirza Ghalib", "Munshi Premchand", "Mir Anis", "Deputy Nazir Ahmad"], "C", "Mir Anis is famous for his powerful marsiyas on the tragedy of Karbala."),
        (3, "A qasida is usually written…", ["In mourning for the dead", "As a children's story", "As a news report", "In praise of a king or patron"], "D", "A qasida is a long poem in praise of a king, patron or respected person."),
    ],
}
