"""Curriculum extra: Classes 11-12 (Intermediate / FSc Pre-Medical &
Pre-Engineering flavour), a second lesson for each of the 8 subjects per
class (16 lessons, 64 questions).

Difficulty 3, following the existing convention. Content is real Pakistan
National Curriculum / Sindh Textbook Board material for the Intermediate
examinations, written in simple English with a short Urdu line at the end.
"""
# subject, level, title, second-language title, body
LESSONS_11_12_EXTRA = [
    ("Physics", 11, "Work, Energy & Power", "کام، توانائی اور طاقت",
     "Work is done when a force moves an object in the direction of the force. Work = force × distance moved "
     "in that direction, and it is measured in joules (J). Pushing a wall that does not move does no work on the "
     "wall, however tired you feel. Energy is the ability to do work, and it is also measured in joules.\n\n"
     "A moving object has kinetic energy, KE = ½mv², where m is mass and v is speed. A raised object has "
     "gravitational potential energy, PE = mgh, where h is its height. Energy cannot be created or destroyed; "
     "it only changes form. When a ball falls, potential energy changes into kinetic energy, and friction "
     "changes some of it into heat.\n\n"
     "Power is the rate of doing work: power = work ÷ time, measured in watts (W). One watt is one joule per "
     "second, and one horsepower is about 746 watts. A machine that does the same work in less time is more powerful.\n\n"
     "Urdu: کام قوت اور فاصلے کا حاصل ضرب ہے۔ طاقت کام کرنے کی شرح ہے اور واٹ میں ناپی جاتی ہے۔"),
    ("Chemistry", 11, "Atomic Structure & Periodic Trends", "جوہری ساخت اور دوری رجحانات",
     "An atom has a tiny central nucleus containing protons (positive charge) and neutrons (no charge), with "
     "electrons (negative charge) moving around it. The atomic number, Z, is the number of protons, and it decides "
     "which element the atom is. The mass number, A, is protons plus neutrons. Isotopes are atoms of the same "
     "element with different numbers of neutrons, such as carbon-12, carbon-13 and carbon-14.\n\n"
     "Electrons occupy shells and subshells around the nucleus. The s, p, d and f subshells can hold at most "
     "2, 6, 10 and 14 electrons. Sodium, with atomic number 11, has the electron arrangement 2, 8, 1 — so it has "
     "one electron in its outer shell and reacts by losing it.\n\n"
     "In the periodic table, elements in the same group have the same number of outer electrons and similar "
     "properties, while each period adds a new shell. Across a period, atomic radius generally decreases and "
     "electronegativity increases; down a group, atomic radius increases. Fluorine is the most electronegative element.\n\n"
     "Urdu: جوہری عدد پروٹانوں کی تعداد ہے۔ ایک ہی گروپ کے عناصر کی بیرونی الیکٹران تعداد ایک جیسی ہوتی ہے۔"),
    ("Biology", 11, "Cell Structure & Enzymes", "خلیے کی ساخت اور خامرے",
     "The cell is the basic unit of life. Every cell has a cell membrane that controls what enters and leaves, "
     "cytoplasm where most reactions happen, and genetic material (DNA). Eukaryotic cells, such as plant and animal "
     "cells, keep their DNA inside a membrane-bound nucleus. Prokaryotic cells, such as bacteria, have no such nucleus.\n\n"
     "Inside a eukaryotic cell, mitochondria release energy as ATP during respiration, ribosomes make proteins, "
     "and chloroplasts in plant cells carry out photosynthesis. Plant cells also have a stiff cell wall and usually "
     "a large vacuole, which animal cells do not have.\n\n"
     "Enzymes are protein catalysts: they speed up reactions by lowering the activation energy, without being used "
     "up themselves. Each enzyme has an active site whose shape fits its substrate, so enzymes are specific — for "
     "example, amylase breaks down starch. High temperature or extreme pH can denature an enzyme, changing the shape "
     "of its active site so it stops working.\n\n"
     "Urdu: خلیہ زندگی کی بنیادی اکائی ہے۔ خامرے فعال توانائی کم کر کے عمل تیز کرتے ہیں۔"),
    ("Maths", 11, "Matrices & Determinants", "میٹرکس اور ڈیٹرمننٹ",
     "A matrix is a rectangular arrangement of numbers in rows and columns. Its order is written as rows × columns, "
     "so a matrix with 2 rows and 3 columns has order 2 × 3. Two matrices can be added only if they have the same "
     "order, by adding corresponding entries. The transpose of a matrix is formed by swapping its rows and columns.\n\n"
     "Matrices multiply in a special way: a matrix of order m × n can multiply a matrix of order n × p, giving a "
     "result of order m × p. The identity matrix has 1s on its main diagonal and 0s elsewhere, and multiplying by "
     "it leaves a matrix unchanged, just as multiplying a number by 1 does.\n\n"
     "Every square matrix has a determinant. For a 2 × 2 matrix [[a, b], [c, d]], the determinant is ad − bc. "
     "If the determinant is zero, the matrix is called singular and has no inverse. Determinants and inverses are "
     "used to solve systems of linear equations, for example by Cramer's rule.\n\n"
     "Urdu: میٹرکس اعداد کی قطاروں اور کالموں میں ترتیب ہے۔ ڈیٹرمننٹ صفر ہو تو میٹرکس کا الٹ نہیں ہوتا۔"),
    ("English", 11, "Narration & Voice in Grammar", "بیان اور فعل کی صورت",
     "Narration is about reporting speech. In direct speech we quote the exact words: Ali said, \"I am busy.\" "
     "In indirect speech we report the meaning: Ali said that he was busy. When the reporting verb is in the past "
     "tense, the tense usually moves one step back — present simple becomes past simple — and pronouns and time "
     "words change too: 'today' becomes 'that day' and 'tomorrow' becomes 'the next day'.\n\n"
     "Yes/no questions are reported with 'if' or 'whether': She asked, \"Are you ready?\" becomes She asked if I "
     "was ready. Questions beginning with a question word keep that word: He asked, \"Where do you live?\" becomes "
     "He asked where I lived. Orders and requests are reported with 'to' plus the verb: The teacher told us to sit down.\n\n"
     "Voice is about who does the action. In the active voice the subject acts: 'Ali opened the door.' In the "
     "passive voice the object becomes the subject and the verb uses a form of 'be' plus the past participle: "
     "'The door was opened by Ali.' The passive is useful when the doer is unknown or unimportant.\n\n"
     "Urdu: بالواسطہ بیان میں زمانہ ایک درجہ پیچھے جاتا ہے۔ مجہول صورت میں مفعول فاعل کی جگہ آتا ہے۔"),
    ("Urdu", 11, "Allama Iqbal & the Modern Urdu Nazm", "علامہ اقبال اور جدید اردو نظم",
     "Allama Muhammad Iqbal (1877–1938), born in Sialkot, is called the poet of the East and the national poet of "
     "Pakistan. He was both a poet and a philosopher. His first Urdu collection, Bang-e-Dra, was published in 1924, "
     "followed by Bal-e-Jibril (1935) and Zarb-e-Kalim (1936). He also wrote great poetry in Persian.\n\n"
     "The centre of Iqbal's thought is khudi — selfhood: a person should know his own worth, strengthen his "
     "character and never beg or bow before others. His symbol for the ideal young Muslim is the shaheen (falcon), "
     "which flies high, lives with dignity and does not eat prey killed by others.\n\n"
     "Iqbal gave the idea of a separate homeland for the Muslims of the subcontinent in his Allahabad Address of "
     "1930. His nazms — poems on one theme, unlike the ghazal's separate verses — such as 'Shikwa', 'Jawab-e-Shikwa' "
     "and 'Masjid-e-Qurtaba' are still read, memorised and quoted across Pakistan.\n\n"
     "Urdu: اقبال کی فکر کا مرکز خودی ہے۔ شاہین ان کے نزدیک مثالی نوجوان کی علامت ہے۔"),
    ("Pakistan Studies", 11, "Ideology of Pakistan & the Freedom Movement", "نظریہ پاکستان اور تحریک آزادی",
     "The ideology of Pakistan rests on the Two-Nation Theory: the Muslims and Hindus of the subcontinent were two "
     "separate nations, different in religion, culture, heroes and way of life, so Muslims needed a separate homeland "
     "where they could live according to Islam. Sir Syed Ahmed Khan, Allama Iqbal and Quaid-e-Azam Muhammad Ali Jinnah "
     "are the three great names behind this idea.\n\n"
     "After the elections of 1937, Congress ministries in the provinces treated Muslims unfairly, which proved the "
     "Two-Nation Theory in practice. On 23 March 1940 the Lahore Resolution demanded independent states for the "
     "Muslim-majority regions. Jinnah's Fourteen Points of 1929 had already listed the safeguards Muslims needed.\n\n"
     "Pakistan came into being on 14 August 1947. Its ideology was given legal shape by the Objectives Resolution "
     "of 1949, which declared that sovereignty belongs to Allah, and that Pakistan would be a democratic state based "
     "on equality, freedom and social justice, with full rights for minorities.\n\n"
     "Urdu: نظریہ پاکستان دو قومی نظریے پر مبنی ہے۔ قرارداد لاہور 23 مارچ 1940 کو منظور ہوئی۔"),
    ("Computer Science", 11, "Computer Systems & Number Systems", "کمپیوٹر نظام اور عددی نظام",
     "A computer system has hardware (the physical parts) and software (the programs). The central processing unit "
     "(CPU) is the brain: its arithmetic and logic unit (ALU) does calculations, its control unit directs the work, "
     "and registers hold data for a moment. RAM is fast, temporary memory that loses its contents when power is off; "
     "ROM and storage devices such as hard disks keep data permanently.\n\n"
     "Software is of two kinds: system software, such as the operating system (Windows, Linux, Android) that manages "
     "the computer, and application software, such as a word processor or browser, that does a particular job for the user.\n\n"
     "Computers store everything in binary, the base-2 number system using only 0 and 1. Other number systems are "
     "decimal (base 10), octal (base 8) and hexadecimal (base 16, using digits 0–9 and letters A–F, where A means 10 "
     "and F means 15). One binary digit is a bit, and 8 bits make one byte. The binary number 1010 equals 10 in decimal.\n\n"
     "Urdu: سی پی یو کمپیوٹر کا دماغ ہے۔ کمپیوٹر ہر چیز بائنری نظام میں محفوظ کرتا ہے۔"),
    ("Physics", 12, "Modern Physics: Atoms, Photons & Nuclei", "جدید طبیعیات: جوہر، فوٹان اور مرکزہ",
     "Light behaves both as a wave and as tiny packets of energy called photons. The energy of one photon is "
     "E = hf, where f is the frequency and h is Planck's constant, 6.63 × 10⁻³⁴ joule-seconds. In the photoelectric "
     "effect, light shining on a metal knocks electrons out of it — but only if the frequency is above a threshold. "
     "Brighter light of the same colour knocks out more electrons, not faster ones; Einstein explained this with photons.\n\n"
     "In Bohr's model of the hydrogen atom, the electron can occupy only certain energy levels. The lowest level, "
     "the ground state, has energy −13.6 eV. When an electron falls from a higher level to a lower one, it emits a "
     "photon whose energy equals the difference between the levels — this is why each element has its own spectrum of lines.\n\n"
     "The nucleus contains protons and neutrons, together called nucleons. Some nuclei are unstable and decay "
     "radioactively: an alpha particle is a helium nucleus (2 protons and 2 neutrons), a beta particle is a fast "
     "electron, and gamma radiation is high-energy electromagnetic radiation. The half-life is the time taken for "
     "half of the unstable nuclei in a sample to decay.\n\n"
     "Urdu: فوٹان کی توانائی E = hf ہے۔ ہائیڈروجن کی زمینی حالت کی توانائی −13.6 الیکٹران وولٹ ہے۔"),
    ("Chemistry", 12, "Electrochemistry: Cells & Electrolysis", "برقی کیمیا: سیل اور برق پاشی",
     "Electrochemistry links chemical reactions with electricity. The key ideas are oxidation, the loss of electrons, "
     "and reduction, the gain of electrons — remember OIL RIG: Oxidation Is Loss, Reduction Is Gain. Oxidation always "
     "happens at the anode and reduction always at the cathode, in every kind of cell.\n\n"
     "A galvanic (voltaic) cell turns a spontaneous chemical reaction into electrical energy. In the Daniell cell, "
     "zinc is the anode, where zinc atoms lose electrons, and copper is the cathode, where copper ions gain them; "
     "electrons flow through the wire and a salt bridge keeps the charges in the two solutions balanced. The standard "
     "hydrogen electrode is the reference electrode, given a potential of exactly 0.00 volts.\n\n"
     "Electrolysis is the reverse: electrical energy drives a chemical change that would not happen on its own. "
     "It is used to extract reactive metals such as aluminium, to purify copper, and for electroplating — coating one "
     "metal with a thin layer of another, such as chromium on steel, to protect it and make it shine.\n\n"
     "Urdu: آکسیڈیشن میں الیکٹران نکلتے ہیں، ریڈکشن میں الیکٹران ملتے ہیں۔ برق پاشی بجلی سے کیمیائی تبدیلی لاتی ہے۔"),
    ("Biology", 12, "Genetics & Inheritance", "جینیات اور وراثت",
     "Genetics is the study of how characteristics pass from parents to offspring. A gene is a length of DNA that "
     "codes for a protein; different forms of a gene are called alleles. The genotype is the alleles an organism has, "
     "and the phenotype is the characteristic that shows. A dominant allele shows even with one copy; a recessive "
     "allele shows only when both copies are recessive.\n\n"
     "Gregor Mendel discovered these rules by crossing pea plants. In a monohybrid cross between two heterozygotes "
     "(Aa × Aa), the offspring genotypes are in the ratio 1 AA : 2 Aa : 1 aa, and the phenotypes in the ratio "
     "3 dominant : 1 recessive. A Punnett square is the simple grid used to work out such crosses. Human body cells "
     "have 46 chromosomes in 23 pairs; females have XX and males XY sex chromosomes.\n\n"
     "DNA is a double helix of two strands joined by base pairs: adenine pairs with thymine (A–T) and cytosine with "
     "guanine (C–G). In transcription, a gene's code is copied into messenger RNA; in translation, a ribosome reads "
     "that message to build a protein. This flow, DNA → RNA → protein, is the central dogma of molecular biology.\n\n"
     "Urdu: جین ڈی این اے کا وہ حصہ ہے جو پروٹین بناتا ہے۔ انسان کے خلیے میں 46 کروموسوم ہوتے ہیں۔"),
    ("Maths", 12, "Conic Sections: Circle, Parabola, Ellipse & Hyperbola", "مخروطی قطعات",
     "Conic sections are the curves formed by cutting a cone with a plane: the circle, parabola, ellipse and "
     "hyperbola. A circle is the set of points at a fixed distance, the radius, from a centre. A circle with centre "
     "at the origin and radius r has equation x² + y² = r², so x² + y² = 25 is a circle of radius 5.\n\n"
     "A parabola is the set of points equally distant from a fixed point, the focus, and a fixed line, the directrix. "
     "The parabola y² = 4ax has vertex at the origin, focus at (a, 0) and directrix x = −a. So y² = 8x has a = 2 "
     "and its focus is (2, 0). Parabolic dishes focus signals at one point, which is why satellite dishes are parabolic.\n\n"
     "An ellipse, x²/a² + y²/b² = 1, is a stretched circle with two foci; planets move in elliptical orbits around "
     "the Sun. A hyperbola, x²/a² − y²/b² = 1, has two separate branches. Eccentricity measures how stretched a conic "
     "is: it is 0 for a circle, between 0 and 1 for an ellipse, exactly 1 for a parabola, and greater than 1 for a hyperbola.\n\n"
     "Urdu: دائرے کی مساوات x² + y² = r² ہے۔ پیرابولا کی مرکزیت ہمیشہ 1 ہوتی ہے۔"),
    ("English", 12, "Précis Writing & Reading Comprehension", "خلاصہ نویسی اور فہمِ مطالعہ",
     "A précis is a short, clear summary of a passage in your own words. It should be about one-third of the length "
     "of the original. Read the passage twice, underline the main points, then write them in the same logical order, "
     "leaving out examples, repetition, quotations and your own opinion. Never copy whole sentences from the passage.\n\n"
     "Every précis needs a suitable title that captures the central idea of the passage in a few words. Write in "
     "the third person and in reported form — 'the writer says that…' rather than 'I think…'. When you finish, "
     "count roughly that your précis is near one-third of the original and check that no main point is missing.\n\n"
     "Reading comprehension questions test three skills: finding information stated directly in the passage, "
     "working out the meaning of a word from its context, and making an inference — a conclusion drawn from evidence "
     "in the text rather than stated in so many words. Always answer in your own words and keep each answer brief and to the point.\n\n"
     "Urdu: خلاصہ اصل عبارت کا تقریباً ایک تہائی ہونا چاہیے اور اپنے الفاظ میں لکھا جاتا ہے۔"),
    ("Urdu", 12, "The Urdu Novel: From Ruswa to Qurratulain Hyder", "اردو ناول",
     "A novel is a long prose story with a full plot, developed characters, a setting and a theme — much larger in "
     "scope than the afsana. The Urdu novel began in the nineteenth century, and Mirza Muhammad Hadi Ruswa's "
     "'Umrao Jan Ada' (1899), the life story of a courtesan of Lucknow, is its first great classic, famous for its "
     "realistic picture of a vanishing society.\n\n"
     "In the twentieth century the novel took up the great events of the subcontinent. Qurratulain Hyder's "
     "'Aag Ka Dariya' (1959) moves across more than two thousand years of history, from ancient India to Partition. "
     "Abdullah Hussain's 'Udaas Naslain' (1963) follows a family through British rule, the two World Wars and the "
     "creation of Pakistan.\n\n"
     "A good novel is judged by its plot, its living characters, its language and its central idea. In the exam you "
     "may be asked about a novelist's style, a character sketch, or the theme of a prescribed novel — always support "
     "your answer with events from the story itself.\n\n"
     "Urdu: 'امراؤ جان ادا' اردو ناول کا پہلا بڑا کلاسک ہے۔ 'آگ کا دریا' قرۃ العین حیدر کا مشہور ناول ہے۔"),
    ("Pakistan Studies", 12, "Geography & Natural Resources of Pakistan", "پاکستان کا جغرافیہ اور قدرتی وسائل",
     "Pakistan lies in South Asia, bordered by India to the east, Afghanistan to the west and north-west, Iran to "
     "the south-west, China to the north, and the Arabian Sea to the south. In the north stand three great mountain "
     "ranges — the Himalayas, the Karakoram and the Hindu Kush. K2, in the Karakoram, is 8,611 metres high and is "
     "the second-highest mountain in the world.\n\n"
     "The Indus is Pakistan's longest and most important river; with its tributaries the Jhelum, Chenab, Ravi, "
     "Beas and Sutlej it waters the fertile Indus plain, where most of Pakistan's farming is done. In the south-east "
     "of Sindh lies the Thar desert, and most of Balochistan is a dry plateau. The climate ranges from cold mountains "
     "in the north to hot plains, with the summer monsoon bringing most of the rain.\n\n"
     "Pakistan's natural resources include natural gas at Sui in Balochistan, coal in Thar in Sindh, copper and gold "
     "at Reko Diq in Balochistan, and rock salt at Khewra in Punjab. Using these resources wisely, and protecting "
     "water, forests and land, is essential for the country's future.\n\n"
     "Urdu: کے ٹو دنیا کی دوسری بلند ترین چوٹی ہے۔ سوئی بلوچستان میں قدرتی گیس کا بڑا ذخیرہ ہے۔"),
    ("Computer Science", 12, "Programming in C & Object-Oriented Concepts", "سی پروگرامنگ اور آبجیکٹ اورینٹڈ تصورات",
     "The C language was developed by Dennis Ritchie at Bell Labs in the early 1970s and is still used for operating "
     "systems and embedded software. A C program stores data in variables of declared types: int for whole numbers, "
     "float for decimal numbers and char for a single character. Statements end with a semicolon, printf prints output "
     "and scanf reads input.\n\n"
     "Programs make decisions with if–else statements and repeat work with loops — for, while and do–while. "
     "An array stores many values of the same type under one name, and a function is a named block of code that does "
     "one job and can be reused. Before writing code, programmers plan the logic with an algorithm, a flowchart or pseudocode.\n\n"
     "Object-oriented programming (OOP) organises a program around objects. A class is the blueprint and an object "
     "is an instance made from it, just as a house is built from a plan. Its main ideas are encapsulation (hiding "
     "internal data), inheritance (a new class taking properties from an existing one), polymorphism (one name, many "
     "forms) and abstraction (showing only the essential features).\n\n"
     "Urdu: سی زبان ڈینس رچی نے بنائی۔ کلاس نقشہ ہے اور آبجیکٹ اس سے بنی ہوئی چیز ہے۔"),
]

# title -> list of (difficulty, question, [A, B, C, D], correct, explanation)
QUESTIONS_11_12_EXTRA = {
    "Work, Energy & Power": [
        (3, "A force of 20 N pushes a box 5 m in the direction of the force. How much work is done?", ["4 J", "100 J", "25 J", "15 J"], "B", "Work = force × distance = 20 × 5 = 100 J."),
        (3, "What is the kinetic energy of a 2 kg object moving at 3 m/s?", ["6 J", "18 J", "3 J", "9 J"], "D", "KE = ½mv² = ½ × 2 × 3² = 9 J."),
        (3, "A machine does 100 J of work in 4 seconds. What is its power?", ["25 W", "400 W", "104 W", "96 W"], "A", "Power = work ÷ time = 100 ÷ 4 = 25 W."),
        (3, "As a ball falls freely, its potential energy changes into…", ["heat only", "sound only", "kinetic energy", "chemical energy"], "C", "Falling converts gravitational potential energy into kinetic energy."),
    ],
    "Atomic Structure & Periodic Trends": [
        (3, "How many neutrons are in a carbon-14 atom (atomic number 6)?", ["6", "14", "20", "8"], "D", "Neutrons = mass number − atomic number = 14 − 6 = 8."),
        (3, "What is the maximum number of electrons in a p subshell?", ["2", "6", "10", "14"], "B", "The s, p, d and f subshells hold at most 2, 6, 10 and 14 electrons."),
        (3, "Which element is the most electronegative?", ["Oxygen", "Chlorine", "Fluorine", "Sodium"], "C", "Fluorine is the most electronegative element."),
        (3, "What is the electron arrangement of sodium (atomic number 11)?", ["2, 8, 1", "2, 9", "8, 2, 1", "2, 8, 8"], "A", "Sodium's 11 electrons fill the shells as 2, 8, 1."),
    ],
    "Cell Structure & Enzymes": [
        (3, "Which organelle releases energy as ATP during respiration?", ["Ribosome", "Nucleus", "Mitochondrion", "Vacuole"], "C", "Mitochondria release energy as ATP during respiration."),
        (3, "What do ribosomes make?", ["Starch", "Proteins", "DNA", "Cell walls"], "B", "Ribosomes are the sites of protein synthesis."),
        (3, "How does an enzyme speed up a reaction?", ["By heating the cell", "By being used up", "By adding energy", "By lowering the activation energy"], "D", "Enzymes are catalysts that lower the activation energy."),
        (3, "Which of these is a prokaryotic cell?", ["A bacterium", "A leaf cell", "A muscle cell", "A nerve cell"], "A", "Bacteria are prokaryotes — they have no membrane-bound nucleus."),
    ],
    "Matrices & Determinants": [
        (3, "What is the determinant of the matrix [[2, 3], [1, 4]]?", ["11", "5", "8", "−5"], "B", "Determinant = ad − bc = 2×4 − 3×1 = 5."),
        (3, "A 2 × 3 matrix multiplies a 3 × 4 matrix. What is the order of the result?", ["3 × 3", "2 × 4", "4 × 2", "6 × 12"], "B", "An m × n matrix times an n × p matrix gives an m × p result: 2 × 4."),
        (3, "A square matrix whose determinant is zero is called…", ["identity", "transpose", "singular", "diagonal"], "C", "A matrix with determinant zero is singular and has no inverse."),
        (3, "What are the entries on the main diagonal of an identity matrix?", ["All zero", "All 1", "1, 2, 3, …", "It has no diagonal"], "B", "The identity matrix has 1s on its main diagonal and 0s elsewhere."),
    ],
    "Narration & Voice in Grammar": [
        (3, "Ali said, \"I am busy.\" In indirect speech this becomes…", ["Ali said that he was busy", "Ali said that I am busy", "Ali says that he was busy", "Ali said that he is busy"], "A", "The reporting verb is past, so 'am' becomes 'was' and 'I' becomes 'he'."),
        (3, "What is the passive voice of \"Ali opened the door\"?", ["The door opens by Ali", "Ali was opened by the door", "The door was opened by Ali", "The door opened Ali"], "C", "The object 'the door' becomes the subject: 'The door was opened by Ali.'"),
        (3, "In indirect speech, 'tomorrow' usually changes to…", ["today", "yesterday", "that day", "the next day"], "D", "'Tomorrow' becomes 'the next day' when the reporting verb is past."),
        (3, "She asked, \"Are you ready?\" In indirect speech this becomes…", ["She asked that are you ready", "She asked if I was ready", "She asked where I was ready", "She asked to be ready"], "B", "Yes/no questions are reported with 'if' or 'whether'."),
    ],
    "Allama Iqbal & the Modern Urdu Nazm": [
        (3, "In which year was Allama Iqbal born?", ["1877", "1905", "1857", "1938"], "A", "Iqbal was born in Sialkot in 1877 and died in 1938."),
        (3, "What was Iqbal's first Urdu poetry collection, published in 1924?", ["Bal-e-Jibril", "Zarb-e-Kalim", "Bang-e-Dra", "Asrar-e-Khudi"], "C", "Bang-e-Dra (1924) was Iqbal's first Urdu collection."),
        (3, "What does Iqbal's idea of khudi mean?", ["Wealth", "Selfhood — knowing and strengthening one's own worth", "Silence", "Travel"], "B", "Khudi is selfhood: strengthening one's character and self-respect."),
        (3, "In which year did Iqbal give his Allahabad Address?", ["1940", "1947", "1924", "1930"], "D", "Iqbal gave the Allahabad Address in 1930, proposing a separate Muslim homeland."),
    ],
    "Ideology of Pakistan & the Freedom Movement": [
        (3, "The ideology of Pakistan is based on which theory?", ["The Two-Nation Theory", "The theory of evolution", "The domino theory", "The theory of relativity"], "A", "It rests on the Two-Nation Theory: Muslims and Hindus were two separate nations."),
        (3, "When was the Lahore Resolution passed?", ["14 August 1947", "23 March 1940", "11 August 1947", "3 June 1947"], "B", "The Lahore Resolution was passed on 23 March 1940."),
        (3, "Which document of 1949 gave legal shape to Pakistan's ideology?", ["The Lahore Resolution", "The Fourteen Points", "The Objectives Resolution", "The Delhi Proposals"], "C", "The Objectives Resolution of 1949 declared Pakistan a democratic state based on Islamic principles."),
        (3, "In which year did Quaid-e-Azam present his Fourteen Points?", ["1940", "1937", "1946", "1929"], "D", "Jinnah presented his Fourteen Points in 1929."),
    ],
    "Computer Systems & Number Systems": [
        (3, "What is the binary number 1010 in decimal?", ["5", "10", "12", "1010"], "B", "1010 in binary = 8 + 0 + 2 + 0 = 10 in decimal."),
        (3, "How many bits make one byte?", ["4", "16", "8", "2"], "C", "One byte is made of 8 bits."),
        (3, "Which memory loses its contents when the power is switched off?", ["ROM", "Hard disk", "RAM", "DVD"], "C", "RAM is volatile — it loses its contents without power."),
        (3, "In hexadecimal, what does the digit F stand for?", ["10", "12", "14", "15"], "D", "Hexadecimal digits run 0–9 then A–F, where A = 10 and F = 15."),
    ],
    "Modern Physics: Atoms, Photons & Nuclei": [
        (3, "What is an alpha particle?", ["A helium nucleus of 2 protons and 2 neutrons", "A fast electron", "A photon", "A single neutron"], "A", "An alpha particle is a helium nucleus: 2 protons and 2 neutrons."),
        (3, "What is the ground-state energy of the hydrogen atom?", ["0 eV", "−13.6 eV", "13.6 eV", "−1.6 eV"], "B", "Hydrogen's lowest energy level is −13.6 eV."),
        (3, "The energy of a photon is given by…", ["E = mc²", "E = mgh", "E = hf", "E = ½mv²"], "C", "Photon energy is E = hf, where h is Planck's constant."),
        (3, "What is the half-life of a radioactive sample?", ["Half its total lifetime", "The time to decay completely", "Half of one year", "The time for half the unstable nuclei to decay"], "D", "Half-life is the time taken for half of the unstable nuclei to decay."),
    ],
    "Electrochemistry: Cells & Electrolysis": [
        (3, "Oxidation is…", ["loss of electrons", "gain of electrons", "gain of protons", "loss of neutrons"], "A", "OIL RIG: Oxidation Is Loss of electrons."),
        (3, "In the Daniell cell, which metal is the anode?", ["Copper", "Silver", "Iron", "Zinc"], "D", "In the Daniell cell zinc is the anode and copper is the cathode."),
        (3, "What potential is given to the standard hydrogen electrode?", ["1.00 V", "−1.00 V", "0.00 V", "0.76 V"], "C", "The standard hydrogen electrode is the reference, assigned exactly 0.00 V."),
        (3, "Electrolysis is used to…", ["extract reactive metals such as aluminium", "make a battery", "burn fuels", "measure temperature"], "A", "Electrolysis extracts reactive metals like aluminium and is used for electroplating."),
    ],
    "Genetics & Inheritance": [
        (3, "In a cross Aa × Aa, what fraction of offspring are expected to be aa?", ["1/4", "3/4", "1/2", "All of them"], "A", "Aa × Aa gives 1 AA : 2 Aa : 1 aa, so one-quarter are aa."),
        (3, "In DNA, adenine (A) pairs with…", ["cytosine", "guanine", "adenine", "thymine"], "D", "Base pairing in DNA is A–T and C–G."),
        (3, "How many chromosomes are in a human body cell?", ["23", "46", "48", "92"], "B", "Human body cells have 46 chromosomes in 23 pairs."),
        (3, "What is a genotype?", ["The alleles an organism has for a gene", "The visible characteristic", "A type of cell", "A chromosome"], "A", "The genotype is the alleles present; the phenotype is what shows."),
    ],
    "Conic Sections: Circle, Parabola, Ellipse & Hyperbola": [
        (3, "What is the radius of the circle x² + y² = 25?", ["25", "10", "12.5", "5"], "D", "x² + y² = r², so r² = 25 and r = 5."),
        (3, "What is the focus of the parabola y² = 8x?", ["(8, 0)", "(2, 0)", "(0, 2)", "(4, 0)"], "B", "y² = 4ax gives 4a = 8, so a = 2 and the focus is (2, 0)."),
        (3, "What is the eccentricity of a parabola?", ["0", "Less than 1", "Exactly 1", "Greater than 1"], "C", "A parabola has eccentricity exactly 1."),
        (3, "Which equation represents an ellipse?", ["x² + y² = 9", "y² = 4x", "x²/9 + y²/4 = 1", "x²/9 − y²/4 = 1"], "C", "x²/a² + y²/b² = 1 is an ellipse; the minus sign would make a hyperbola."),
    ],
    "Précis Writing & Reading Comprehension": [
        (3, "A précis should be about what fraction of the original passage?", ["One-half", "The same length", "One-tenth", "One-third"], "D", "A précis is about one-third of the length of the original."),
        (3, "What should a précis avoid?", ["Main points", "Your own words", "Examples, repetition and your own opinion", "A title"], "C", "Leave out examples, repetition, quotations and personal opinion."),
        (3, "What should the title of a précis do?", ["Capture the central idea in a few words", "Copy the first line", "Name the writer", "Ask a question"], "A", "The title should capture the passage's central idea briefly."),
        (3, "What is an inference in reading comprehension?", ["A copied sentence", "A guess with no evidence", "A dictionary meaning", "A conclusion drawn from evidence in the text"], "D", "An inference is a conclusion drawn from evidence in the passage."),
    ],
    "The Urdu Novel: From Ruswa to Qurratulain Hyder": [
        (3, "Who wrote the novel 'Umrao Jan Ada' (1899)?", ["Premchand", "Abdullah Hussain", "Qurratulain Hyder", "Mirza Muhammad Hadi Ruswa"], "D", "'Umrao Jan Ada' was written by Mirza Muhammad Hadi Ruswa."),
        (3, "Who wrote 'Aag Ka Dariya' (1959)?", ["Ismat Chughtai", "Saadat Hasan Manto", "Qurratulain Hyder", "Deputy Nazir Ahmed"], "C", "'Aag Ka Dariya' is Qurratulain Hyder's famous novel."),
        (3, "How does a novel differ from an afsana?", ["A novel is much longer, with a full plot and developed characters", "A novel is in verse", "A novel has no characters", "There is no difference"], "A", "A novel is a long prose story; an afsana is a short story."),
        (3, "Who wrote the novel 'Udaas Naslain' (1963)?", ["Abdullah Hussain", "Mirza Hadi Ruswa", "Agha Hashar", "Wali Dakkani"], "A", "'Udaas Naslain' was written by Abdullah Hussain."),
    ],
    "Geography & Natural Resources of Pakistan": [
        (3, "K2 is famous as…", ["the highest mountain in the world", "the second-highest mountain in the world", "a volcano", "the longest river"], "B", "K2, 8,611 metres high in the Karakoram, is the world's second-highest mountain."),
        (3, "Where is Pakistan's great natural gas field at Sui?", ["Sindh", "Punjab", "Balochistan", "Khyber Pakhtunkhwa"], "C", "Sui is in Balochistan."),
        (3, "Which is Pakistan's longest and most important river?", ["Ravi", "Chenab", "Jhelum", "Indus"], "D", "The Indus is Pakistan's longest and most important river."),
        (3, "The Thar desert lies mainly in which province of Pakistan?", ["Sindh", "Punjab", "Balochistan", "Gilgit-Baltistan"], "A", "In Pakistan the Thar desert lies in south-eastern Sindh."),
    ],
    "Programming in C & Object-Oriented Concepts": [
        (3, "In C, which data type stores whole numbers?", ["int", "char", "float", "double"], "A", "int stores whole numbers; float stores decimals and char a single character."),
        (3, "What does a loop do in a program?", ["Ends the program", "Declares a variable", "Prints one line", "Repeats a block of code"], "D", "Loops such as for and while repeat a block of code."),
        (3, "In object-oriented programming, a class is…", ["an object", "a loop", "a blueprint from which objects are made", "a data type only"], "C", "A class is the blueprint; an object is an instance made from it."),
        (3, "What is inheritance in OOP?", ["Hiding data", "A new class taking properties from an existing class", "Repeating code", "Deleting a class"], "B", "Inheritance lets a new class take properties and methods from an existing one."),
    ],
}
