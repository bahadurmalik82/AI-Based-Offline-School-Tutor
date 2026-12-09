"""Curriculum: Classes 9-10 (Matric), board subjects (16 lessons, 64 questions).

Difficulty 3 for all Matric lessons, following the existing convention
(classes 3-5 already use difficulty 3). Content is real Pakistan
National Curriculum / Sindh Textbook Board material for the Matric
examinations, written in simple English with a short Urdu line at the end.
"""
# subject, level, title, second-language title, body
LESSONS_9_10 = [
    ("Physics", 9, "Motion & Newton's Laws of Motion", "حرکت اور نیوٹن کے قوانین",
     "Motion means a change of position with time. Speed is distance divided by time: v = d/t. "
     "If a car travels 120 km in 2 hours, its speed is 60 km/h. Velocity is speed in a given direction, "
     "and acceleration is the rate of change of velocity.\n\n"
     "Newton's first law says a body stays at rest or moves in a straight line unless a force acts on it — "
     "this is called inertia. That is why you jerk forward when a bus stops suddenly. "
     "Newton's second law says force equals mass times acceleration: F = ma. A bigger force, or a smaller mass, "
     "gives a bigger acceleration.\n\n"
     "Newton's third law says every action has an equal and opposite reaction. When you push a wall, "
     "the wall pushes you back with the same force. A rocket rises because its gases push down and the gases push the rocket up.\n\n"
     "Urdu: رفتار فاصلہ تقسیم وقت ہے۔ نیوٹن کا دوسرا قانون کہتا ہے قوت برابر ہے کمیت ضرب اسراع۔"),
    ("Chemistry", 9, "Atoms, Molecules & the Periodic Table", "ایٹم، مالیکیول اور دوری جدول",
     "Everything is made of atoms. An atom has a tiny nucleus at its centre, made of protons (positive charge) "
     "and neutrons (no charge), with electrons (negative charge) moving around it. The number of protons is the "
     "atomic number: hydrogen has 1, carbon has 6, oxygen has 8.\n\n"
     "Atoms join together to make molecules. Two hydrogen atoms and one oxygen atom make one water molecule, H2O. "
     "A molecule of a compound has atoms of different elements, while a molecule of an element, like O2, has atoms of one element.\n\n"
     "The periodic table arranges all elements by atomic number. Elements in the same group (vertical column) "
     "have similar properties. Group 1 metals (lithium, sodium, potassium) are soft and react quickly with water; "
     "Group 18 (noble gases like helium and neon) hardly react at all.\n\n"
     "Urdu: ایٹم کا مرکز نیوکلئس ہے جس میں پروٹان اور نیوٹران ہوتے ہیں۔ دوری جدول عناصر کو ایٹمی نمبر سے ترتیب دیتا ہے۔"),
    ("Biology", 9, "Cell Structure & Organisation", "خلیے کی ساخت اور تنظیم",
     "The cell is the basic unit of life. Robert Hooke first saw cells in 1665, looking at cork under a microscope. "
     "Cell theory says: all living things are made of cells, the cell is the basic unit of life, and new cells come from old cells.\n\n"
     "An animal cell has a cell membrane, cytoplasm, a nucleus and mitochondria — the mitochondria release energy "
     "from food by respiration. A plant cell has all of these, plus a cell wall for strength, chloroplasts for "
     "photosynthesis, and a large vacuole that stores water.\n\n"
     "Cells are organised into levels: cells form tissues (like muscle tissue), tissues form organs (like the heart), "
     "organs form systems (like the digestive system), and systems form the whole organism. Each level depends on the one below it.\n\n"
     "Urdu: خلیہ زندگی کی بنیادی اکائی ہے۔ پودوں کے خلیوں میں خلیاتی دیوار اور کلوروپلاسٹ ہوتے ہیں۔"),
    ("Pakistan Studies", 9, "The Ideology of Pakistan & the Pakistan Movement", "نظریہ پاکستان اور تحریک پاکستان",
     "The Ideology of Pakistan says that Muslims of the subcontinent are a separate nation, with their own religion, "
     "culture, laws and way of life. This is the Two-Nation Theory: Muslims and Hindus are two separate nations, "
     "so Muslims needed a separate homeland where they could live by Islamic principles.\n\n"
     "Sir Syed Ahmed Khan first explained that Muslims and Hindus could not live as one nation after the War of "
     "Independence in 1857. In 1906 the All-India Muslim League was founded in Dhaka. In 1930 Allama Iqbal, "
     "in his Allahabad address, proposed a separate Muslim state in the north-west of India.\n\n"
     "On 23 March 1940, at the Lahore session of the Muslim League, the Lahore Resolution demanded separate states "
     "for Muslims. Under Quaid-e-Azam Muhammad Ali Jinnah's leadership, the struggle continued until Pakistan "
     "came into being on 14 August 1947.\n\n"
     "Urdu: نظریہ پاکستان کہتا ہے کہ مسلمان برصغیر میں ایک الگ قوم ہیں۔ قرارداد لاہور 23 مارچ 1940 کو منظور ہوئی۔"),
    ("Computer Science", 9, "Number Systems & Data Representation", "عددی نظام اور ڈیٹا کی نمائندگی",
     "Computers store everything as binary — only 0s and 1s. One binary digit is a bit; eight bits make a byte. "
     "A byte can store one character, like the letter 'A' (65 in the ASCII code). 1024 bytes make a kilobyte, "
     "1024 kilobytes make a megabyte, and 1024 megabytes make a gigabyte.\n\n"
     "The decimal system we use every day is base 10 (digits 0–9). The binary system is base 2 (digits 0–1). "
     "To convert decimal 13 to binary: 13 = 8 + 4 + 1, so 13 in binary is 1101. To convert binary 1010 to decimal: "
     "8 + 0 + 2 + 0 = 10.\n\n"
     "Hexadecimal (base 16) is also used in computing, because one hex digit stands for exactly four bits. "
     "Web colours like #FF0000 (red) are written in hex. Understanding number systems is the first step to understanding how computers think.\n\n"
     "Urdu: کمپیوٹر ہر چیز کو بائنری — صرف صفر اور ایک — میں محفوظ کرتا ہے۔ آٹھ بٹس ایک بائٹ بناتے ہیں۔"),
    ("Maths", 9, "Sets, Real Numbers & Matrices", "سیٹ، حقیقی اعداد اور میٹرکس",
     "A set is a collection of well-defined objects, written in curly brackets: {1, 2, 3}. "
     "The union of two sets (A ∪ B) has all elements of both sets; the intersection (A ∩ B) has only the elements common to both. "
     "For A = {1, 2, 3} and B = {2, 3, 4}, A ∪ B = {1, 2, 3, 4} and A ∩ B = {2, 3}.\n\n"
     "Real numbers include natural numbers, whole numbers, integers, rational numbers (fractions and terminating or "
     "repeating decimals) and irrational numbers (like √2 and π, whose decimals never end and never repeat). "
     "Every real number can be placed on the number line.\n\n"
     "A matrix is a rectangular array of numbers in rows and columns. A 2×2 matrix has 2 rows and 2 columns. "
     "Two matrices can be added only if they have the same order — add the matching entries. Matrices are used "
     "in computer graphics, in solving equations, and in data science.\n\n"
     "Urdu: سیٹ اشیاء کا مجموعہ ہے۔ حقیقی اعداد میں ناطق اور غیر ناطق اعداد شامل ہیں۔ میٹرکس اعداد کی مستطیل ترتیب ہے۔"),
    ("English", 9, "Comprehension, Summary & Formal Letters", "تفہیم، خلاصہ اور رسمی خطوط",
     "Comprehension in the board exam tests whether you truly understand a passage. Read it twice, note the main idea "
     "of each paragraph, and answer in your own words. Questions often ask for the meaning of a word, the main idea, "
     "or a true/false judgement with a reason — always give the reason from the passage.\n\n"
     "A summary is shorter than a precis: it gives the main points of a passage in about one-third of its length, "
     "in your own words, without examples or your own opinion. Write it as one smooth paragraph with a short title.\n\n"
     "Formal letters in Matric are usually applications: for leave, for a character certificate, for fee concession, "
     "or to the editor about a civic problem. Keep the fixed format — sender's address, date, receiver's address, "
     "subject line, salutation, body in three short paragraphs, and a polite close.\n\n"
     "Urdu: بورڈ امتحان میں تفہیم آپ کی سمجھ کو جانچتی ہے۔ خلاصہ اپنے الفاظ میں اور رسمی خط مقررہ شکل میں لکھیں۔"),
    ("Urdu", 9, "Urdu Adab: Ghazal aur Nazm", "اردو ادب: غزل اور نظم",
     "Ghazal Urdu's most loved poetic form. Each sher (شعر) is a complete couplet of two lines (misray, مصرعے), "
     "and the shers of one ghazal share a qafia (قافیہ, rhyme) and radeef (ردیف, repeated words). "
     "The first sher, the matla (مطلع), has the rhyme in both lines; the last sher, the maqta (مقطع), often carries the poet's pen-name (takhallus, تخلص).\n\n"
     "Mir Taqi Mir and Mirza Ghalib are the two great classical ghazal poets. Ghalib's ghazals are famous for deep, "
     "difficult ideas in simple words, like 'Dil-e-nadaan tujhe hua kya hai'. Mir is famous for the pain of love "
     "expressed in the simplest Urdu.\n\n"
     "Nazm is different: it is a poem on one subject from start to finish, with no need for each sher to stand alone. "
     "Allama Iqbal's nazms, like 'Bachay ki Dua', teach a lesson or an idea. In the board exam you must explain "
     "the ashaar (اشعار) in your own words and name the poet.\n\n"
     "Urdu: غزل کے اشعار قافیہ اور ردیف میں ہوتے ہیں۔ پہلا شعر مطلع اور آخری مقطع کہلاتا ہے۔"),
    ("Physics", 10, "Electricity, Circuits & Ohm's Law", "بجلی، سرکٹ اور اوہم کا قانون",
     "Electric current is the rate of flow of electric charge, measured in amperes (A). "
     "One ampere is one coulomb of charge passing a point every second. Voltage, measured in volts (V), "
     "is the energy given to each coulomb of charge by the battery. Resistance, measured in ohms (Ω), opposes the flow of current.\n\n"
     "Ohm's law links the three: V = IR — voltage equals current times resistance. If a 12 V battery drives a current "
     "of 2 A through a bulb, the bulb's resistance is R = V/I = 12/2 = 6 Ω. If resistance doubles while voltage stays the same, current halves.\n\n"
     "In a series circuit the same current flows through every component, and the total resistance is the sum of the parts. "
     "In a parallel circuit each branch gets the full voltage, and if one bulb fails the others stay lit — "
     "that is why house wiring is parallel. A fuse is a thin wire that melts and breaks the circuit if the current gets too high, protecting the house.\n\n"
     "Urdu: اوہم کا قانون کہتا ہے وولٹیج برابر ہے کرنٹ ضرب مزاحمت۔ گھروں کی وائرنگ متوازی سرکٹ میں ہوتی ہے۔"),
    ("Chemistry", 10, "Chemical Equations, Acids, Bases & Salts", "کیمیائی مساواتیں، تیزاب، اساس اور نمک",
     "A chemical equation shows a reaction using symbols: reactants on the left, products on the right, joined by an arrow. "
     "It must be balanced — the same number of each atom on both sides. For example, 2H2 + O2 → 2H2O: "
     "four hydrogen atoms and two oxygen atoms on each side.\n\n"
     "An acid is a substance that gives hydrogen ions (H+) in water and tastes sour: hydrochloric acid (HCl), "
     "sulphuric acid (H2SO4) and citric acid in lemons. A base is a substance that gives hydroxide ions (OH−): "
     "sodium hydroxide (NaOH) and lime water. An alkali is a base that dissolves in water.\n\n"
     "The pH scale measures how acidic or alkaline a solution is, from 0 to 14. Below 7 is acidic, 7 is neutral, "
     "above 7 is alkaline. When an acid and a base react, they neutralise each other and make a salt and water: "
     "HCl + NaOH → NaCl + H2O. Common salt (NaCl) is one such product.\n\n"
     "Urdu: کیمیائی مساوات متوازن ہونی چاہیے۔ تیزاب کا pH سات سے کم اور اساس کا سات سے زیادہ ہوتا ہے۔"),
    ("Biology", 10, "Heredity & Genetics", "وراثت اور جینیات",
     "Heredity is the passing of traits from parents to children. The instructions for traits are carried by genes, "
     "which sit on chromosomes inside the nucleus of every cell. Humans have 46 chromosomes in each body cell — "
     "23 from the mother and 23 from the father.\n\n"
     "Genes are made of DNA, a long molecule shaped like a twisted ladder (the double helix). "
     "DNA has four bases — A, T, C and G — and the order of these bases is the code for making proteins, "
     "which build and run the body. Gregor Mendel, working with pea plants in the 1860s, discovered the basic laws of inheritance.\n\n"
     "Some traits are dominant (they show even with one copy, like brown eyes) and some are recessive "
     "(they show only with two copies, like blue eyes). A Punnett square helps predict the chances: "
     "two brown-eyed parents who both carry the blue-eye gene have a 1-in-4 chance of a blue-eyed child.\n\n"
     "Urdu: وراثت والدین سے بچوں میں خصوصیات کی منتقلی ہے۔ جینز ڈی این اے سے بنتے ہیں۔"),
    ("Pakistan Studies", 10, "Constitutional Development of Pakistan", "پاکستان کی آئینی ترقی",
     "Pakistan's first constitution came in 1956, making Pakistan an Islamic Republic with a parliamentary system. "
     "It lasted only two years: in 1958 martial law was imposed and the constitution was abrogated.\n\n"
     "The second constitution came in 1962, under President Ayub Khan. It gave Pakistan a presidential system, "
     "with the president holding most of the power. It was also abrogated, in 1969, when General Yahya Khan took over.\n\n"
     "The present constitution was passed by the National Assembly on 10 April 1973 and came into force on 14 August 1973. "
     "It restored the parliamentary system, declared Islam the state religion, and gave fundamental rights to all citizens. "
     "It has been amended many times since — the 18th Amendment (2010) gave more powers to the provinces.\n\n"
     "Urdu: پاکستان کا پہلا آئین 1956، دوسرا 1962 اور موجودہ آئین 1973 میں بنا۔"),
    ("Computer Science", 10, "Programming in C: Basics & Control Structures", "سی پروگرامنگ: بنیادی باتیں اور کنٹرول",
     "C is a powerful, widely-used programming language. A simple C program starts with #include <stdio.h>, "
     "then int main() { ... }. The printf() function prints text on the screen, and scanf() reads input from the user. "
     "Every C statement ends with a semicolon.\n\n"
     "Variables store data: int for whole numbers, float for decimals, char for single letters. "
     "Before using a variable you must declare it, for example int age; then give it a value: age = 16;. "
     "Operators do the work: + − * / for maths, == for 'is equal to', and > < for comparisons.\n\n"
     "Control structures decide the order of steps. An if-else statement chooses between two paths: "
     "if (marks >= 40) printf(\"Pass\"); else printf(\"Fail\");. A for loop repeats steps a fixed number of times, "
     "and a while loop repeats while a condition is true. Loops and conditions are the heart of every program.\n\n"
     "Urdu: سی زبان میں ہر جملہ سیمی کولن پر ختم ہوتا ہے۔ if-else فیصلہ کرتا ہے اور لوپ مراحل دہراتا ہے۔"),
    ("Maths", 10, "Quadratic Equations & Trigonometry", "دو درجی مساواتیں اور مثلثیات",
     "A quadratic equation has the form ax² + bx + c = 0, where a is not zero. "
     "It can be solved by factorisation or by the quadratic formula: x = (−b ± √(b² − 4ac)) / 2a. "
     "For x² − 5x + 6 = 0, factorising gives (x − 2)(x − 3) = 0, so x = 2 or x = 3. Check both answers in the original equation.\n\n"
     "The part under the square root, b² − 4ac, is called the discriminant. If it is positive, there are two real roots; "
     "if it is zero, there is one repeated root; if it is negative, there are no real roots.\n\n"
     "Trigonometry studies the ratios in a right-angled triangle: sin θ = opposite/hypotenuse, "
     "cos θ = adjacent/hypotenuse, tan θ = opposite/adjacent. For θ = 30°, sin 30° = 1/2 and cos 30° = √3/2. "
     "These ratios help surveyors measure the height of a building without climbing it.\n\n"
     "Urdu: دو درجی مساوات کا حل فارمولے یا تجزی سے نکلتا ہے۔ sin زاویے کی مخالف سمت تقسیم وتر ہے۔"),
    ("English", 10, "Essay Writing & Translation", "مضمون نویسی اور ترجمہ",
     "The board essay (about 200–250 words) must have three parts: introduction, body and conclusion. "
     "Choose a topic you know well — 'My Favourite Personality', 'The Importance of Education', 'Science in Daily Life' "
     "or 'A Visit to a Historical Place'. Write in simple, correct English: one idea per paragraph, short sentences, "
     "and no memorised lines that do not fit the topic.\n\n"
     "Translation in the Matric exam goes both ways: English to Urdu and Urdu to English. Read the whole sentence first, "
     "find the tense, then translate the meaning — not word by word. 'Honesty is the best policy' becomes "
     "'ایمانداری بہترین حکمت عملی ہے', not a literal word-for-word copy.\n\n"
     "Common mistakes to avoid: subject-verb disagreement ('He go' instead of 'He goes'), wrong prepositions, "
     "and spelling errors in common words (their/there, to/too, its/it's). Read your essay once at the end and fix what you spot.\n\n"
     "Urdu: مضمون تین حصوں میں لکھیں — تعارف، جسم، اختتام۔ ترجمہ معنی کا کریں، لفظ بہ لفظ نہیں۔"),
    ("Urdu", 10, "Urdu Grammar: Tarkeeb aur Balaghat", "اردو گرامر: ترکیب اور بلاغت",
     "Tarkeeb (ترکیب) is the study of how words join to make sentences. Every sentence has a fail (فعل, verb) "
     "and usually a fael (فاعل, the doer) and mafool (مفعول, the object). In 'Ali ne kitaab parhi' (علی نے کتاب پڑھی), "
     "Ali is the fael, kitaab is the mafool, and parhi is the fail. The board exam asks you to do tarkeeb of given sentences.\n\n"
     "Balaghat (بلاغت) is the art of beautiful, effective speech. Its two famous tools are tashbeeh (تشبیہ, simile) — "
     "comparing one thing to another with 'like' or 'as', e.g. 'chehra chaand jaisa' (چہرہ چاند جیسا) — "
     "and istiara (استعارہ, metaphor), where the comparison is direct, e.g. calling a brave man 'sher' (شیر, lion).\n\n"
     "Other tools are mubaligha (مبالغہ, exaggeration) and talmeeh (تلمیح, a hint at a known story or event). "
     "In the exam, identify the tool in a given sher and explain it in one or two lines, with the example quoted.\n\n"
     "Urdu: ترکیب جملے کی بناوٹ ہے اور بلاغت خوبصورت کلام کا فن ہے۔ تشبیہ موازنے کو 'جیسا' سے دکھاتی ہے۔"),
]

# title -> list of (difficulty, question, [A, B, C, D], correct, explanation)
QUESTIONS_9_10 = {
    "Motion & Newton's Laws of Motion": [
        (3, "A car travels 120 km in 2 hours. What is its speed?", ["40 km/h", "60 km/h", "120 km/h", "240 km/h"], "B", "Speed = distance ÷ time = 120 ÷ 2 = 60 km/h."),
        (3, "What is Newton's second law?", ["F = ma", "F = m/a", "F = a/m", "F = mv"], "A", "Force equals mass times acceleration: F = ma."),
        (3, "Why do you jerk forward when a bus stops suddenly?", ["Gravity", "Inertia — your body keeps moving", "Friction", "Magnetism"], "B", "Inertia: your body keeps moving forward when the bus stops."),
        (3, "Which is an example of Newton's third law?", ["A rocket rising as gases push down", "A ball rolling downhill", "A book on a table", "A car parked"], "A", "The rocket pushes gases down; the gases push the rocket up with equal force."),
    ],
    "Atoms, Molecules & the Periodic Table": [
        (3, "What is the atomic number of carbon?", ["4", "6", "8", "12"], "B", "Carbon has 6 protons, so its atomic number is 6."),
        (3, "What is the formula of a water molecule?", ["H2O", "CO2", "O2", "H2"], "A", "Water is two hydrogen atoms and one oxygen atom: H2O."),
        (3, "Which group of elements hardly reacts at all?", ["Group 1", "Group 2", "Group 17", "Group 18 (noble gases)"], "D", "Group 18 noble gases, like helium and neon, hardly react."),
        (3, "What is in the nucleus of an atom?", ["Electrons only", "Protons and neutrons", "Protons and electrons", "Neutrons only"], "B", "The nucleus is made of protons (positive) and neutrons (no charge)."),
    ],
    "Cell Structure & Organisation": [
        (3, "Who first saw cells under a microscope in 1665?", ["Robert Hooke", "Charles Darwin", "Gregor Mendel", "Louis Pasteur"], "A", "Robert Hooke first saw cells in 1665, looking at cork."),
        (3, "Which part of the cell releases energy from food?", ["Nucleus", "Chloroplast", "Mitochondria", "Cell wall"], "C", "Mitochondria release energy from food by respiration."),
        (3, "Which part is found in plant cells but not animal cells?", ["Mitochondria", "Nucleus", "Cell wall", "Cytoplasm"], "C", "Plant cells have a cell wall for strength; animal cells do not."),
        (3, "What is the correct order of organisation?", ["Organ → tissue → cell → system", "Cell → tissue → organ → system", "Tissue → cell → system → organ", "System → organ → cell → tissue"], "B", "Cells form tissues, tissues form organs, organs form systems."),
    ],
    "The Ideology of Pakistan & the Pakistan Movement": [
        (3, "What does the Two-Nation Theory say?", ["Muslims and Hindus are two separate nations", "All Indians are one nation", "Pakistan should join India", "Religion has no role in politics"], "A", "The Two-Nation Theory says Muslims and Hindus are two separate nations."),
        (3, "When was the Lahore Resolution passed?", ["23 March 1940", "14 August 1947", "3 June 1947", "23 March 1930"], "A", "The Lahore Resolution was passed on 23 March 1940."),
        (3, "Who proposed a separate Muslim state in his Allahabad address of 1930?", ["Sir Syed Ahmed Khan", "Allama Iqbal", "Quaid-e-Azam", "Liaquat Ali Khan"], "B", "Allama Iqbal proposed a separate Muslim state in 1930."),
        (3, "When was the All-India Muslim League founded?", ["1857", "1906", "1930", "1940"], "B", "The Muslim League was founded in Dhaka in 1906."),
    ],
    "Number Systems & Data Representation": [
        (3, "How many bits make one byte?", ["2", "4", "8", "16"], "C", "Eight bits make one byte."),
        (3, "What is decimal 13 in binary?", ["1011", "1101", "1110", "1001"], "B", "13 = 8 + 4 + 1, so in binary it is 1101."),
        (3, "What is binary 1010 in decimal?", ["8", "9", "10", "12"], "C", "1010 = 8 + 0 + 2 + 0 = 10."),
        (3, "How many bytes are in one kilobyte?", ["100", "512", "1000", "1024"], "D", "1024 bytes make one kilobyte."),
    ],
    "Sets, Real Numbers & Matrices": [
        (3, "For A = {1, 2, 3} and B = {2, 3, 4}, what is A ∩ B?", ["{1, 2, 3, 4}", "{2, 3}", "{1, 4}", "{1, 2}"], "B", "The intersection has only the elements common to both: {2, 3}."),
        (3, "Which number is irrational?", ["1/2", "0.75", "√2", "3"], "C", "√2 is irrational — its decimal never ends and never repeats."),
        (3, "What is the order of a matrix with 2 rows and 3 columns?", ["3×2", "2×3", "5", "6"], "B", "Order is written rows × columns: 2×3."),
        (3, "When can two matrices be added?", ["Always", "Only if they have the same order", "Only if they are square", "Never"], "B", "Matrices can be added only if they have the same order."),
    ],
    "Comprehension, Summary & Formal Letters": [
        (3, "In a comprehension answer, what should you always give for a true/false question?", ["A guess", "The reason from the passage", "A long story", "Nothing"], "B", "Always give the reason from the passage for true/false answers."),
        (3, "How long should a summary be?", ["The same as the passage", "About one-third of the passage", "Twice the passage", "One word"], "B", "A summary is about one-third of the passage, in your own words."),
        (3, "Where does the subject line go in a formal letter?", ["At the very end", "Before the salutation, after the receiver's address", "In the middle of the body", "Nowhere"], "B", "The subject line goes after the receiver's address, before the salutation."),
        (3, "Which of these is a formal letter?", ["A letter to the headteacher asking for leave", "A letter to a friend about a cricket match", "A birthday card", "A shopping list"], "A", "A letter to the headteacher is formal — it needs the fixed format and polite language."),
    ],
    "Urdu Adab: Ghazal aur Nazm": [
        (3, "What is the first sher of a ghazal called?", ["Maqta", "Matla", "Qafia", "Radeef"], "B", "The first sher is the matla — it has the rhyme in both lines."),
        (3, "What is the poet's pen-name in a ghazal called?", ["Qafia", "Radeef", "Takhallus", "Matla"], "C", "The pen-name is the takhallus, often in the last sher (maqta)."),
        (3, "Who is a great classical ghazal poet?", ["Mirza Ghalib", "Allama Iqbal the scientist", "Faiz the cricketer", "Mir the king"], "A", "Mirza Ghalib is one of the great classical ghazal poets."),
        (3, "How is a nazm different from a ghazal?", ["A nazm follows one subject from start to finish", "A nazm has no rhyme at all", "A nazm is always in English", "A nazm has only one line"], "A", "All the lines of a nazm follow one subject from start to finish."),
    ],
    "Electricity, Circuits & Ohm's Law": [
        (3, "What is Ohm's law?", ["V = IR", "V = I/R", "V = R/I", "V = I + R"], "A", "Ohm's law: voltage equals current times resistance, V = IR."),
        (3, "A 12 V battery drives 2 A through a bulb. What is the bulb's resistance?", ["24 Ω", "6 Ω", "10 Ω", "14 Ω"], "B", "R = V/I = 12/2 = 6 Ω."),
        (3, "Why is house wiring done in parallel?", ["It is cheaper", "If one bulb fails, the others stay lit", "It uses less wire", "It gives more voltage"], "B", "In parallel, each branch gets full voltage and one failure does not stop the others."),
        (3, "What does a fuse do?", ["Makes the current bigger", "Melts and breaks the circuit if current gets too high", "Stores electricity", "Changes AC to DC"], "B", "A fuse is a thin wire that melts and breaks the circuit when current is too high."),
    ],
    "Chemical Equations, Acids, Bases & Salts": [
        (3, "Balance: 2H2 + O2 → ?", ["H2O", "2H2O", "H2O2", "2HO"], "B", "2H2 + O2 → 2H2O balances: 4 H and 2 O on each side."),
        (3, "What is the pH of a neutral solution?", ["0", "7", "14", "1"], "B", "pH 7 is neutral; below 7 is acidic, above 7 is alkaline."),
        (3, "What do an acid and a base make when they react?", ["Only water", "A salt and water", "Only a gas", "Nothing"], "B", "Acid + base → salt + water (neutralisation)."),
        (3, "Which one is an acid?", ["NaOH", "HCl", "NaCl", "Lime water"], "B", "Hydrochloric acid (HCl) is an acid; NaOH is a base and NaCl is a salt."),
    ],
    "Heredity & Genetics": [
        (3, "How many chromosomes are in a human body cell?", ["23", "46", "44", "48"], "B", "Humans have 46 chromosomes in each body cell — 23 from each parent."),
        (3, "What are genes made of?", ["Protein only", "DNA", "Fat", "Water"], "B", "Genes are made of DNA."),
        (3, "Who discovered the basic laws of inheritance with pea plants?", ["Charles Darwin", "Gregor Mendel", "Robert Hooke", "Louis Pasteur"], "B", "Gregor Mendel discovered the laws of inheritance in the 1860s."),
        (3, "What does a Punnett square help predict?", ["The height of a plant", "The chances of a child inheriting a trait", "The age of a cell", "The weight of DNA"], "B", "A Punnett square predicts the chances of inheriting a trait."),
    ],
    "Constitutional Development of Pakistan": [
        (3, "When did Pakistan's first constitution come?", ["1947", "1956", "1962", "1973"], "B", "The first constitution came in 1956."),
        (3, "Which constitution gave Pakistan a presidential system?", ["1956", "1962", "1973", "None"], "B", "The 1962 constitution, under President Ayub Khan, was presidential."),
        (3, "When did the present constitution come into force?", ["14 August 1973", "23 March 1940", "10 April 1956", "14 August 1947"], "A", "The 1973 constitution came into force on 14 August 1973."),
        (3, "What did the 18th Amendment (2010) do?", ["Abolished the provinces", "Gave more powers to the provinces", "Made a new capital", "Changed the flag"], "B", "The 18th Amendment gave more powers to the provinces."),
    ],
    "Programming in C: Basics & Control Structures": [
        (3, "What does printf() do in C?", ["Reads input", "Prints text on the screen", "Adds numbers", "Closes the program"], "B", "printf() prints text on the screen."),
        (3, "What ends every C statement?", ["A full stop", "A semicolon", "A comma", "A colon"], "B", "Every C statement ends with a semicolon."),
        (3, "Which is the correct way to declare an integer variable?", ["int age;", "integer age;", "age int;", "var age;"], "A", "In C you declare an integer with 'int age;'."),
        (3, "What does a for loop do?", ["Decides one path", "Repeats steps a fixed number of times", "Prints once", "Stops the program"], "B", "A for loop repeats steps a fixed number of times."),
    ],
    "Quadratic Equations & Trigonometry": [
        (3, "Solve x² − 5x + 6 = 0.", ["x = 1 or 6", "x = 2 or 3", "x = −2 or −3", "x = 5 or 6"], "B", "(x − 2)(x − 3) = 0, so x = 2 or x = 3."),
        (3, "What is the discriminant of ax² + bx + c = 0?", ["b² − 4ac", "b² + 4ac", "2a", "−b/2a"], "A", "The discriminant is b² − 4ac."),
        (3, "In a right-angled triangle, sin θ = ?", ["adjacent/hypotenuse", "opposite/hypotenuse", "opposite/adjacent", "hypotenuse/opposite"], "B", "sin θ = opposite ÷ hypotenuse."),
        (3, "What is sin 30°?", ["1", "√3/2", "1/2", "0"], "C", "sin 30° = 1/2."),
    ],
    "Essay Writing & Translation": [
        (3, "How long should a board essay be?", ["50 words", "About 200–250 words", "1000 words", "10 words"], "B", "A board essay is about 200–250 words."),
        (3, "How should you translate a sentence?", ["Word by word", "By its meaning, after finding the tense", "By guessing", "By copying the Urdu words"], "B", "Translate the meaning — not word by word — after finding the tense."),
        (3, "Which is correct?", ["He go to school.", "He goes to school.", "He going to school.", "He gone to school."], "B", "'He goes' — the verb agrees with 'He'."),
        (3, "What is the Urdu of 'Honesty is the best policy'?", ["ایمانداری بہترین حکمت عملی ہے", "ایمانداری بری ہے", "جھوٹ اچھا ہے", "پالیسی اچھی نہیں"], "A", "'Honesty is the best policy' means 'ایمانداری بہترین حکمت عملی ہے'."),
    ],
    "Urdu Grammar: Tarkeeb aur Balaghat": [
        (3, "In 'Ali ne kitaab parhi', who is the fael (فاعل)?", ["Kitaab", "Parhi", "Ali", "Ne"], "C", "Ali is the doer — the fael."),
        (3, "What is tashbeeh (تشبیہ)?", ["A direct metaphor", "A simile — comparing with 'like' or 'as'", "An exaggeration", "A rhyme"], "B", "Tashbeeh is a simile: comparing one thing to another with 'jaisa' or 'like'."),
        (3, "'Chehra chaand jaisa' is an example of…", ["Istiara", "Tashbeeh", "Mubaligha", "Talmeeh"], "B", "'Chehra chaand jaisa' (face like the moon) is a tashbeeh."),
        (3, "What is istiara (استعارہ)?", ["A simile with 'like'", "A direct metaphor — calling a brave man 'sher'", "A question", "A full stop"], "B", "Istiara is a direct metaphor, like calling a brave man a lion (sher)."),
    ],
}
