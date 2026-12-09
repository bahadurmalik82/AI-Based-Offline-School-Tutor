"""Curriculum: Classes 6-8, the 9 existing subjects (27 lessons, 108 questions).

Difficulty follows the existing convention: class 6 -> 1, classes 7-8 -> 2.
Content is real Pakistan National Curriculum / Sindh Textbook Board
material, written in the same simple-English style as Classes 1-5:
3-5 short paragraphs, with a short Urdu (or Sindhi) line at the end.
"""
# subject, level, title, second-language title, body
LESSONS_6_8 = [
    ("Maths", 6, "Fractions, Decimals & Ratios", "کسر، اعشاریہ اور تناسب",
     "A fraction is a part of a whole, like 3/4 of a roti. A decimal is another way to write the same idea: "
     "0.75 is the same as 3/4. To change a fraction to a decimal, divide the top number by the bottom number: "
     "3 ÷ 4 = 0.75.\n\n"
     "A ratio compares two amounts. If a class has 12 boys and 8 girls, the ratio of boys to girls is 12:8, "
     "which simplifies to 3:2. Ratios are used in cooking, maps and mixing paint.\n\n"
     "To add fractions, first make the bottoms the same. 1/2 + 1/4 = 2/4 + 1/4 = 3/4. "
     "Always check your answer: is it bigger than each part you added?\n\n"
     "Urdu: کسر پورے کا حصہ ہے، اعشاریہ اسی کو دوسری طرح لکھتا ہے، اور تناسب دو مقداروں کا موازنہ کرتا ہے۔"),
    ("English", 6, "Tenses & Sentence Types", "زمانے اور جملوں کی اقسام",
     "English has three main tenses. The present tense talks about now: 'She reads.' "
     "The past tense talks about before: 'She read.' The future tense talks about later: 'She will read.' "
     "Learn the past forms of common verbs: go–went, eat–ate, see–saw, write–wrote.\n\n"
     "There are four kinds of sentences. A statement tells something: 'The sun is hot.' "
     "A question asks something: 'Is the sun hot?' A command tells someone to do something: 'Close the door.' "
     "An exclamation shows strong feeling: 'What a beautiful day!'\n\n"
     "Every sentence needs a subject (who or what) and a verb (the action). "
     "'The cat (subject) sleeps (verb).' Check your sentences: do they have both?\n\n"
     "Urdu: انگریزی میں تین زمانے ہیں — حال، ماضی اور مستقبل۔ جملے کی چار اقسام ہیں۔"),
    ("Science", 6, "Cells: The Building Blocks of Life", "خلیے: زندگی کی بنیادی اکائی",
     "All living things are made of tiny units called cells. A cell is the smallest unit of life. "
     "Your body has trillions of cells, while a tiny germ may be just one cell.\n\n"
     "A cell has parts that each do a job. The nucleus is the control centre — it holds the instructions for the cell. "
     "The cytoplasm is the jelly-like part where most work happens. The cell membrane is the thin skin that lets "
     "things in and out. Plant cells also have a cell wall and chloroplasts, which catch sunlight to make food.\n\n"
     "Cells group together to make tissues, tissues make organs, and organs make systems — like the digestive system. "
     "The microscope, invented hundreds of years ago, lets us see cells for the first time.\n\n"
     "Urdu: تمام جاندار خلیوں سے بنے ہیں۔ خلیہ زندگی کی سب سے چھوٹی اکائی ہے۔"),
    ("Urdu", 6, "Urdu Mazmoon: Essay Writing", "اردو مضمون لکھنا",
     "A mazmoon (مضمون) is an essay — a piece of writing about one topic. A good mazmoon has three parts: "
     "a tameed (تمہید, introduction), a jism (جسم, body) and a khaatma (خاتمہ, conclusion).\n\n"
     "In the tameed, introduce the topic in two or three sentences. In the jism, give your ideas one by one, "
     "each in its own paragraph, with an example where you can. In the khaatma, finish with your own thought "
     "or a lesson — never start a new idea at the end.\n\n"
     "Good mazmoon topics for your class are 'Mera School' (میرا اسکول), 'Meri Maa' (میری ماں) and "
     "'Waqt ki Pabandi' (وقت کی پابندی). Write in simple, clear Urdu and read your mazmoon aloud to check it.\n\n"
     "Urdu: اچھے مضمون کے تین حصے ہوتے ہیں: تمہید، جسم اور خاتمہ۔"),
    ("Sindhi", 6, "Shah Abdul Latif Bhittai", "شاهه عبداللطيف ڀٽائي",
     "Shah Abdul Latif Bhittai (1689–1752) is the greatest poet of Sindh. His book of poetry is called "
     "Shah Jo Risalo (شاهه جو رسالو). People in Sindh still sing his verses today, hundreds of years later.\n\n"
     "Bhittai wrote about the lives of ordinary people — farmers, fishermen, potters and women carrying water. "
     "His most famous stories are of Sassui-Punhun, Sohni-Mehar and Umar-Marvi, which teach love, courage "
     "and faithfulness. His shrine is at Bhit Shah, near Hala in Sindh, where people gather every year for his urs.\n\n"
     "His message is simple: love God, be kind to people, and stay true to your land. "
     "Sindhi is proud of Bhittai, and his poetry is part of our school books.\n\n"
     "Sindhi: شاهه عبداللطيف ڀٽائي سنڌ جو عظيم شاعر آهي. سندس ڪتاب 'شاهه جو رسالو' آهي."),
    ("Islamiat", 6, "Seerat-un-Nabi: The Early Life of the Prophet", "سیرت النبی: بچپن اور جوانی",
     "Prophet Muhammad (peace be upon him) was born in Makkah in 570 CE, in the Year of the Elephant. "
     "His father Abdullah had passed away before his birth, and his mother Amina raised him in his early years. "
     "He was nursed in the desert by Halima Sadia, as was the custom of Makkah.\n\n"
     "As a young man he was known as Al-Amin (the Trustworthy) and As-Sadiq (the Truthful), because people "
     "trusted him with their goods and believed his words. He worked as a trader and travelled to Syria "
     "with his uncle Abu Talib. At the age of 25 he married Hazrat Khadijah (may Allah be pleased with her).\n\n"
     "At the age of 40, in the cave of Hira, the first revelation of the Holy Quran came to him: "
     "'Iqra' — Read. From that day he began to call people to the worship of one Allah.\n\n"
     "Urdu: حضرت محمد ﷺ مکہ میں 570 عیسوی میں پیدا ہوئے۔ لوگ آپ کو الصادق اور الامین کہتے تھے۔"),
    ("Social Studies", 6, "The Indus Valley Civilisation", "وادی سندھ کی تہذیب",
     "About 5,000 years ago, one of the world's first great civilisations grew along the Indus River in Sindh "
     "and Punjab. Its two big cities were Mohenjo-daro (in present-day Sindh, near Larkana) and Harappa (in Punjab).\n\n"
     "Mohenjo-daro was a planned city: straight streets, brick houses, covered drains and a Great Bath for "
     "washing. People grew wheat and barley, kept cattle, and traded beads and seals with faraway lands. "
     "Their writing, on small seals, has still not been fully read by scholars.\n\n"
     "The civilisation faded around 1900 BCE — scholars think rivers changed course and trade declined. "
     "Its ruins remind us that our land has been home to great cities for thousands of years.\n\n"
     "Urdu: وادی سندھ کی تہذیب دنیا کی قدیم تہذیبوں میں سے ایک ہے۔ موہنجودڑو اس کا بڑا شہر تھا۔"),
    ("Computer", 6, "Hardware & Software", "ہارڈویئر اور سافٹ ویئر",
     "A computer system has two parts: hardware and software. Hardware is what you can touch — the screen, "
     "keyboard, mouse, CPU, memory and hard disk. Software is what you cannot touch — the programs and apps "
     "that tell the hardware what to do.\n\n"
     "The CPU (Central Processing Unit) is the brain of the computer: it follows instructions and does the "
     "calculations. RAM is short-term memory — it forgets everything when the power goes off. "
     "The hard disk or SSD is long-term storage — your files stay there even when the computer is off.\n\n"
     "The operating system (like Windows or Linux) is the main software that manages the whole computer. "
     "Other software — browsers, games, word processors — runs on top of it. Without software, hardware is useless.\n\n"
     "Urdu: ہارڈویئر وہ ہے جسے چھو سکتے ہیں، سافٹ ویئر پروگرام ہیں جو ہارڈویئر کو ہدایت دیتے ہیں۔"),
    ("Life Skills", 6, "Time Management & Good Habits", "وقت کا انتظام اور اچھی عادتیں",
     "Time is the one thing we cannot get back. Good students plan their day: a fixed time for school, "
     "a fixed time for homework, a fixed time for play and a fixed time for sleep.\n\n"
     "Make a simple timetable and stick to it for one week. Do the hardest homework first, when your mind "
     "is fresh. Keep your books and bag ready the night before, so the morning is calm.\n\n"
     "Good habits grow slowly: reading a little every day, being on time, keeping promises, and saying sorry "
     "when you are wrong. Small good habits, repeated daily, build a strong character.\n\n"
     "Urdu: وقت کی قدر کریں۔ روزانہ کا سادہ ٹائم ٹیبل بنائیں اور اس پر عمل کریں۔"),
    ("Maths", 7, "Algebra: Letters in Maths", "الجبرا: ریاضی میں حروف",
     "Algebra uses letters to stand for numbers we do not know yet. If x + 5 = 12, then x = 7. "
     "The letter is called a variable, and the number beside it is called a coefficient: in 3x, 3 is the coefficient.\n\n"
     "To solve an equation, do the same thing to both sides. For 2x + 3 = 11, first take away 3 from both sides: "
     "2x = 8. Then divide both sides by 2: x = 4. Always check by putting the answer back in.\n\n"
     "Algebra is used everywhere: shopkeepers use it to find prices, engineers use it to design bridges, "
     "and scientists use it to describe how the world works. Learning it now makes later maths much easier.\n\n"
     "Urdu: الجبرا میں حروف نامعلوم نمبروں کی جگہ استعمال ہوتے ہیں۔ دونوں طرف ایک جیسا عمل کریں۔"),
    ("English", 7, "Reading Comprehension & Letter Writing", "تفہیم اور خط لکھنا",
     "Comprehension means understanding what you read. Read the passage twice: first for the main idea, "
     "then slowly for the details. Underline names, numbers and dates as you read. Then answer in your own words — "
     "copying whole lines from the passage is not good comprehension.\n\n"
     "A formal letter has a fixed shape: your address and the date at the top, a greeting (Dear Sir/Madam), "
     "a clear first line stating your purpose, two or three short paragraphs, and a polite ending "
     "(Yours faithfully / Yours sincerely) with your name.\n\n"
     "Common formal letters in school are: to the headteacher asking for leave, to the principal asking for "
     "a character certificate, and to the editor of a newspaper about a problem in your area. Keep them short and polite.\n\n"
     "Urdu: تفہیم کا مطلب ہے پڑھ کر سمجھنا۔ رسمی خط کی مقررہ شکل ہوتی ہے۔"),
    ("Science", 7, "Forces & Simple Machines", "قوتیں اور سادہ مشینیں",
     "A force is a push or a pull. Forces can move things, stop things, change their direction or change their shape. "
     "Gravity is the force that pulls everything towards the Earth — it is why a ball thrown up always comes down.\n\n"
     "Friction is the force that slows things down when they rub together. It helps us walk without slipping, "
     "but it also wears out bicycle tyres. Oil reduces friction in machines.\n\n"
     "Simple machines make work easier: the lever (a see-saw), the pulley (lifting water from a well), "
     "the inclined plane (a ramp), the wheel and axle, the screw and the wedge. A pair of scissors is two levers joined together.\n\n"
     "Urdu: قوت دھکا یا کھینچ ہوتی ہے۔ کشش ثقل ہر چیز کو زمین کی طرف کھینچتی ہے۔"),
    ("Urdu", 7, "Urdu Nasr aur Nazm", "اردو نثر اور نظم",
     "Urdu adab (ادب) has two big forms: nasr (نثر, prose) and nazm (نظم, poetry). "
     "Nasr is writing in ordinary sentences — stories, essays and letters. Nazm is writing in verse, with rhythm and rhyme.\n\n"
     "A ghazal (غزل) is a famous form of nazm: its couplets (sher, شعر) rhyme, and each couplet is complete in itself. "
     "Mir Taqi Mir and Mirza Ghalib are the great ghazal poets of Urdu. A nazm is different: all its lines "
     "follow one subject from start to finish, like Allama Iqbal's poems for children.\n\n"
     "In nasr, the afsana (افسانہ, short story) tells a complete story in a few pages. "
     "Read one afsana and one nazm every week, and notice how the poet chooses each word with care.\n\n"
     "Urdu: نثر عام جملوں میں لکھا جاتا ہے، نظم شاعری ہے۔ غزل کے شعر قافیے میں ہوتے ہیں۔"),
    ("Sindhi", 7, "Sindhi Grammar: Ism, Fail aur Sifat", "سنڌي گرامر: اسم، فعل ۽ صفت",
     "Sindhi grammar, like Urdu grammar, has three important parts. An Ism (اسم) is the name of a person, "
     "place or thing: 'Ali', 'Sukkur', 'kitaab'. A Fail (فعل) is a doing word: 'khaain' (کائڻ, to eat), "
     "'wanjan' (وڃڻ, to go), 'parhan' (پڙهڻ, to read).\n\n"
     "A Sifat (صفت) describes a thing: 'wadho' (وڏو, big), 'nandho' (ننڍو, small), 'sutho' (سٺو, good). "
     "A sentence needs an Ism and a Fail to be complete: 'Ali parhi tho' (علي پڙهي ٿو) — Ali is reading.\n\n"
     "Sindhi verbs change with time: past, present and future. 'Ali wayo' (he went), 'Ali wanjay tho' (he is going), "
     "'Ali weendo' (he will go). Practise changing one verb into all three times every day.\n\n"
     "Sindhi: اسم نالو، فعل ڪم، ۽ صفت خوبي ٻڌائي ٿي. جملو اسم ۽ فعل سان مڪمل ٿيندو آهي."),
    ("Islamiat", 7, "The Holy Quran & Its Teachings", "قرآن مجید اور اس کی تعلیمات",
     "The Holy Quran is the final book of Allah, revealed to Prophet Muhammad (peace be upon him) over 23 years, "
     "starting in 610 CE. It has 114 Surahs and 30 paras (parts). The first revealed words were 'Iqra' — Read.\n\n"
     "The Quran teaches us to worship one Allah, to be honest, to help the poor, to respect parents, and to "
     "treat neighbours kindly. It is a guide for all of life — prayer, business, family and justice.\n\n"
     "We must read the Quran with wudu, with respect, and try to understand its meaning. "
     "Memorising even a few Surahs — Al-Fatiha, Al-Ikhlas, Al-Falaq and An-Nas — is a good start for every Muslim child.\n\n"
     "Urdu: قرآن مجید اللہ کی آخری کتاب ہے۔ اس میں 114 سورتیں ہیں۔ اس کی تعلیمات زندگی کی رہنمائی کرتی ہیں۔"),
    ("Social Studies", 7, "The Geography of Pakistan", "پاکستان کا جغرافیہ",
     "Pakistan lies in South Asia, between 24° and 37° North. Its neighbours are India in the east, Afghanistan "
     "and Iran in the west, China in the north, and the Arabian Sea in the south. It covers about 796,095 square kilometres.\n\n"
     "Pakistan has four provinces — Punjab, Sindh, Khyber Pakhtunkhwa and Balochistan — plus Gilgit-Baltistan and "
     "Azad Jammu and Kashmir. The great Indus River flows from the northern mountains through the plains to the sea.\n\n"
     "The north has high mountains (K2, the world's second-highest peak, stands in the Karakoram), the west has "
     "dry plateaus, and the east and south have fertile plains where wheat, rice and cotton grow.\n\n"
     "Urdu: پاکستان جنوبی ایشیا میں ہے۔ دریائے سندھ شمال سے جنوب تک بہتا ہے۔ کے ٹو دنیا کی دوسری بلند ترین چوٹی ہے۔"),
    ("Computer", 7, "Programming Logic: Steps & Flowcharts", "پروگرامنگ کی منطق: مراحل اور فلو چارٹ",
     "A program is a list of steps a computer follows to solve a problem. Before writing any program, "
     "we plan the steps in plain words — this plan is called an algorithm. Example: to make tea, the steps are "
     "boil water, add tea leaves, add milk, add sugar, pour and serve. A computer program is the same idea, written precisely.\n\n"
     "A flowchart draws the steps with shapes: an oval for Start/End, a rectangle for a step, a diamond for a "
     "decision (yes/no), and arrows to show the order. Flowcharts help us see mistakes before we write code.\n\n"
     "Computers make decisions with conditions: 'IF it is raining, take an umbrella, ELSE go without one.' "
     "This IF-ELSE idea is in every program, from games to banking apps.\n\n"
     "Urdu: پروگرام مسئلہ حل کرنے کے مراحل کی فہرست ہے۔ فلو چارٹ مراحل کو شکلوں سے دکھاتا ہے۔"),
    ("Life Skills", 7, "Health, First Aid & Safety", "صحت، ابتدائی طبی امداد اور حفاظت",
     "First aid is the first help given to an injured person before a doctor arrives. Knowing a little first aid "
     "can save a life. The first rule is: stay calm, and call an adult or 1122 (Rescue) for serious injuries.\n\n"
     "For a small cut: wash it with clean water, press a clean cloth on it to stop the bleeding, then cover it "
     "with a bandage. For a burn: cool it with clean running water for ten minutes — never put toothpaste or oil on it. "
     "For a nosebleed: sit up, lean forward slightly, and pinch the soft part of the nose for ten minutes.\n\n"
     "Preventing accidents is better than treating them: never play near a road, never touch electric wires, "
     "never drink from an unknown bottle, and never swim alone in a canal or river.\n\n"
     "Urdu: ابتدائی طبی امداد زخمی کی پہلی مدد ہے۔ سنگین چوٹ پر 1122 پر کال کریں۔"),
    ("Maths", 8, "Geometry: Angles, Triangles & Circles", "جیومیٹری: زاویے، مثلث اور دائرے",
     "Geometry is the maths of shapes. An angle is made when two lines meet. A right angle is 90°. "
     "An acute angle is less than 90°, an obtuse angle is more than 90° but less than 180°, and a straight angle is 180°.\n\n"
     "A triangle has three sides and three angles, and its angles always add up to 180°. "
     "A triangle with all sides equal is equilateral; with two equal sides it is isosceles; with all sides different it is scalene. "
     "A triangle with one right angle is a right-angled triangle.\n\n"
     "A circle is a round shape where every point on the edge is the same distance from the centre. "
     "That distance is the radius. The distance across the whole circle through the centre is the diameter — twice the radius. "
     "The distance around the circle is the circumference: C = 2 × π × r, where π is about 3.14.\n\n"
     "Urdu: زاویوں، مثلثوں اور دائروں کا علم جیومیٹری کہلاتا ہے۔ مثلث کے زاویوں کا مجموعہ 180 درجے ہوتا ہے۔"),
    ("English", 8, "Precis Writing & Grammar", "خلاصہ نویسی اور گرامر",
     "A precis (خلاصہ) is a short version of a long passage that keeps all the main ideas and drops the examples "
     "and extra words. A good precis is about one-third the length of the original, written in your own words, "
     "with a title of its own.\n\n"
     "To write a precis: read the passage twice, underline the main points, write them as short notes, "
     "then join the notes into a smooth paragraph. Never copy whole sentences, and never add your own opinion.\n\n"
     "Grammar to watch in Class 8: subject-verb agreement ('He goes', not 'He go'), the correct use of "
     "articles (a, an, the), and prepositions (in, on, at, to, for). One grammar mistake can change the meaning of a sentence.\n\n"
     "Urdu: خلاصہ اصل عبارت کا ایک تہائی مختصر ورژن ہوتا ہے، جو اپنے الفاظ میں لکھا جاتا ہے۔"),
    ("Science", 8, "Electricity & Magnetism", "بجلی اور مقناطیسیت",
     "Electricity is the flow of tiny charged particles called electrons through a wire. "
     "A cell or battery pushes the electrons around a circuit. A switch opens or closes the circuit: "
     "when the circuit is closed, current flows and the bulb lights; when it is open, nothing flows.\n\n"
     "Conductors, like copper wire, let electricity pass easily. Insulators, like plastic and rubber, "
     "do not let it pass — that is why wires are covered in plastic, to keep us safe. "
     "Never touch a broken wire or a switch with wet hands.\n\n"
     "A magnet attracts iron, nickel and cobalt. Every magnet has a north pole and a south pole: "
     "like poles push each other away, unlike poles pull together. The Earth itself acts like a giant magnet — "
     "that is why a compass needle always points north.\n\n"
     "Urdu: بجلی الیکٹرانوں کا بہاؤ ہے۔ تانبا موصل ہے اور پلاسٹک عازل ہے۔ مقناطیس لوہے کو کھینچتا ہے۔"),
    ("Urdu", 8, "Urdu Adab: Famous Poets", "اردو ادب: مشہور شعراء",
     "Urdu poetry has great masters. Mir Taqi Mir (1723–1810), called Khuda-e-Sukhan (God of Poetry), "
     "wrote ghazals of deep sadness and simple beauty. Mirza Ghalib (1797–1869) wrote ghazals full of "
     "difficult, beautiful ideas that people still quote today.\n\n"
     "Allama Muhammad Iqbal (1877–1938), our national poet, wrote for the awakening of Muslims. "
     "His poems 'Lab Pe Aati Hai Dua' and 'Bachay ki Dua' are loved by children, and his idea of Khudi "
     "(selfhood) teaches us to believe in ourselves. His birthday, 9 November, is Iqbal Day.\n\n"
     "In the modern age, Faiz Ahmed Faiz wrote poetry of hope and justice, and Parveen Shakir wrote "
     "ghazals with a fresh, gentle voice. Reading one ghazal a week, slowly, with its meaning, builds real love for Urdu.\n\n"
     "Urdu: میر تقی میر، غالب اور علامہ اقبال اردو کے عظیم شعراء ہیں۔ اقبال ہمارے قومی شاعر ہیں۔"),
    ("Sindhi", 8, "Sindh ki Saqafat aur Tareekh", "سنڌ جي ثقافت ۽ تاريخ",
     "Sindh has one of the oldest cultures in the world. Its people are known for hospitality — a guest is "
     "treated like a blessing. Sindhi culture shows in its ajrak (the block-printed shawl), its topi (cap), "
     "its folk music, and its food: sai bhaji, Sindhi biryani and lassi.\n\n"
     "Sindh's history runs from Mohenjo-daro, through the Arab arrival under Muhammad bin Qasim in 711 CE, "
     "the Soomra and Samma rulers, the Talpur Mirs, and the British period. In 1843 the British took Sindh, "
     "and in 1947 Sindh became part of Pakistan. The Sindh Assembly was the first to pass a resolution for Pakistan, in 1943.\n\n"
     "Sindh's Sufi saints — Shah Abdul Latif Bhittai, Lal Shahbaz Qalandar and Sachal Sarmast — taught love, "
     "peace and tolerance. Their shrines at Bhit Shah, Sehwan and Daraza are visited by thousands every year.\n\n"
     "Sindhi: سنڌ جي ثقافت ۾ اجرڪ، ٽوپي، لوڪ موسيقي ۽ مهمان نوازي شامل آهي. سنڌ جي تاريخ موهن جو دڙو کان شروع ٿئي ٿي."),
    ("Islamiat", 8, "The Khulafa-e-Rashideen", "خلفائے راشدین",
     "After the Prophet Muhammad (peace be upon him), the Muslim community was led by the Khulafa-e-Rashideen — "
     "the Rightly Guided Caliphs. There were four: Hazrat Abu Bakr Siddique, Hazrat Umar Farooq, Hazrat Usman Ghani "
     "and Hazrat Ali (may Allah be pleased with them all).\n\n"
     "Hazrat Abu Bakr (632–634 CE) united the Muslims and had the Quran collected in one book. "
     "Hazrat Umar (634–644 CE) expanded the Islamic state from Persia to Egypt and set up courts, a treasury "
     "and a calendar. He was known for his justice — he walked the streets at night to check on the poor.\n\n"
     "Hazrat Usman (644–656 CE) had the Quran copied and sent to all parts of the state. "
     "Hazrat Ali (656–661 CE) was known for his knowledge and bravery. Their time is remembered as the best "
     "example of just and simple leadership in Islamic history.\n\n"
     "Urdu: خلفائے راشدین چار تھے: ابوبکر، عمر، عثمان اور علی رضی اللہ عنہم۔ ان کا دور عدل کی مثال ہے۔"),
    ("Social Studies", 8, "Pakistan's Constitution & Citizenship", "پاکستان کا آئین اور شہریت",
     "A constitution is the set of basic rules by which a country is run. Pakistan's current constitution "
     "was made in 1973. It says Pakistan is an Islamic Republic, and it gives every citizen fundamental rights: "
     "freedom of speech, freedom of religion, equality before the law, and the right to education.\n\n"
     "The constitution divides power into three parts: the legislature (Parliament) makes laws, the executive "
     "(the government) runs the country, and the judiciary (the courts) makes sure the laws are followed. "
     "This division keeps any one part from becoming too powerful.\n\n"
     "Rights come with duties: a good citizen follows the law, pays taxes, votes honestly, keeps the country "
     "clean, and respects the rights of others. Rights without duties make a weak nation.\n\n"
     "Urdu: آئین ملک چلانے کے بنیادی قوانین ہیں۔ پاکستان کا آئین 1973 میں بنا۔ حقوق کے ساتھ فرائض بھی ہیں۔"),
    ("Computer", 8, "Data, Databases & Spreadsheets", "ڈیٹا، ڈیٹا بیس اور اسپریڈ شیٹ",
     "Data is raw facts: numbers, names, dates. Information is data that has been organised so it means something — "
     "for example, a list of marks becomes information when we find the class average.\n\n"
     "A database is an organised collection of data stored on a computer. A school database might have one table "
     "for students and one for marks. Each row is one record (one student), and each column is one field (name, class, marks). "
     "Searching a database is far faster than searching paper files.\n\n"
     "A spreadsheet (like Excel or Google Sheets) is a grid of rows and columns. You can type numbers, add them with "
     "formulas like =SUM(A1:A10), and make charts. Shopkeepers, teachers and offices use spreadsheets every day.\n\n"
     "Urdu: ڈیٹا خام حقائق ہیں، معلومات منظم ڈیٹا ہے۔ ڈیٹا بیس ڈیٹا کا منظم مجموعہ ہے۔"),
    ("Life Skills", 8, "Study Skills & Career Dreams", "مطالعے کی مہارتیں اور کیریئر کے خواب",
     "Good study is not about long hours — it is about smart habits. Study in short, focused blocks of 25–30 minutes, "
     "then take a 5-minute break. Revise the same topic after one day, after one week, and after one month: "
     "this spaced revision is how memory really works.\n\n"
     "Before an exam, make a revision plan: list every chapter, mark the hard ones, and give them more days. "
     "Sleep well the night before an exam — a tired brain forgets what it learned.\n\n"
     "Start thinking about your future now. A doctor, teacher, engineer, farmer, soldier, artist or shopkeeper — "
     "every honest job serves the country. Choose a dream, find out what education it needs, and work towards it one step at a time.\n\n"
     "Urdu: ہوشیاری سے پڑھیں — تھوڑا تھوڑا، بار بار دہرائیں۔ اپنے مستقبل کا خواب ابھی سے چنیں۔"),
]

# title -> list of (difficulty, question, [A, B, C, D], correct, explanation)
QUESTIONS_6_8 = {
    "Fractions, Decimals & Ratios": [
        (1, "What is 3/4 as a decimal?", ["0.34", "0.75", "0.43", "3.4"], "B", "3 ÷ 4 = 0.75."),
        (1, "A class has 12 boys and 8 girls. What is the ratio of boys to girls?", ["12:8 = 3:2", "8:12 = 2:3", "12:8 = 2:1", "8:12 = 4:3"], "A", "12:8 simplifies by dividing both by 4 to 3:2."),
        (1, "What is 1/2 + 1/4?", ["2/6", "3/4", "1/6", "2/4"], "B", "1/2 = 2/4, so 2/4 + 1/4 = 3/4."),
        (1, "Which is the same as 0.5?", ["1/5", "1/2", "1/4", "5/10 only"], "B", "0.5 is five tenths, which is the same as 1/2."),
    ],
    "Tenses & Sentence Types": [
        (1, "Which sentence is in the past tense?", ["She reads.", "She read.", "She will read.", "She is reading."], "B", "'Read' here is the past form — it already happened."),
        (1, "What is the past of 'go'?", ["goed", "went", "gone to", "going"], "B", "The past of 'go' is 'went'."),
        (1, "Which is a question?", ["The sun is hot.", "Is the sun hot?", "Close the door.", "What a hot day!"], "B", "A question asks something and ends with a question mark."),
        (1, "In 'The cat sleeps', what is the verb?", ["The", "cat", "sleeps", "a"], "C", "'Sleeps' is the action — it is the verb."),
    ],
    "Cells: The Building Blocks of Life": [
        (1, "What is a cell?", ["A small animal", "The smallest unit of life", "A kind of stone", "A part of a machine"], "B", "A cell is the smallest unit of life."),
        (1, "Which part of the cell is its control centre?", ["Cytoplasm", "Cell membrane", "Nucleus", "Cell wall"], "C", "The nucleus holds the instructions and controls the cell."),
        (1, "Which part is found in plant cells but not in animal cells?", ["Nucleus", "Cytoplasm", "Chloroplast", "Cell membrane"], "C", "Chloroplasts catch sunlight to make food — only plant cells have them."),
        (1, "Cells group together to make…", ["tissues", "rivers", "mountains", "clouds"], "A", "Cells make tissues, tissues make organs, organs make systems."),
    ],
    "Urdu Mazmoon: Essay Writing": [
        (1, "What are the three parts of a mazmoon?", ["Start, stop, end", "Tameed, jism, khaatma", "Title, picture, name", "First, second, third"], "B", "A mazmoon has a tameed (introduction), jism (body) and khaatma (conclusion)."),
        (1, "What should the khaatma (conclusion) do?", ["Start a new idea", "Finish with your own thought or lesson", "List the alphabet", "Ask ten questions"], "B", "The conclusion finishes the essay — never start a new idea there."),
        (1, "Where do you give your ideas one by one?", ["In the tameed", "In the jism (body)", "In the title", "In the khaatma"], "B", "The body gives your ideas one by one, each in its own paragraph."),
        (1, "Which is a good mazmoon topic for your class?", ["Mera School", "The Moon's weight", "Aeroplane engines", "The deep sea"], "A", "'Mera School' is a topic you know well — a good mazmoon topic."),
    ],
    "Shah Abdul Latif Bhittai": [
        (1, "What is Shah Abdul Latif Bhittai's book of poetry called?", ["Shah Jo Risalo", "Shah Nama", "Gulistan", "Diwan-e-Ghalib"], "A", "His book is Shah Jo Risalo."),
        (1, "Where is Bhittai's shrine?", ["Lahore", "Bhit Shah", "Karachi", "Multan"], "B", "His shrine is at Bhit Shah, near Hala in Sindh."),
        (1, "Which story did Bhittai write about?", ["Sassui-Punhun", "Ali Baba", "Sindbad", "Aladdin"], "A", "Sassui-Punhun is one of his famous stories."),
        (1, "When did Bhittai live?", ["1689–1752", "1857–1900", "1947–1980", "1200–1250"], "A", "Bhittai lived from 1689 to 1752."),
    ],
    "Seerat-un-Nabi: The Early Life of the Prophet": [
        (1, "In which year was Prophet Muhammad (peace be upon him) born?", ["570 CE", "610 CE", "632 CE", "622 CE"], "A", "He was born in Makkah in 570 CE, the Year of the Elephant."),
        (1, "What did people call the young Muhammad (peace be upon him)?", ["Al-Amin (the Trustworthy)", "Al-Malik (the King)", "Al-Qadi (the Judge)", "Al-Tajir (the Merchant)"], "A", "People called him Al-Amin because they trusted him."),
        (1, "Where did the first revelation come?", ["In the Kaaba", "In the cave of Hira", "In Madinah", "In Syria"], "B", "The first revelation came in the cave of Hira."),
        (1, "What were the first revealed words?", ["Iqra — Read", "Pray", "Fast", "Give"], "A", "The first revealed words were 'Iqra' — Read."),
    ],
    "The Indus Valley Civilisation": [
        (1, "Which city is in present-day Sindh?", ["Harappa", "Mohenjo-daro", "Taxila", "Lahore"], "B", "Mohenjo-daro is in Sindh, near Larkana."),
        (1, "What was special about Mohenjo-daro's streets?", ["They were straight and planned", "They were made of gold", "They were underwater", "They had no drains"], "A", "Mohenjo-daro was a planned city with straight streets and covered drains."),
        (1, "What did the people of the Indus Valley grow?", ["Wheat and barley", "Tea and coffee", "Potatoes and tomatoes", "Only cotton"], "A", "They grew wheat and barley and kept cattle."),
        (1, "About how long ago did this civilisation grow?", ["500 years ago", "5,000 years ago", "50 years ago", "500,000 years ago"], "B", "The Indus Valley Civilisation grew about 5,000 years ago."),
    ],
    "Hardware & Software": [
        (1, "Which one is hardware?", ["A game", "The keyboard", "Windows", "A browser"], "B", "The keyboard is hardware — you can touch it."),
        (1, "Which one is software?", ["The screen", "The mouse", "A word processor", "The CPU"], "C", "A word processor is software — a program you cannot touch."),
        (1, "What does the CPU do?", ["Stores files forever", "Follows instructions and calculates", "Shows pictures", "Prints papers"], "B", "The CPU is the brain: it follows instructions and does calculations."),
        (1, "What happens to RAM when the power goes off?", ["It forgets everything", "It keeps everything", "It doubles", "It prints the files"], "A", "RAM is short-term memory — it forgets when the power goes off."),
    ],
    "Time Management & Good Habits": [
        (1, "What should you do first in your homework?", ["The easiest work", "The hardest work, when your mind is fresh", "Nothing", "Play first"], "B", "Do the hardest work first, when your mind is fresh."),
        (1, "Why keep your bag ready the night before?", ["So the morning is calm", "To forget it", "To make it heavy", "To lose your books"], "A", "Keeping things ready the night before makes the morning calm."),
        (1, "Which is a good habit?", ["Being on time", "Breaking promises", "Never reading", "Being late"], "A", "Being on time is a good habit."),
        (1, "What can we never get back?", ["A pencil", "Time", "A book", "A bag"], "B", "Time is the one thing we cannot get back."),
    ],
    "Algebra: Letters in Maths": [
        (2, "If x + 5 = 12, what is x?", ["5", "6", "7", "17"], "C", "12 − 5 = 7, so x = 7."),
        (2, "In 3x, what is 3 called?", ["Variable", "Coefficient", "Equation", "Answer"], "B", "The number beside the letter is the coefficient."),
        (2, "Solve: 2x + 3 = 11. What is x?", ["3", "4", "5", "7"], "B", "Take 3 from both sides: 2x = 8, then divide by 2: x = 4."),
        (2, "What is a variable?", ["A fixed number", "A letter standing for an unknown number", "A maths book", "A calculator"], "B", "A variable is a letter that stands for a number we do not know yet."),
    ],
    "Reading Comprehension & Letter Writing": [
        (2, "What is the first step in comprehension?", ["Copy the passage", "Read the passage twice — first for the main idea", "Guess the answers", "Skip the passage"], "B", "Read twice: first for the main idea, then slowly for the details."),
        (2, "In a formal letter, where do you write your address and the date?", ["At the end", "At the top", "In the middle", "Nowhere"], "B", "Your address and the date go at the top of a formal letter."),
        (2, "Which greeting is right for a formal letter to an unknown person?", ["Hi there!", "Dear Sir/Madam", "Hello friend", "Yo!"], "B", "'Dear Sir/Madam' is the correct formal greeting."),
        (2, "A good comprehension answer should be…", ["copied word for word", "in your own words", "left blank", "very long"], "B", "Answer in your own words — copying is not comprehension."),
    ],
    "Forces & Simple Machines": [
        (2, "What is a force?", ["A push or a pull", "A kind of food", "A shape", "A colour"], "A", "A force is a push or a pull."),
        (2, "What pulls everything towards the Earth?", ["Friction", "Gravity", "Magnetism", "Wind"], "B", "Gravity pulls everything towards the Earth."),
        (2, "What does friction do?", ["Speeds things up", "Slows things down when they rub together", "Makes things lighter", "Stops gravity"], "B", "Friction slows things down when surfaces rub together."),
        (2, "Which one is a simple machine?", ["A lever", "A book", "A cup", "A shoe"], "A", "A lever, like a see-saw, is a simple machine."),
    ],
    "Urdu Nasr aur Nazm": [
        (2, "What is nasr (نثر)?", ["Poetry in verse", "Writing in ordinary sentences", "A song", "A play"], "B", "Nasr is writing in ordinary sentences — stories, essays and letters."),
        (2, "What is a ghazal?", ["A form of nazm with rhyming couplets", "A short story", "A letter", "An essay"], "A", "A ghazal is nazm whose couplets rhyme, each complete in itself."),
        (2, "Who is a great ghazal poet of Urdu?", ["Mirza Ghalib", "Allama Iqbal only as a scientist", "Faiz as a cricketer", "Mir as a king"], "A", "Mirza Ghalib is one of the great ghazal poets of Urdu."),
        (2, "How is a nazm different from a ghazal?", ["A nazm follows one subject from start to finish", "A nazm has no words", "A nazm is always short", "A nazm is written in English"], "A", "All the lines of a nazm follow one subject from start to finish."),
    ],
    "Sindhi Grammar: Ism, Fail aur Sifat": [
        (2, "In Sindhi, what is an Ism (اسم)?", ["A doing word", "The name of a person, place or thing", "A question", "A picture"], "B", "An Ism is the name of a person, place or thing."),
        (2, "Which is a Fail (فعل) in Sindhi?", ["گهر (home)", "ڪتاب (book)", "کائڻ (to eat)", "اسڪول (school)"], "C", "'Khaain' (to eat) is a doing word."),
        (2, "What does a Sifat (صفت) do?", ["Names a person", "Describes a thing", "Shows an action", "Ends a sentence"], "B", "A Sifat describes a thing, like 'wadho' (big)."),
        (2, "Which sentence is complete?", ["علي", "علي پڙهي ٿو", "پڙهي", "ٿو"], "B", "'Ali parhi tho' (Ali is reading) has an Ism and a Fail — it is complete."),
    ],
    "The Holy Quran & Its Teachings": [
        (2, "How many Surahs are in the Holy Quran?", ["99", "114", "30", "40"], "B", "The Holy Quran has 114 Surahs."),
        (2, "Over how many years was the Quran revealed?", ["1 year", "10 years", "23 years", "40 years"], "C", "The Quran was revealed over 23 years."),
        (2, "What were the first revealed words?", ["Iqra — Read", "Pray", "Fast", "Give charity"], "A", "The first revealed words were 'Iqra' — Read."),
        (2, "What does the Quran teach about parents?", ["Ignore them", "Respect them", "Argue with them", "Leave them"], "B", "The Quran teaches us to respect our parents."),
    ],
    "The Geography of Pakistan": [
        (2, "Which sea is to the south of Pakistan?", ["Red Sea", "Arabian Sea", "Caspian Sea", "Black Sea"], "B", "The Arabian Sea is to the south of Pakistan."),
        (2, "Which is the world's second-highest peak, in Pakistan?", ["Mount Everest", "K2", "Nanga Parbat", "Broad Peak"], "B", "K2, in the Karakoram, is the world's second-highest peak."),
        (2, "Which river flows from the north through the plains to the sea?", ["Ravi", "Indus", "Chenab", "Jhelum"], "B", "The Indus flows from the northern mountains to the Arabian Sea."),
        (2, "How many provinces does Pakistan have?", ["Two", "Three", "Four", "Six"], "C", "Pakistan has four provinces."),
    ],
    "Programming Logic: Steps & Flowcharts": [
        (2, "What is an algorithm?", ["A computer brand", "A plan of steps to solve a problem", "A kind of wire", "A game"], "B", "An algorithm is a plan of steps, in plain words, to solve a problem."),
        (2, "In a flowchart, what shape is used for a decision?", ["Oval", "Rectangle", "Diamond", "Circle"], "C", "A diamond shows a decision (yes/no) in a flowchart."),
        (2, "In a flowchart, what shape is used for Start/End?", ["Diamond", "Rectangle", "Oval", "Triangle"], "C", "An oval shows Start or End."),
        (2, "What does IF-ELSE do in a program?", ["Makes a decision", "Prints a picture", "Turns off the computer", "Deletes files"], "A", "IF-ELSE lets a program make a decision."),
    ],
    "Health, First Aid & Safety": [
        (2, "What is the first rule of first aid?", ["Run away", "Stay calm and call an adult", "Give food", "Pour water on everything"], "B", "Stay calm, and call an adult or 1122 for serious injuries."),
        (2, "What should you do for a small cut?", ["Wash with clean water and cover with a bandage", "Put toothpaste on it", "Ignore it", "Rub dirt on it"], "A", "Wash with clean water, press a clean cloth, then bandage it."),
        (2, "What should you do for a burn?", ["Put toothpaste on it", "Cool it with clean running water for ten minutes", "Cover it with oil", "Rub it hard"], "B", "Cool a burn with clean running water for ten minutes."),
        (2, "What is Pakistan's Rescue emergency number?", ["15", "1122", "101", "999"], "B", "Rescue 1122 is the emergency number for accidents."),
    ],
    "Geometry: Angles, Triangles & Circles": [
        (2, "What is a right angle?", ["45°", "90°", "180°", "360°"], "B", "A right angle is 90°."),
        (2, "What do the three angles of a triangle add up to?", ["90°", "180°", "270°", "360°"], "B", "A triangle's angles always add up to 180°."),
        (2, "What is the diameter of a circle?", ["Half the radius", "Twice the radius", "The same as the radius", "Three times the radius"], "B", "The diameter is twice the radius — across the whole circle."),
        (2, "What is the circumference of a circle with radius 7 cm? (π ≈ 22/7)", ["22 cm", "44 cm", "14 cm", "49 cm"], "B", "C = 2 × π × r = 2 × (22/7) × 7 = 44 cm."),
    ],
    "Precis Writing & Grammar": [
        (2, "How long should a precis be?", ["The same as the original", "About one-third of the original", "Twice the original", "One sentence only"], "B", "A good precis is about one-third the length of the original."),
        (2, "What should a precis never do?", ["Use your own words", "Add your own opinion", "Keep the main ideas", "Have a title"], "B", "Never add your own opinion to a precis."),
        (2, "Choose the correct sentence.", ["He go to school.", "He goes to school.", "He going to school.", "He gone to school."], "B", "'He goes' — the verb agrees with the subject 'He'."),
        (2, "Which article is correct: '___ apple'?", ["a", "an", "the only", "no article"], "B", "'An apple' — 'an' goes before a vowel sound."),
    ],
    "Electricity & Magnetism": [
        (2, "What flows through a wire in a circuit?", ["Water", "Electrons", "Air", "Light"], "B", "Electricity is the flow of electrons through a wire."),
        (2, "Which material is a conductor?", ["Plastic", "Rubber", "Copper", "Wood"], "C", "Copper lets electricity pass easily — it is a conductor."),
        (2, "Why are wires covered in plastic?", ["To look nice", "Plastic is an insulator and keeps us safe", "To make them heavy", "To make them longer"], "B", "Plastic is an insulator — it does not let electricity pass."),
        (2, "What happens between two like poles of a magnet?", ["They pull together", "They push each other away", "Nothing", "They melt"], "B", "Like poles push each other away; unlike poles pull together."),
    ],
    "Urdu Adab: Famous Poets": [
        (2, "Who is called Khuda-e-Sukhan (God of Poetry)?", ["Mirza Ghalib", "Mir Taqi Mir", "Allama Iqbal", "Faiz Ahmed Faiz"], "B", "Mir Taqi Mir is called Khuda-e-Sukhan."),
        (2, "Who is Pakistan's national poet?", ["Mir Taqi Mir", "Mirza Ghalib", "Allama Muhammad Iqbal", "Parveen Shakir"], "C", "Allama Muhammad Iqbal is our national poet."),
        (2, "When is Iqbal Day?", ["14 August", "9 November", "23 March", "25 December"], "B", "Iqbal Day is 9 November, Iqbal's birthday."),
        (2, "What does Iqbal's idea of Khudi teach?", ["To give up", "To believe in yourself", "To stay silent", "To fear everything"], "B", "Khudi (selfhood) teaches us to believe in ourselves."),
    ],
    "Sindh ki Saqafat aur Tareekh": [
        (2, "What is the ajrak?", ["A Sindhi block-printed shawl", "A kind of food", "A musical instrument", "A dance"], "A", "The ajrak is the famous block-printed shawl of Sindh."),
        (2, "In which year did the Sindh Assembly pass a resolution for Pakistan?", ["1943", "1947", "1935", "1956"], "A", "The Sindh Assembly was the first to pass a resolution for Pakistan, in 1943."),
        (2, "Who came to Sindh in 711 CE?", ["Muhammad bin Qasim", "Mahmud of Ghazni", "Babur", "Sher Shah Suri"], "A", "Muhammad bin Qasim came to Sindh in 711 CE."),
        (2, "Where is the shrine of Lal Shahbaz Qalandar?", ["Bhit Shah", "Sehwan", "Daraza", "Hala"], "B", "Lal Shahbaz Qalandar's shrine is at Sehwan."),
    ],
    "The Khulafa-e-Rashideen": [
        (2, "How many Khulafa-e-Rashideen were there?", ["Two", "Three", "Four", "Five"], "C", "There were four Rightly Guided Caliphs."),
        (2, "Who was the first Caliph?", ["Hazrat Umar", "Hazrat Abu Bakr Siddique", "Hazrat Usman", "Hazrat Ali"], "B", "Hazrat Abu Bakr Siddique (may Allah be pleased with him) was the first Caliph."),
        (2, "Who had the Quran collected in one book?", ["Hazrat Abu Bakr", "Hazrat Umar", "Hazrat Usman", "Hazrat Ali"], "A", "Hazrat Abu Bakr had the Quran collected in one book."),
        (2, "Which Caliph was known for walking the streets at night to check on the poor?", ["Hazrat Abu Bakr", "Hazrat Umar", "Hazrat Usman", "Hazrat Ali"], "B", "Hazrat Umar was known for his justice and care for the poor."),
    ],
    "Pakistan's Constitution & Citizenship": [
        (2, "In which year was Pakistan's current constitution made?", ["1956", "1962", "1973", "1947"], "C", "Pakistan's current constitution was made in 1973."),
        (2, "Which part of the state makes laws?", ["The judiciary", "The legislature (Parliament)", "The executive", "The army"], "B", "The legislature (Parliament) makes the laws."),
        (2, "Which is a fundamental right in the constitution?", ["Freedom of speech", "Free cars", "Free houses", "No taxes"], "A", "Freedom of speech is a fundamental right."),
        (2, "Which is a duty of a good citizen?", ["Follow the law and vote honestly", "Break the law", "Never pay taxes", "Throw rubbish in the street"], "A", "A good citizen follows the law, pays taxes and votes honestly."),
    ],
    "Data, Databases & Spreadsheets": [
        (2, "What is information?", ["Raw facts", "Data that has been organised so it means something", "A computer", "A file name"], "B", "Information is data organised so it means something."),
        (2, "In a database table, what is one row?", ["One field", "One record", "One database", "One formula"], "B", "Each row is one record — for example, one student."),
        (2, "What does the formula =SUM(A1:A10) do?", ["Adds the numbers in A1 to A10", "Deletes them", "Prints them", "Counts the letters"], "A", "=SUM(A1:A10) adds the numbers in cells A1 to A10."),
        (2, "Why is a database better than paper files?", ["It is heavier", "Searching it is far faster", "It needs no computer", "It never needs a password"], "B", "Searching a database is far faster than searching paper files."),
    ],
    "Study Skills & Career Dreams": [
        (2, "How long should one focused study block be?", ["5 hours non-stop", "25–30 minutes, then a short break", "5 minutes", "All night"], "B", "Study in focused blocks of 25–30 minutes, then take a 5-minute break."),
        (2, "What is spaced revision?", ["Revising once only", "Revising the same topic after 1 day, 1 week and 1 month", "Revising only before the exam", "Never revising"], "B", "Spaced revision — after 1 day, 1 week and 1 month — is how memory really works."),
        (2, "What should you do the night before an exam?", ["Sleep well", "Study all night", "Watch TV all night", "Skip dinner"], "A", "Sleep well — a tired brain forgets what it learned."),
        (2, "Which is a good way to choose a career?", ["Pick a dream and find out what education it needs", "Copy a friend", "Choose by luck", "Never think about it"], "A", "Choose a dream, find out what education it needs, and work towards it step by step."),
    ],
}
