"""Curriculum: Classes 1-5, second lesson per subject (45 lessons,
180 questions) — Phase 29 content depth.

Same conventions as curriculum.py: difficulty class 1 -> 1,
class 2 -> 2, classes 3-5 -> 3; real Pakistan National Curriculum /
Sindh Textbook Board material in simple English, short paragraphs,
with a short Urdu (or Sindhi) line at the end. seed_all is
idempotent, so existing databases gain these on startup.
"""
# subject, level, title, second-language title, body
LESSONS_1_5_EXTRA = [
    ('Maths', 1, 'Shapes & Patterns', 'شکلیں اور نمونے',
     'Shapes are all around us. A roti is round like a circle. A book is like a rectangle. A window can be a square. A samosa has three sides, like a triangle.\n\n'
     'A pattern goes again and again. Red, blue, red, blue — what comes next? Red! Look at the bricks on a wall. They make a pattern too.\n\n'
     'Urdu: روٹی گول ہے، کتاب چوکور ہے، اور نمونہ بار بار آتا ہے۔'),
    ('English', 1, 'Colours, Animals & Things Around Us', 'رنگ، جانور اور ہمارے آس پاس کی چیزیں',
     'Colours make the world pretty. An apple is red. Leaves are green. The sky is blue. A ripe mango is yellow.\n\n'
     'Animals live near us. A cat says meow. A dog barks. A goat gives us milk. In school we use a book, a pencil and a bag.\n\n'
     'Urdu: سیب لال، پتے ہرے اور آسمان نیلا ہوتا ہے۔'),
    ('Science', 1, 'My Body & Senses', 'میرا جسم اور حواس',
     'My body helps me do many things. I see with my eyes. I hear with my ears. I smell with my nose.\n\n'
     'I taste sweet mango with my tongue. I touch soft cotton with my hands. These are my five senses: see, hear, smell, taste and touch.\n\n'
     'Urdu: آنکھ سے دیکھتے ہیں، کان سے سنتے ہیں اور ناک سے سونگھتے ہیں۔'),
    ('Urdu', 1, 'Urdu Haroof: Jeem to Seen', 'اردو حروف: جیم سے سین',
     'Let us learn more Urdu letters. ج is Jeem, as in جگ (jug). چ is Chay, as in چاند (moon). ح is Hay, as in حلوہ (halwa). خ is Khay, as in خرگوش (rabbit).\n\n'
     'د is Daal, as in درخت (tree). ڈ is Ddaal, as in ڈبہ (box). ر is Ray, as in روٹی (roti). ز is Zay, as in زمین (land). س is Seen, as in سورج (sun). Say each letter out loud.\n\n'
     'Urdu: ج سے جگ، چ سے چاند اور س سے سورج بنتا ہے۔'),
    ('Sindhi', 1, 'Sindhi Colours & Counting', 'سنڌي رنگ ۽ ڳڻپ',
     'Let us learn colours in Sindhi. ڳاڙهو (gaarho) means red. سائو (saao) means green. نيرو (neero) means blue. پيلو (peelo) means yellow.\n\n'
     'Now count in Sindhi: هڪ (hik) is 1, ٻه (ba) is 2, ٽي (te) is 3, چار (chaar) is 4, پنج (panj) is 5. Count five mangoes out loud.\n\n'
     'Sindhi: ڳاڙهو، سائو، نيرو ۽ پيلو رنگ آهن؛ هڪ، ٻه، ٽي، چار، پنج ڳڻپ آهي۔'),
    ('Islamiat', 1, 'Allah & His Creation', 'اللہ اور اس کی تخلیق',
     'Allah made everything. Allah made the sun and the moon. Allah made trees, flowers and animals. Allah made you and me.\n\n'
     'We say Alhamdulillah to thank Allah. We thank Allah for food, water and our family. We are kind to people and animals because Allah loves kindness.\n\n'
     'Urdu: اللہ نے سب کچھ بنایا ہے، اس لیے ہم الحمدللہ کہتے ہیں۔'),
    ('Social Studies', 1, 'My Home & Neighbours', 'میرا گھر اور پڑوسی',
     'I live in my home with my family. Ammi and Abbu take care of me. We eat, sleep and play at home.\n\n'
     'Neighbours live near our home. We say salaam to them. We help them and they help us. Good neighbours share and do not fight.\n\n'
     'Urdu: پڑوسی ہمارے گھر کے پاس رہتے ہیں، ہم ان سے سلام کرتے ہیں۔'),
    ('Computer', 1, 'Parts of a Computer', 'کمپیوٹر کے حصے',
     'A computer has parts. The screen shows pictures and words. The keyboard has letters and numbers. We press the keys to type.\n\n'
     'The mouse moves a small arrow on the screen. The big box is the main part of the computer. Do not touch the wires. Ask your teacher for help.\n\n'
     'Urdu: اسکرین دکھاتی ہے، کی بورڈ سے لکھتے ہیں اور ماؤس تیر کو ہلاتا ہے۔'),
    ('Life Skills', 1, 'Brushing Teeth & Good Habits', 'دانت صاف کرنا اور اچھی عادتیں',
     'Brush your teeth in the morning and at night. Put a little toothpaste on the brush. Brush up and down, then spit and rinse with water.\n\n'
     'Good habits keep us clean and strong. Wash your face, comb your hair and wear clean clothes. Sleep early so you wake up fresh for school.\n\n'
     'Urdu: صبح اور رات دانت صاف کرو اور جلدی سو جاؤ۔'),
    ('Maths', 2, 'Time, Days & Months', 'وقت، دن اور مہینے',
     "A clock tells us the time. The short hand tells the hour. The long hand tells the minutes. When the short hand is on 7 and the long hand is on 12, it is 7 o'clock. It is time to go to school.\n\n"
     'There are 7 days in a week: Monday, Tuesday, Wednesday, Thursday, Friday, Saturday and Sunday. There are 12 months in a year, like January, February and March. Mango season comes in summer.\n\n'
     'Urdu: گھڑی وقت بتاتی ہے۔ ایک ہفتے میں 7 دن اور ایک سال میں 12 مہینے ہوتے ہیں۔'),
    ('English', 2, 'Naming Words & Action Words', 'نام اور کام کے الفاظ',
     'Naming words are names of people, places and things. Ali, school, goat, mango and book are naming words. We can see or touch most naming words.\n\n'
     "Action words tell us what we do. Run, eat, read, write and play are action words. In 'Ali runs to school', Ali is a naming word and runs is an action word.\n\n"
     'Urdu: نام والے الفاظ لوگوں اور چیزوں کے نام ہوتے ہیں، اور کام والے الفاظ کام بتاتے ہیں۔'),
    ('Science', 2, 'Plants Around Us', 'ہمارے اردگرد کے پودے',
     'Plants grow all around us. A plant has roots, a stem and leaves. Roots are under the soil. They take in water. Leaves are green and make food for the plant.\n\n'
     'Plants need water, air and sunlight to grow. Mango trees give us fruit. Wheat plants give us grain for roti. We must water plants and not break their leaves.\n\n'
     'Urdu: پودوں کو پانی، ہوا اور سورج کی روشنی چاہیے۔ وہ ہمیں پھل اور خوراک دیتے ہیں۔'),
    ('Urdu', 2, 'Urdu Words: Ghar aur School', 'گھر اور اسکول کے الفاظ',
     'Let us learn Urdu words for home. Ghar means home (گھر). Darwaza means door (دروازہ). Khana means food (کھانا) and pani means water (پانی).\n\n'
     'Now learn school words. Kitab means book (کتاب). Qalam means pen (قلم). Ustad means teacher (استاد) and dost means friend (دوست). Say each word out loud.\n\n'
     'Urdu: گھر، دروازہ، کتاب اور قلم روز کے اردو الفاظ ہیں۔ انہیں بول کر یاد کرو۔'),
    ('Sindhi', 2, 'Sindhi Words: Ghar ja Naala', 'گھر جا نالا',
     'Let us learn Sindhi words for things at home. Gharu means home. Daru means door. Pani means water and mani means roti or bread.\n\n'
     'Kitabu means book. Qalamu means pen. Dostu means friend. Say each Sindhi word slowly with your teacher, then say it with a friend.\n\n'
     'Sindhi: گھر، در، پاڻي ۽ ماني روز جا سنڌي لفظ آهن۔'),
    ('Islamiat', 2, 'Prophet Muhammad (PBUH): Kindness to All', 'نبی کریم ﷺ کی مہربانی',
     'Prophet Muhammad (PBUH) was very kind to everyone. He loved children and spoke to them gently. He helped poor people and shared his food with others.\n\n'
     'He was kind to animals too. He told us not to hurt animals and to give them water. We should follow him: speak kindly, help others and never hurt anyone.\n\n'
     'Urdu: نبی کریم ﷺ سب پر مہربان تھے۔ ہمیں بھی سب سے مہربانی کرنی چاہیے۔'),
    ('Social Studies', 2, 'Helpers in Our Community', 'ہمارے مددگار لوگ',
     'Many people help us in our village and town. A teacher teaches us in school. A doctor helps sick people. A farmer grows wheat and vegetables for us.\n\n'
     'A policeman keeps us safe. A shopkeeper sells us food and clothes. A postman brings letters. We should thank all our helpers and speak to them politely.\n\n'
     'Urdu: استاد، ڈاکٹر اور کسان ہماری مدد کرتے ہیں۔ ہمیں ان کا شکریہ ادا کرنا چاہیے۔'),
    ('Computer', 2, 'Typing Letters & Numbers', 'حروف اور نمبر ٹائپ کرنا',
     'A keyboard has letter keys and number keys. Press a letter key gently to type that letter on the screen. Press A, B and C. See the letters come on the screen.\n\n'
     'Number keys are at the top. Press 1, 2 and 3 to type numbers. The big long key is the space bar. It makes a space between words. Type your name slowly.\n\n'
     'Urdu: کی بورڈ سے حروف اور نمبر ٹائپ ہوتے ہیں۔ بڑی لمبی کی اسپیس کے لیے ہے۔'),
    ('Life Skills', 2, 'Sharing & Taking Turns', 'بانٹنا اور باری لینا',
     'Sharing means giving some of what we have to others. If you have two rotis, give one to a hungry friend. Sharing makes everyone happy.\n\n'
     'Taking turns means waiting for your turn. Wait in line for water. Let your friend play first, then you play. Do not push. Good children share and wait for their turn.\n\n'
     'Urdu: بانٹنے سے سب خوش ہوتے ہیں۔ اپنی باری کا انتظار کرو اور دھکا نہ دو۔'),
    ('Maths', 3, 'Measurement: Length, Weight & Capacity', 'پیمائش: لمبائی، وزن اور گنجائش',
     'Measurement tells us how long, how heavy, or how much something is. We measure length with a ruler or a metre tape. A pencil is measured in centimetres, and a classroom is measured in metres. There are 100 centimetres in 1 metre.\n\n'
     'We measure weight in kilograms. At the bazaar, your mother may buy 2 kilograms of sugar or 1 kilogram of mangoes. We measure liquids like milk and water in litres. A big bottle of milk may hold 1 litre.\n\n'
     'Try it at home: measure your book with a ruler. Then look at a bottle and see if it says 1 litre. Measuring helps us buy the right amount and build things of the right size.\n\n'
     'Urdu: لمبائی میٹر میں، وزن کلوگرام میں اور دودھ یا پانی لیٹر میں ناپا جاتا ہے۔'),
    ('English', 3, 'Punctuation & Capital Letters', 'رموزِ اوقاف اور بڑے حروف',
     'Punctuation marks help us read sentences correctly. A full stop (.) ends a sentence, like this: Ali goes to school. A question mark (?) ends a question, like this: Where is your book?\n\n'
     'We use a capital letter at the start of every sentence. We also use capital letters for names of people and places, such as Fatima, Sukkur, and Pakistan. The word I is always a capital letter.\n\n'
     'A comma (,) shows a short pause. For example: I bought mangoes, bananas, and oranges from the bazaar. Good punctuation makes your writing clear and easy to read.\n\n'
     'Urdu: جملے کے آخر میں نقطہ، سوال کے آخر میں سوالیہ نشان اور ناموں کے شروع میں بڑا حرف لکھا جاتا ہے۔'),
    ('Science', 3, 'The Water Cycle & Weather', 'پانی کا چکر اور موسم',
     'Water moves in a circle again and again. This is called the water cycle. The Sun heats water in rivers like the Indus, in ponds, and in the sea. The water rises up into the air. This is called evaporation.\n\n'
     'High in the sky, the water cools and makes tiny drops. Many drops together make clouds. This is called condensation. When the drops become heavy, they fall as rain. Rain fills our rivers, ponds, and fields.\n\n'
     'Weather tells us if the day is hot, cold, rainy, or windy. In summer in Sindh, days are very hot. In the rainy season, dark clouds bring rain, and farmers are happy because their crops get water.\n\n'
     'Urdu: سورج پانی کو بھاپ بناتا ہے، بھاپ سے بادل بنتے ہیں اور پھر بارش ہوتی ہے۔'),
    ('Urdu', 3, 'Urdu Kahani: Sabaq Amoz Kahaniyan', 'اردو کہانی: سبق آموز کہانیاں',
     'A kahani is a story. Sabaq amoz kahaniyan are stories that teach us a good lesson. In Urdu class, we read short stories about kind children, honest people, and clever animals.\n\n'
     'One famous story is about a thirsty crow. The crow found a pot with a little water. It dropped stones into the pot one by one. The water rose up, and the crow drank it. The lesson is: where there is a will, there is a way.\n\n'
     'When you read a story, ask yourself: Who is in the story? What happened? What lesson did I learn? Good stories make us wise and kind.\n\n'
     'Urdu: سبق آموز کہانیاں ہمیں اچھا سبق سکھاتی ہیں، جیسے پیاسے کوے کی کہانی۔'),
    ('Sindhi', 3, 'Sindhi Kahani: Sabaq Amoz', 'سنڌي ڪهاڻي: سبق آموز',
     'A kahani is a story. In Sindhi class, we read short stories in the Sindhi language. Many stories are about village life, the Indus River, farmers, and animals.\n\n'
     'One story tells about a kind farmer who shared his roti with a hungry traveller. Later, when the farmer needed help in his field, the traveller came back and helped him. The lesson is: kindness always comes back to us.\n\n'
     'When you read a Sindhi story, read slowly and say each word clearly. Then tell the story to your family at home. Stories help us love our language and learn good habits.\n\n'
     'Sindhi: سبق آموز ڪهاڻيون اسان کي چڱائي ۽ مهرباني سيکارين ٿيون۔'),
    ('Islamiat', 3, 'The Holy Quran: Our Guide', 'قرآن پاک: ہماری رہنمائی',
     'The Holy Quran is the last book of Allah. Allah revealed it to our beloved Prophet Muhammad (peace be upon him). It teaches us how to live a good and kind life.\n\n'
     'The Quran teaches us to pray, to tell the truth, to help poor people, and to be kind to our parents and neighbours. It also teaches us to keep clean and to share with others.\n\n'
     'We respect the Holy Quran. We keep it in a clean and high place. We wash our hands and sit properly when we read it. We try to follow its teachings every day.\n\n'
     'Urdu: قرآن پاک اللہ کی آخری کتاب ہے اور یہ ہمیں اچھی زندگی گزارنا سکھاتی ہے۔'),
    ('Social Studies', 3, 'Provinces & Cities of Pakistan', 'پاکستان کے صوبے اور شہر',
     'Pakistan has four provinces. They are Sindh, Punjab, Khyber Pakhtunkhwa, and Balochistan. Islamabad is the capital city of Pakistan. Our leaders work there for the whole country.\n\n'
     'Karachi is a big city in Sindh, near the sea. Sukkur is also a city in Sindh, near the Indus River. Lahore is a famous city in Punjab. Peshawar is in Khyber Pakhtunkhwa, and Quetta is in Balochistan.\n\n'
     'People in different provinces speak different languages, like Sindhi, Punjabi, Pashto, and Balochi. But we are all Pakistanis, and we love our country together.\n\n'
     'Urdu: پاکستان کے چار صوبے ہیں اور اسلام آباد اس کا دارالحکومت ہے۔'),
    ('Computer', 3, 'Drawing & Painting on a Computer', 'کمپیوٹر پر ڈرائنگ اور رنگ بھرنا',
     'We can draw and paint pictures on a computer. A drawing program, like Paint, gives us tools on the screen. We move the mouse to draw lines and shapes.\n\n'
     'The pencil tool draws thin lines. The brush tool makes thicker lines. The fill tool fills a shape with colour, like filling a mango with yellow colour. We can also draw circles, squares, and triangles.\n\n'
     'When your picture is ready, save it so you can see it again later. Drawing on a computer is fun, and we can fix a mistake easily with the eraser tool.\n\n'
     'Urdu: کمپیوٹر پر ہم ماؤس سے تصویر بناتے اور رنگ بھرتے ہیں۔'),
    ('Life Skills', 3, 'Staying Safe at Home & School', 'گھر اور اسکول میں محفوظ رہنا',
     'Staying safe keeps us away from harm. At home, do not touch fire, hot pots, or sharp knives. Do not play with matches or electric switches. Ask an elder if you need help.\n\n'
     'At school, walk slowly in the corridor. Do not push your friends on the stairs. Play in safe places, and tell your teacher if you fall or get hurt.\n\n'
     'Do not go with a stranger, even if he gives you sweets. If someone makes you feel unsafe, say no, run to a safe place, and tell your parents or teacher at once.\n\n'
     'Urdu: آگ، چھری اور اجنبی لوگوں سے دور رہو اور بڑوں کو فوراً بتاؤ۔'),
    ('Maths', 4, 'Geometry: Shapes, Angles & Lines', 'جیومیٹری: شکلیں، زاویے اور لکیریں',
     'Geometry is the study of shapes, lines and angles. A point is a small dot that shows a place. A line goes on and on in both directions, but a line segment has two end points, like the edge of a ruler. Lines that never meet, however far they go, are parallel lines, like the two rails of a train track.\n\n'
     'When two lines meet, they make an angle. A right angle is exactly 90 degrees, like the corner of your notebook or a cricket pitch corner. An angle smaller than 90 degrees is an acute angle, and an angle bigger than 90 degrees is an obtuse angle. We measure angles with a protractor.\n\n'
     'A triangle has 3 sides and 3 angles. A square has 4 equal sides and 4 right angles. A rectangle also has 4 right angles, but only its opposite sides are equal. A circle is round, and the distance across its middle through the centre is called the diameter.\n\n'
     'Look around your village or town: a roti is a circle, a door is a rectangle, and the roof of a hut can be a triangle. Geometry helps us build houses, make kites and draw maps.\n\n'
     'Urdu: جیومیٹری شکلوں، لکیروں اور زاویوں کا علم ہے؛ قائمہ زاویہ 90 درجے کا ہوتا ہے۔'),
    ('English', 4, 'Adjectives, Adverbs & Prepositions', 'صفت، متعلق فعل اور حروفِ جار',
     "An adjective describes a noun. In 'a sweet mango', sweet is an adjective because it tells us about the mango. In 'a tall boy' and 'a red kite', tall and red are adjectives. Adjectives make our sentences clear and colourful.\n\n"
     "An adverb describes a verb. It tells us how, when or where an action happens. In 'Ali runs quickly', quickly is an adverb. In 'We play cricket daily', daily tells us when. Many adverbs end in -ly, like slowly, happily and carefully.\n\n"
     "A preposition shows the place or position of something. Common prepositions are in, on, under, behind, beside and between. For example: 'The book is on the table', 'The cat is under the charpai', and 'The school is beside the mosque'.\n\n"
     "Try to use all three in one sentence: 'The happy children play happily in the ground.' Happy is an adjective, happily is an adverb, and in is a preposition.\n\n"
     'Urdu: صفت اسم کی خوبی بتاتی ہے، متعلق فعل فعل کی حالت بتاتا ہے، اور حرفِ جار جگہ ظاہر کرتا ہے۔'),
    ('Science', 4, 'Matter: Solids, Liquids & Gases', 'مادہ: ٹھوس، مائع اور گیسیں',
     'Everything around us that has weight and takes up space is called matter. Matter is found in three main states: solid, liquid and gas. A stone, a book and ice are solids. Solids have a fixed shape and a fixed volume; they do not change shape when you move them.\n\n'
     'Water, milk and oil are liquids. Liquids have a fixed volume but no fixed shape; they take the shape of the glass or bottle you pour them into. That is why lassi fills the shape of the glass in the bazaar.\n\n'
     'Air, steam and smoke are gases. Gases have no fixed shape and no fixed volume; they spread out to fill all the space they can. We cannot see air, but we can feel the wind moving the leaves of trees.\n\n'
     'Matter can change its state. When ice is heated, it melts into water. When water is heated more, it boils and changes into steam. When steam cools, it changes back into water drops. This is why dew forms on grass in the morning.\n\n'
     'Urdu: مادے کی تین حالتیں ہیں: ٹھوس، مائع اور گیس، اور گرمی سے یہ ایک حالت سے دوسری میں بدل سکتا ہے۔'),
    ('Urdu', 4, 'Urdu Khat: Dost ko Khat', 'اردو خط: دوست کو خط',
     "A letter (khat) is a written message we send to someone who is far away. In Urdu, a friendly letter to a dost (friend) has some fixed parts. First we write our address and the date at the top. Then we write a greeting, like 'Pyare Dost, Assalam-o-Alaikum!'.\n\n"
     'In the middle part of the letter, we write our main message in simple and clear sentences. We can tell our friend about our school, our family, Eid, or a cricket match we played. Each new idea should start in a new paragraph so the letter is easy to read.\n\n'
     "At the end, we write good wishes, like 'Apna khayal rakhna' (take care of yourself), and then our name. For example: 'Tumhara dost, Ahmed.' A good letter is neat, polite and has correct spelling and punctuation, like full stops and commas.\n\n"
     'Urdu: اردو خط کے حصے ہیں: پتہ اور تاریخ، سلام، اصل پیغام، دعا اور آخر میں اپنا نام۔'),
    ('Sindhi', 4, 'Sindhi Khat aen Darkhwast', 'سنڌي خط ۽ درخواست',
     'A khat (letter) in Sindhi is a written message for a friend or relative who lives far away. A darkhwast (application) is a formal letter we write to a teacher or headmaster, for example to ask for leave from school when we are ill or have work at home.\n\n'
     "In a Sindhi darkhwast, we first write to whom it is addressed, for example 'Headmaster Sahib, Government Primary School'. Then we write the subject in one short line, such as 'Leave for two days'. After that we write our request politely in a few clear sentences.\n\n"
     "At the end of the darkhwast, we write our name, class and roll number, and the date. Words should be respectful, like 'meherbani kare' (kindly). A friendly khat is warmer: we greet our dost, share our news, and end with good wishes and our name.\n\n"
     'Sindhi: خط دوست لاءِ هوندو آهي ۽ درخواست استاد يا هيڊ ماستر کي ادب سان لکي ويندي آهي۔'),
    ('Islamiat', 4, 'Seerat-un-Nabi: Madinah Days', 'سیرت النبی ﷺ: مدینہ کے دن',
     'After 13 years of preaching Islam in Makkah, Prophet Muhammad (peace be upon him) migrated to Madinah. This journey is called the Hijrah, and the Islamic calendar begins from that year. The people of Madinah welcomed him with great love and joy.\n\n'
     'In Madinah, the Prophet (peace be upon him) first built Masjid-e-Nabawi, which became a place of prayer, learning and meeting. He also made brotherhood (Muakhat) between the Muhajireen, who had come from Makkah, and the Ansar, the helpers of Madinah, so they shared their homes and food.\n\n'
     'The Prophet (peace be upon him) made a written agreement called the Charter of Madinah, giving rights and protection to all people of the city, including non-Muslims. He taught kindness to neighbours, honesty in the bazaar, and care for the poor and orphans.\n\n'
     'Urdu: نبی کریم ﷺ نے مدینہ میں مسجد نبوی بنائی، مہاجرین اور انصار میں بھائی چارہ قائم کیا اور سب کو حقوق دیے۔'),
    ('Social Studies', 4, 'Rivers & Farming in Sindh', 'سندھ کے دریا اور کاشتکاری',
     'Sindh is a land of farming, and the Indus River is its lifeline. The Indus flows from the mountains in the north, through Sindh, and finally falls into the Arabian Sea near Thatta and Badin. Its water makes the dry land green and fertile.\n\n'
     'Farmers get water for their fields through canals and barrages. Famous barrages in Sindh are Sukkur Barrage, Guddu Barrage and Kotri Barrage. Canals carry river water to far villages, where farmers grow crops with the help of tube wells as well.\n\n'
     'The main crops of Sindh are wheat and mustard in winter (rabi season), and cotton, rice and sugarcane in summer (kharif season). Sindh is famous for its mangoes from Mirpurkhas and dates from Khairpur. Farming gives food to our families and work to many people.\n\n'
     'We must not waste river water and must keep canals clean. If we save water today, our fields, animals and children will have enough water tomorrow.\n\n'
     'Urdu: دریائے سندھ سندھ کی زندگی ہے؛ نہروں اور بیراجوں سے کھیتوں کو پانی ملتا ہے اور فصلیں اگتی ہیں۔'),
    ('Computer', 4, 'Word Processing Basics', 'ورڈ پروسیسنگ کی بنیادی باتیں',
     'Word processing means writing and editing text on a computer. Programs like Microsoft Word and LibreOffice Writer help us write letters, stories and school work neatly. The white area where we type is called the document, and the blinking line shows where our words will appear; it is called the cursor.\n\n'
     'We can make our writing look better by formatting it. Bold makes words thick and dark, Italic makes them slanting, and Underline draws a line below them. We can also change the font size to make headings big and the main text smaller, and align text to the left, centre or right.\n\n'
     "Always save your work so it is not lost if the light goes. Press Ctrl+S to save, give your file a clear name like 'My Story', and choose a folder. To fix a mistake, press Ctrl+Z to undo it. To copy words, select them and press Ctrl+C, then press Ctrl+V to paste them in a new place.\n\n"
     'Urdu: ورڈ پروسیسنگ میں ہم کمپیوٹر پر لکھتے ہیں، بولڈ اور اٹالک سے سجاتے ہیں اور Ctrl+S سے محفوظ کرتے ہیں۔'),
    ('Life Skills', 4, 'First Aid & Emergency Help', 'ابتدائی طبی امداد اور ہنگامی مدد',
     'First aid is the quick help we give to an injured or sick person before a doctor arrives. It can stop bleeding, reduce pain and even save a life. The first rule is to stay calm and call an adult for help at once.\n\n'
     'If someone is bleeding from a cut, wash your hands, then press a clean cloth firmly on the wound to stop the blood. If a person gets a small burn, cool the place with clean running water; do not put oil, toothpaste or soil on a burn. For a nosebleed, make the person sit, lean slightly forward and pinch the soft part of the nose.\n\n'
     'In an emergency in Pakistan, we can call Rescue 1122 for an ambulance, or 15 for the police. Tell them clearly who you are, where you are, and what has happened. Never move a person with a serious back or neck injury; wait for trained helpers.\n\n'
     'Keep a small first aid box at home and school with clean bandages, cotton, antiseptic and scissors. Knowing first aid makes you a helpful and brave member of your family and village.\n\n'
     'Urdu: ابتدائی طبی امداد میں پرسکون رہیں، بڑوں کو بلائیں، خون روکیں اور ایمرجنسی میں 1122 پر کال کریں۔'),
    ('Maths', 5, 'Ratio, Proportion & Average', 'تناسب اور اوسط',
     'A ratio compares two amounts. If you buy 6 mangoes and 3 oranges in the bazaar, the ratio of mangoes to oranges is 6:3. We can simplify it by dividing both numbers by 3, so 6:3 = 2:1. This means there are 2 mangoes for every 1 orange.\n\n'
     'Proportion means two ratios are equal. If 2 rotis need 1 cup of flour, then 4 rotis need 2 cups of flour. The ratios 2:1 and 4:2 are in proportion because both simplify to 2:1. We use proportion in cooking, maps and sharing things fairly.\n\n'
     'Average tells us a fair middle value. To find the average, add all the numbers and divide by how many numbers there are. If you score 10, 20 and 30 runs in three cricket matches, the average is (10 + 20 + 30) ÷ 3 = 60 ÷ 3 = 20 runs.\n\n'
     'Urdu: تناسب دو مقداروں کا موازنہ کرتا ہے، اور اوسط نکالنے کے لیے مجموعے کو تعداد پر تقسیم کرتے ہیں۔'),
    ('English', 5, 'Reading Comprehension & Summary Writing', 'مطالعے کی سمجھ اور خلاصہ نویسی',
     'Reading comprehension means understanding what you read, not just saying the words aloud. When you read a paragraph, ask yourself: Who is it about? What happened? Where and when did it happen? The answers help you find the main idea, which is the most important point of the paragraph.\n\n'
     "New words should not stop you. Read the full sentence and guess the meaning from the other words. For example, in 'The Indus River is wide, so boats take a long time to cross it,' the word wide means broad from one side to the other. You can also underline key words that repeat or look important.\n\n"
     'A summary is a short form of a longer text, written in your own words. A good summary keeps only the main idea and the most important details. It does not copy full sentences, and it does not add your own opinion. A summary is usually about one-third the length of the original text.\n\n'
     'Urdu: مطالعے کی سمجھ کا مطلب ہے پڑھی ہوئی بات کا مرکزی خیال سمجھنا، اور خلاصہ اسے اپنے الفاظ میں مختصر لکھنا ہے۔'),
    ('Science', 5, 'Earth, Sun & the Solar System', 'زمین، سورج اور نظامِ شمسی',
     'The Sun is a star at the centre of our Solar System. Eight planets move around the Sun in fixed paths called orbits. In order from the Sun they are Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus and Neptune. Earth is the third planet from the Sun.\n\n'
     'Earth spins on its axis, like a top. One full spin takes about 24 hours and causes day and night. The side of Earth facing the Sun has day, and the side away from the Sun has night. That is why the Sun seems to rise in the east and set in the west.\n\n'
     'Earth also moves around the Sun. One full journey takes about 365 days, which makes one year. As Earth moves, different parts receive more or less sunlight, so we get the seasons — summer, winter, spring and autumn. The Moon moves around Earth and takes about 29 to 30 days for one full journey.\n\n'
     'Urdu: سورج نظامِ شمسی کا مرکز ہے، زمین کے گھومنے سے دن رات اور سورج کے گرد چکر سے سال اور موسم بنتے ہیں۔'),
    ('Urdu', 5, 'Urdu Mazmoon: Mera Pasandeeda Mashghala', 'اردو مضمون: میرا پسندیدہ مشغلہ',
     'A mazmoon is an essay written on one topic. Every good mazmoon has three parts: a beginning (tamheed), a middle part with details, and an ending (khatima). In the beginning, introduce your topic in two or three sentences. Do not start writing details at once.\n\n'
     "For the topic 'Mera Pasandeeda Mashghala' (My Favourite Hobby), first name your hobby, such as reading books, playing cricket or gardening. Then write why you like it, when and where you do it, and what you learn from it. For example, a student who likes gardening can write about watering plants and watching them grow.\n\n"
     'Write short, clear sentences and make a new paragraph for each new idea. Use correct Urdu spellings and punctuation, such as a full stop (۔) at the end of each sentence. In the ending, repeat your main feeling in one or two lines, for example that your hobby makes you happy and healthy.\n\n'
     'Urdu: اچھے مضمون میں تمہید، تفصیل اور خاتمہ ہوتا ہے، اور ہر نیا خیال نئے پیراگراف میں لکھا جاتا ہے۔'),
    ('Sindhi', 5, 'Shah Latif: Sindh jo Azeem Shair', 'شاهه لطيف: سنڌ جو عظيم شاعر',
     'Shah Abdul Latif Bhittai is the greatest poet of Sindh. He was born in 1689 near Hala and later lived at Bhit Shah, where his shrine is today. People respectfully call him Shah Latif, and his poetry is loved in every village and town of Sindh.\n\n'
     'His poetry is collected in a famous book called Shah Jo Risalo. The Risalo is divided into parts called Surs, such as Sur Kalyan and Sur Sasui. In his verses, Shah Latif tells stories of brave and true-hearted people and teaches love, peace, patience and kindness to all human beings.\n\n'
     "Shah Latif's poetry is sung by folk singers with the tambooro, a musical instrument he loved. His message is still alive today: work hard, speak the truth, and treat every person with respect, whatever their language or religion.\n\n"
     'Sindhi: شاهه عبداللطيف ڀٽائي سنڌ جو عظيم شاعر آهي، سندس ڪتاب شاهه جو رسالو محبت ۽ امن جو پيغام ڏئي ٿو۔'),
    ('Islamiat', 5, 'Rights of Parents & Neighbours', 'والدین اور پڑوسیوں کے حقوق',
     "In Islam, parents have very great rights over their children. Allah commands us in the Quran to worship Him and to be kind to our parents, and not even to say 'uff' to them in anger. We should speak to them politely, obey them in good things, help them at home and pray (dua) for them.\n\n"
     "When parents grow old, children must take special care of them, just as parents cared for them when they were small. Serving parents is a way to earn Allah's pleasure and Jannah. We should also respect our teachers and elders in the same polite way.\n\n"
     'Neighbours also have rights in Islam. The Prophet Muhammad (peace be upon him) taught that a true believer does not harm his neighbour. We should not make loud noise that troubles neighbours, we should greet them kindly, help them in need, and share food with them when we cook something special.\n\n'
     'Urdu: اسلام میں والدین کی خدمت اور پڑوسیوں کے ساتھ اچھا سلوک اللہ کی رضا کا ذریعہ ہے۔'),
    ('Social Studies', 5, 'Famous Places & Heroes of Pakistan', 'پاکستان کے مشہور مقامات اور ہیرو',
     'Pakistan has many famous historical places. Mohenjo-daro in Sindh is one of the oldest cities in the world, built about 4,500 years ago near the Indus River. The Badshahi Mosque in Lahore and the Faisal Mosque in Islamabad are famous mosques, and the tomb of Quaid-e-Azam in Karachi is visited by people from all over the country.\n\n'
     'Quaid-e-Azam Muhammad Ali Jinnah is the founder of Pakistan. With hard work, honesty and unity, he led the Muslims of the subcontinent to get a separate homeland on 14 August 1947. His guiding words for us are: Faith, Unity and Discipline.\n\n'
     "Allama Muhammad Iqbal, the Poet of the East, gave Muslims the dream of a separate homeland through his poetry. Fatima Jinnah, the Quaid's sister, worked bravely for Pakistan and is called Madar-e-Millat, Mother of the Nation. We should learn from these heroes and serve our country honestly.\n\n"
     'Urdu: موہن جو دڑو، بادشاہی مسجد اور فیصل مسجد پاکستان کے مشہور مقامات ہیں، اور قائداعظم ہمارے سب سے بڑے رہنما ہیں۔'),
    ('Computer', 5, 'Email & Safe Browsing', 'ای میل اور محفوظ انٹرنیٹ استعمال',
     'Email is a way to send letters through the internet. Every email address has a name, the @ sign and a service name, like ali.student@example.com. When you write an email, give it a clear subject, write your message politely, and check the address carefully before pressing Send.\n\n'
     'Safe browsing means using the internet carefully. Never share your full name, home address, school name, photos or passwords with strangers online. A good password is long and hard to guess, and you should not tell it to anyone except your parents.\n\n'
     'If a website or message looks strange, or a stranger asks you personal questions, stop and tell a parent or teacher at once. Do not click unknown links or download files from websites you do not trust, because they may harm the computer. Always ask an elder before making a new account.\n\n'
     'Urdu: ای میل انٹرنیٹ کے ذریعے خط بھیجنے کا طریقہ ہے، اور ذاتی معلومات اجنبیوں کو کبھی نہیں دینی چاہئیں۔'),
    ('Life Skills', 5, 'Study Timetable & Exam Preparation', 'مطالعے کا ٹائم ٹیبل اور امتحان کی تیاری',
     'A study timetable is a simple plan that gives fixed time to each subject every day. Write your school subjects in a list, give more time to difficult subjects like Maths, and keep short breaks of 5 to 10 minutes after every 30 to 40 minutes of study. Stick the timetable near your study place and follow it daily.\n\n'
     'Do not leave all revision for the night before the exam. Revise each lesson on the same day it is taught, read it again after a few days, and practise writing answers, sums and spellings by hand. Writing practice helps you remember better than only reading.\n\n'
     'Before the exam, sleep well, eat a healthy breakfast and pack your bag with pens, pencils, a ruler and your roll number slip. In the exam hall, read every question carefully, attempt the easy questions first, and keep some minutes at the end to check your paper.\n\n'
     'Urdu: ٹائم ٹیبل کے مطابق روزانہ پڑھنا، وقت پر دہرائی کرنا اور پوری نیند لینا امتحان میں کامیابی کی کنجی ہے۔'),
]

QUESTIONS_1_5_EXTRA = {
    'Shapes & Patterns': [
        (1, 'A roti is round like which shape?', ['Circle', 'Square', 'Triangle', 'Rectangle'], 'A', 'A roti is round like a circle.'),
        (1, 'How many sides does a triangle have?', ['Two', 'Three', 'Four', 'Five'], 'B', 'A triangle has three sides.'),
        (1, 'Red, blue, red, blue — what comes next?', ['Blue', 'Green', 'Red', 'Yellow'], 'C', 'The pattern red, blue starts again with red.'),
        (1, 'A book is like which shape?', ['Circle', 'Triangle', 'Square', 'Rectangle'], 'D', 'A book is like a rectangle.'),
    ],
    'Colours, Animals & Things Around Us': [
        (1, 'What colour is an apple in the lesson?', ['Green', 'Red', 'Blue', 'Yellow'], 'B', 'An apple is red.'),
        (1, 'What colour are leaves?', ['Red', 'Blue', 'Green', 'Yellow'], 'C', 'Leaves are green.'),
        (1, 'Which animal gives us milk in the lesson?', ['Cat', 'Dog', 'Bird', 'Goat'], 'D', 'A goat gives us milk.'),
        (1, 'Which thing do we use in school?', ['Pencil', 'Spoon', 'Plate', 'Key'], 'A', 'We use a pencil in school.'),
    ],
    'My Body & Senses': [
        (1, 'We see with our ____.', ['Ears', 'Nose', 'Eyes', 'Hands'], 'C', 'We see with our eyes.'),
        (1, 'We hear with our ____.', ['Ears', 'Eyes', 'Tongue', 'Feet'], 'A', 'We hear with our ears.'),
        (1, 'We smell with our ____.', ['Hands', 'Nose', 'Ears', 'Eyes'], 'B', 'We smell with our nose.'),
        (1, 'How many senses are in the lesson?', ['Three', 'Four', 'Six', 'Five'], 'D', 'See, hear, smell, taste and touch are five senses.'),
    ],
    'Urdu Haroof: Jeem to Seen': [
        (1, 'ج is which letter?', ['Jeem', 'Seen', 'Ray', 'Daal'], 'A', 'ج is Jeem, as in جگ.'),
        (1, 'چاند (moon) starts with which letter?', ['س', 'چ', 'ر', 'د'], 'B', 'چاند starts with چ.'),
        (1, 'روٹی (roti) starts with which letter?', ['ج', 'خ', 'ر', 'ز'], 'C', 'روٹی starts with ر.'),
        (1, 'سورج (sun) starts with which letter?', ['ڈ', 'ح', 'چ', 'س'], 'D', 'سورج starts with س.'),
    ],
    'Sindhi Colours & Counting': [
        (1, 'ڳاڙهو (gaarho) means which colour?', ['Green', 'Blue', 'Red', 'Yellow'], 'C', 'ڳاڙهو means red.'),
        (1, 'سائو (saao) means which colour?', ['Green', 'Red', 'Yellow', 'Blue'], 'A', 'سائو means green.'),
        (1, 'هڪ (hik) means which number?', ['2', '1', '3', '5'], 'B', 'هڪ means 1.'),
        (1, 'پنج (panj) means which number?', ['3', '4', '2', '5'], 'D', 'پنج means 5.'),
    ],
    'Allah & His Creation': [
        (1, 'Who made the sun and the moon?', ['Allah', 'People', 'Animals', 'Trees'], 'A', 'Allah made the sun and the moon.'),
        (1, 'What do we say to thank Allah?', ['Salaam', 'Alhamdulillah', 'Goodbye', 'Please'], 'B', 'We say Alhamdulillah to thank Allah.'),
        (1, 'Allah made ____.', ['Only trees', 'Only animals', 'Everything', 'Only the moon'], 'C', 'Allah made everything.'),
        (1, 'Allah loves ____.', ['Fighting', 'Shouting', 'Lying', 'Kindness'], 'D', 'Allah loves kindness.'),
    ],
    'My Home & Neighbours': [
        (1, 'Neighbours live ____ our home.', ['Far away', 'Near', 'In school', 'In the sky'], 'B', 'Neighbours live near our home.'),
        (1, 'What do we say to neighbours?', ['Salaam', 'Go away', 'Nothing', 'Bye forever'], 'A', 'We say salaam to neighbours.'),
        (1, 'Good neighbours ____.', ['Fight', 'Shout', 'Share and help', 'Hide'], 'C', 'Good neighbours share and help.'),
        (1, 'At home we eat, sleep and ____.', ['Fly', 'Swim', 'Drive', 'Play'], 'D', 'At home we eat, sleep and play.'),
    ],
    'Parts of a Computer': [
        (1, 'Which part shows pictures and words?', ['Screen', 'Mouse', 'Wire', 'Chair'], 'A', 'The screen shows pictures and words.'),
        (1, 'We press keys on the ____ to type.', ['Screen', 'Keyboard', 'Mouse', 'Box'], 'B', 'We press keys on the keyboard to type.'),
        (1, 'The mouse moves a small ____ on the screen.', ['Book', 'Ball', 'Arrow', 'Cup'], 'C', 'The mouse moves a small arrow.'),
        (1, 'What should we not touch?', ['The book', 'The chair', 'The bag', 'The wires'], 'D', 'Do not touch the wires.'),
    ],
    'Brushing Teeth & Good Habits': [
        (1, 'When should we brush our teeth?', ['Morning and night', 'Only at noon', 'Once a week', 'Never'], 'A', 'Brush in the morning and at night.'),
        (1, 'How much toothpaste do we put on the brush?', ['A lot', 'A little', 'None', 'A full cup'], 'B', 'Put a little toothpaste on the brush.'),
        (1, 'After brushing we spit and ____.', ['Sleep', 'Run', 'Rinse with water', 'Eat sweets'], 'C', 'After brushing, spit and rinse with water.'),
        (1, 'Sleeping early helps us wake up ____ for school.', ['Tired', 'Late', 'Angry', 'Fresh'], 'D', 'Sleep early to wake up fresh.'),
    ],
    'Time, Days & Months': [
        (2, 'How many days are there in a week?', ['5', '6', '7', '10'], 'C', 'There are 7 days in a week.'),
        (2, 'How many months are there in a year?', ['12', '7', '10', '24'], 'A', 'There are 12 months in a year.'),
        (2, 'Which hand of the clock tells the hour?', ['The long hand', 'The short hand', 'No hand', 'Both hands'], 'B', 'The short hand tells the hour.'),
        (2, 'Which of these is a day of the week?', ['January', 'March', 'Mango', 'Friday'], 'D', 'Friday is a day of the week.'),
    ],
    'Naming Words & Action Words': [
        (2, 'Which word is a naming word?', ['Run', 'Goat', 'Eat', 'Play'], 'B', 'Goat is the name of an animal, so it is a naming word.'),
        (2, 'Which word is an action word?', ['Book', 'Ali', 'Read', 'School'], 'C', 'Read tells what we do, so it is an action word.'),
        (2, "In 'Ali runs to school', which is the action word?", ['Runs', 'Ali', 'School', 'To'], 'A', 'Runs tells what Ali does.'),
        (2, 'Which of these is a naming word?', ['Write', 'Jump', 'Sing', 'Mango'], 'D', 'Mango is the name of a fruit.'),
    ],
    'Plants Around Us': [
        (2, 'Which part of a plant is under the soil?', ['Leaves', 'Roots', 'Flower', 'Fruit'], 'B', 'Roots are under the soil and take in water.'),
        (2, 'What do plants need to grow?', ['Water, air and sunlight', 'Only stones', 'Only toys', 'No water'], 'A', 'Plants need water, air and sunlight.'),
        (2, 'Which tree gives us mangoes?', ['Wheat plant', 'Rose plant', 'Mango tree', 'Grass'], 'C', 'Mango trees give us mangoes.'),
        (2, 'What colour are most leaves?', ['Red', 'Blue', 'Black', 'Green'], 'D', 'Leaves are green and make food for the plant.'),
    ],
    'Urdu Words: Ghar aur School': [
        (2, "What does 'ghar' mean?", ['School', 'Home', 'Book', 'Water'], 'B', 'Ghar means home.'),
        (2, "What does 'kitab' mean?", ['Pen', 'Door', 'Book', 'Friend'], 'C', 'Kitab means book.'),
        (2, 'What is the Urdu word for water?', ['Pani', 'Qalam', 'Dost', 'Darwaza'], 'A', 'Pani means water.'),
        (2, "What does 'ustad' mean?", ['Food', 'Home', 'Pen', 'Teacher'], 'D', 'Ustad means teacher.'),
    ],
    'Sindhi Words: Ghar ja Naala': [
        (2, "What does 'gharu' mean in Sindhi?", ['Book', 'Home', 'Pen', 'Friend'], 'B', 'Gharu means home.'),
        (2, "What does 'mani' mean?", ['Door', 'Water', 'Roti or bread', 'School'], 'C', 'Mani means roti or bread.'),
        (2, 'What is the Sindhi word for book?', ['Kitabu', 'Daru', 'Mani', 'Pani'], 'A', 'Kitabu means book.'),
        (2, "What does 'dostu' mean?", ['Teacher', 'Door', 'Water', 'Friend'], 'D', 'Dostu means friend.'),
    ],
    'Prophet Muhammad (PBUH): Kindness to All': [
        (2, 'How did Prophet Muhammad (PBUH) speak to children?', ['Harshly', 'Gently', 'Loudly', 'He never spoke'], 'B', 'He loved children and spoke to them gently.'),
        (2, 'What did Prophet Muhammad (PBUH) share with others?', ['His food', 'Nothing', 'Stones', 'Toys only'], 'A', 'He shared his food with others.'),
        (2, 'How should we treat animals?', ['Hurt them', 'Not give water', 'Be kind and give water', 'Chase them'], 'C', 'He told us not to hurt animals and to give them water.'),
        (2, 'What should we do to follow Prophet Muhammad (PBUH)?', ['Hurt others', 'Shout at friends', 'Never help', 'Speak kindly and help others'], 'D', 'We should speak kindly and help others.'),
    ],
    'Helpers in Our Community': [
        (2, 'Who teaches us in school?', ['Doctor', 'Teacher', 'Farmer', 'Postman'], 'B', 'A teacher teaches us in school.'),
        (2, 'Who helps sick people?', ['Shopkeeper', 'Policeman', 'Doctor', 'Teacher'], 'C', 'A doctor helps sick people.'),
        (2, 'Who grows wheat and vegetables?', ['Farmer', 'Postman', 'Doctor', 'Policeman'], 'A', 'A farmer grows wheat and vegetables.'),
        (2, 'Who brings letters to us?', ['Teacher', 'Farmer', 'Shopkeeper', 'Postman'], 'D', 'A postman brings letters.'),
    ],
    'Typing Letters & Numbers': [
        (2, 'What happens when you press a letter key?', ['The computer turns off', 'That letter comes on the screen', 'Water comes out', 'Nothing happens'], 'B', 'Pressing a letter key types that letter on the screen.'),
        (2, 'Where are the number keys on a keyboard?', ['At the top', 'Under the table', 'On the mouse', 'On the screen only'], 'A', 'Number keys are at the top of the keyboard.'),
        (2, 'What does the space bar do?', ['Types a number', 'Turns off the screen', 'Makes a space between words', 'Makes a loud sound'], 'C', 'The space bar makes a space between words.'),
        (2, 'How should you press the keys?', ['Very hard', 'With a stone', 'By hitting them', 'Gently'], 'D', 'Press keys gently.'),
    ],
    'Sharing & Taking Turns': [
        (2, 'What does sharing mean?', ['Keeping everything', 'Giving some of what we have to others', 'Pushing friends', 'Hiding food'], 'B', 'Sharing means giving some of what we have to others.'),
        (2, 'What should you do in a line for water?', ['Push everyone', 'Run away', 'Wait for your turn', 'Shout loudly'], 'C', 'Wait in line for your turn.'),
        (2, 'If you have two rotis and a friend is hungry, what is good to do?', ['Give one roti to your friend', 'Hide both rotis', 'Throw the rotis', 'Eat quickly and run'], 'A', 'Sharing one roti makes everyone happy.'),
        (2, 'What do good children do when playing?', ['Never let others play', 'Push others', 'Take all toys', 'Share and wait for their turn'], 'D', 'Good children share and wait for their turn.'),
    ],
    'Measurement: Length, Weight & Capacity': [
        (3, 'How many centimetres are there in 1 metre?', ['10', '50', '100', '1000'], 'C', 'There are 100 centimetres in 1 metre.'),
        (3, 'Which unit do we use to measure the weight of sugar at the bazaar?', ['Litres', 'Kilograms', 'Metres', 'Centimetres'], 'B', 'Weight is measured in kilograms.'),
        (3, 'Milk in a bottle is measured in which unit?', ['Kilograms', 'Metres', 'Centimetres', 'Litres'], 'D', 'Liquids like milk are measured in litres.'),
        (3, 'What do we use to measure the length of a pencil?', ['A ruler', 'A weighing scale', 'A bottle', 'A clock'], 'A', 'A ruler measures length, such as a pencil in centimetres.'),
    ],
    'Punctuation & Capital Letters': [
        (3, 'Which mark ends a question?', ['Full stop (.)', 'Comma (,)', 'Question mark (?)', 'No mark'], 'C', 'A question mark ends a question.'),
        (3, 'Which sentence is written correctly?', ['ali goes to school.', 'Ali goes to school.', 'ali Goes to School', 'Ali goes to school?'], 'B', 'A sentence starts with a capital letter and ends with a full stop.'),
        (3, 'Which word must always start with a capital letter?', ['book', 'mango', 'school', 'Fatima'], 'D', 'Names of people, like Fatima, start with a capital letter.'),
        (3, 'What does a comma (,) show in a sentence?', ['A short pause', 'The end of a question', 'A loud voice', 'A new page'], 'A', 'A comma shows a short pause.'),
    ],
    'The Water Cycle & Weather': [
        (3, 'When the Sun heats river water and it rises into the air, this is called what?', ['Rain', 'Evaporation', 'Condensation', 'Wind'], 'B', 'Water rising into the air is evaporation.'),
        (3, 'What do tiny water drops together make in the sky?', ['Stones', 'Sand', 'Clouds', 'Smoke'], 'C', 'Many tiny drops together make clouds.'),
        (3, 'When water drops in clouds become heavy, what happens?', ['They fall as rain', 'They become fire', 'They turn into soil', 'They disappear forever'], 'A', 'Heavy drops fall as rain.'),
        (3, 'Why are farmers happy in the rainy season?', ['Their crops get water', 'The days become longer', 'The river dries up', 'They can sleep all day'], 'A', 'Rain gives water to the crops.'),
    ],
    'Urdu Kahani: Sabaq Amoz Kahaniyan': [
        (3, 'What is a kahani?', ['A song', 'A story', 'A game', 'A poem only'], 'B', 'A kahani is a story.'),
        (3, 'What did the thirsty crow drop into the pot?', ['Sand', 'Leaves', 'Stones', 'Bread'], 'C', 'The crow dropped stones into the pot.'),
        (3, 'Why did the water rise in the pot?', ['The crow drank it', 'Rain fell into it', 'The pot broke', 'The stones pushed the water up'], 'D', 'Stones dropped in made the water rise.'),
        (3, 'What is the lesson of the thirsty crow story?', ['Where there is a will, there is a way', 'Never drink water', 'Crows cannot fly', 'Stones are food'], 'A', 'The crow kept trying and found a way to drink.'),
    ],
    'Sindhi Kahani: Sabaq Amoz': [
        (3, 'In which language do we read stories in Sindhi class?', ['English', 'Sindhi', 'Arabic only', 'Punjabi'], 'B', 'Sindhi class stories are in the Sindhi language.'),
        (3, 'What did the kind farmer share with the hungry traveller?', ['His house', 'His money', 'His roti', 'His clothes'], 'C', 'The farmer shared his roti.'),
        (3, 'How did the traveller help the farmer later?', ['He helped in the field', 'He gave him a car', 'He built a school', 'He sang a song'], 'A', 'The traveller came back and helped in the field.'),
        (3, 'What is the lesson of this story?', ['Never share food', 'Kindness always comes back to us', 'Farmers should not work', 'Travellers are always hungry'], 'B', 'The story teaches that kindness comes back to us.'),
    ],
    'The Holy Quran: Our Guide': [
        (3, 'The Holy Quran is which book of Allah?', ['The first book', 'The last book', 'A story book', 'A school book'], 'B', 'The Holy Quran is the last book of Allah.'),
        (3, 'To whom was the Holy Quran revealed?', ['Prophet Muhammad (peace be upon him)', 'A king', 'A farmer', 'An angel only'], 'A', 'It was revealed to Prophet Muhammad (peace be upon him).'),
        (3, 'Which of these does the Quran teach us?', ['To tell lies', 'To be unkind', 'To tell the truth and help the poor', 'To waste water'], 'C', 'The Quran teaches truth and helping poor people.'),
        (3, 'How should we keep the Holy Quran?', ['On the floor', 'In a clean and high place', 'Near dirty shoes', 'Under other books'], 'B', 'We keep it in a clean and high place out of respect.'),
    ],
    'Provinces & Cities of Pakistan': [
        (3, 'How many provinces does Pakistan have?', ['Two', 'Three', 'Four', 'Ten'], 'C', 'Pakistan has four provinces.'),
        (3, 'What is the capital city of Pakistan?', ['Karachi', 'Lahore', 'Sukkur', 'Islamabad'], 'D', 'Islamabad is the capital of Pakistan.'),
        (3, 'Karachi and Sukkur are cities in which province?', ['Sindh', 'Punjab', 'Balochistan', 'Khyber Pakhtunkhwa'], 'A', 'Karachi and Sukkur are in Sindh.'),
        (3, 'Quetta is a city in which province?', ['Punjab', 'Balochistan', 'Sindh', 'Khyber Pakhtunkhwa'], 'B', 'Quetta is in Balochistan.'),
    ],
    'Drawing & Painting on a Computer': [
        (3, 'Which program can we use to draw on a computer?', ['Paint', 'A calculator', 'A clock', 'A music player only'], 'A', 'Paint is a drawing program.'),
        (3, 'Which tool fills a shape with colour?', ['Pencil tool', 'Eraser tool', 'Fill tool', 'Mouse wheel'], 'C', 'The fill tool fills a shape with colour.'),
        (3, 'What should we do when our picture is ready?', ['Turn off without saving', 'Save it', 'Delete it', 'Hide the mouse'], 'B', 'Saving keeps the picture so we can see it again.'),
        (3, 'Which tool helps us fix a mistake in our drawing?', ['Brush tool', 'Fill tool', 'Pencil tool', 'Eraser tool'], 'D', 'The eraser tool removes mistakes.'),
    ],
    'Staying Safe at Home & School': [
        (3, 'Which of these should children not touch at home?', ['A book', 'A sharp knife', 'A soft toy', 'A pencil'], 'B', 'Sharp knives can cut us, so children should not touch them.'),
        (3, 'What should you do if you fall and get hurt at school?', ['Hide it', 'Push your friend', 'Tell your teacher', 'Run home alone'], 'C', 'Tell your teacher if you get hurt.'),
        (3, 'What should you do if a stranger offers you sweets to go with him?', ['Go with him', 'Say no and tell your parents or teacher', 'Take the sweets quietly', 'Follow him slowly'], 'B', 'Never go with a stranger; tell parents or teacher.'),
        (3, 'How should we move on the school stairs?', ['Push friends', 'Run fast', 'Jump down', 'Walk slowly and not push'], 'D', 'Walking slowly and not pushing keeps everyone safe.'),
    ],
    'Geometry: Shapes, Angles & Lines': [
        (3, 'How many degrees is a right angle?', ['45 degrees', '180 degrees', '90 degrees', '360 degrees'], 'C', 'A right angle, like the corner of a notebook, is exactly 90 degrees.'),
        (3, 'Which shape has 4 equal sides and 4 right angles?', ['Triangle', 'Square', 'Circle', 'Rectangle'], 'B', 'A square has 4 equal sides and 4 right angles.'),
        (3, 'Lines that never meet, however far they go, are called:', ['Parallel lines', 'Curved lines', 'Short lines', 'Broken lines'], 'A', 'Parallel lines, like train rails, never meet.'),
        (3, 'An angle bigger than 90 degrees is called:', ['An acute angle', 'A right angle', 'A straight angle', 'An obtuse angle'], 'D', 'Angles bigger than 90 degrees are obtuse angles.'),
    ],
    'Adjectives, Adverbs & Prepositions': [
        (3, "In 'a sweet mango', which word is the adjective?", ['Mango', 'Sweet', 'A', 'None of these'], 'B', 'Sweet describes the mango, so it is an adjective.'),
        (3, "In 'Ali runs quickly', which word is the adverb?", ['Ali', 'Runs', 'Quickly', 'None of these'], 'C', 'Quickly tells how Ali runs, so it is an adverb.'),
        (3, 'Which word is a preposition?', ['Under', 'Happy', 'Slowly', 'Children'], 'A', "Under shows position, as in 'under the charpai'."),
        (3, 'Many adverbs end in:', ['-ing', '-ed', '-ful', '-ly'], 'D', 'Many adverbs end in -ly, like slowly and happily.'),
    ],
    'Matter: Solids, Liquids & Gases': [
        (3, 'Which of these is a solid?', ['Milk', 'Ice', 'Steam', 'Air'], 'B', 'Ice is a solid with a fixed shape and volume.'),
        (3, 'Liquids take the shape of:', ['The sun', 'Their colour', 'The container they are poured into', 'The wind'], 'C', 'Liquids have no fixed shape; they take the shape of their glass or bottle.'),
        (3, 'When water is heated and boils, it changes into:', ['Ice', 'Stone', 'Oil', 'Steam'], 'D', 'Boiling water changes into steam, a gas.'),
        (3, 'Which statement about gases is correct?', ['They spread out to fill all the space they can', 'They have a fixed shape', 'They are always cold', 'They cannot move'], 'A', 'Gases have no fixed shape or volume and spread out.'),
    ],
    'Urdu Khat: Dost ko Khat': [
        (3, 'What do we write at the top of a friendly Urdu letter?', ['Only our name', 'Our address and the date', 'A poem', 'The price of stamps'], 'B', 'A friendly letter begins with our address and the date at the top.'),
        (3, 'The middle part of the letter contains:', ['The main message', 'Only the greeting', 'Our roll number', 'A drawing'], 'A', 'The main message is written in the middle part of the letter.'),
        (3, 'How should a good letter be?', ['Messy and rude', 'Full of spelling mistakes', 'Neat, polite and clear', 'Written without full stops'], 'C', 'A good letter is neat, polite, and has correct spelling and punctuation.'),
        (3, 'At the end of a letter to a friend, we write:', ['The date again', 'A maths question', 'Nothing at all', 'Good wishes and our name'], 'D', "We end with good wishes and our name, like 'Tumhara dost, Ahmed.'"),
    ],
    'Sindhi Khat aen Darkhwast': [
        (3, 'A darkhwast is written to:', ['A friend in another village', 'A shopkeeper', 'A teacher or headmaster', 'A cricket player'], 'C', 'A darkhwast is a formal application to a teacher or headmaster.'),
        (3, 'What is written in one short line after the address in a darkhwast?', ['The subject', 'A story', "Our father's name", 'A song'], 'A', "The subject, such as 'Leave for two days', is written in one short line."),
        (3, 'At the end of a darkhwast we write:', ['Only a drawing', 'Our name, class, roll number and date', 'The names of all our friends', 'Nothing'], 'B', 'We end with our name, class, roll number and the date.'),
        (3, 'The words in a darkhwast should be:', ['Rude and angry', 'Very long and confusing', 'Funny jokes', 'Respectful and polite'], 'D', "A darkhwast uses respectful words like 'meherbani kare' (kindly)."),
    ],
    'Seerat-un-Nabi: Madinah Days': [
        (3, 'The migration of Prophet Muhammad (peace be upon him) to Madinah is called:', ['The Hijrah', 'The Hajj', 'The Miraj', 'The Fatah'], 'A', 'The journey from Makkah to Madinah is called the Hijrah.'),
        (3, 'What did the Prophet (peace be upon him) build first in Madinah?', ['A palace', 'Masjid-e-Nabawi', 'A big bazaar', 'A fort'], 'B', 'He first built Masjid-e-Nabawi in Madinah.'),
        (3, 'The Ansar were:', ['People who came from Makkah', 'Traders from Syria', 'The helpers of Madinah', 'Soldiers of Persia'], 'C', 'Ansar means helpers; they were the people of Madinah who helped the Muhajireen.'),
        (3, 'The Charter of Madinah gave rights and protection to:', ['Only rich people', 'Only traders', 'Only visitors', 'All people of the city, including non-Muslims'], 'D', 'The Charter of Madinah protected all people of the city.'),
    ],
    'Rivers & Farming in Sindh': [
        (3, 'Which river is the lifeline of Sindh?', ['River Ravi', 'Indus River', 'River Jhelum', 'River Chenab'], 'B', 'The Indus River flows through Sindh and makes its land fertile.'),
        (3, 'Which of these is a famous barrage in Sindh?', ['Tarbela Dam', 'Mangla Dam', 'Sukkur Barrage', 'Warsak Dam'], 'C', 'Sukkur Barrage, along with Guddu and Kotri, is a famous barrage in Sindh.'),
        (3, 'Which crops are grown in the summer (kharif) season in Sindh?', ['Cotton, rice and sugarcane', 'Wheat and mustard', 'Only apples', 'Only tea'], 'A', 'Cotton, rice and sugarcane are kharif crops grown in summer.'),
        (3, 'The Indus River finally falls into:', ['A lake in Punjab', 'The mountains', 'River Ravi', 'The Arabian Sea'], 'D', 'The Indus falls into the Arabian Sea near Thatta and Badin.'),
    ],
    'Word Processing Basics': [
        (3, 'The blinking line that shows where words will appear is called:', ['The mouse', 'The cursor', 'The printer', 'The folder'], 'B', 'The cursor shows where our typed words will appear.'),
        (3, 'Bold formatting makes words:', ['Slanting', 'Invisible', 'Thick and dark', 'Very small'], 'C', 'Bold makes words thick and dark.'),
        (3, 'Which keys do we press to save our work?', ['Ctrl+C', 'Ctrl+V', 'Ctrl+Z', 'Ctrl+S'], 'D', 'Ctrl+S saves the document so work is not lost.'),
        (3, 'To undo a mistake, we press:', ['Ctrl+Z', 'Ctrl+S', 'Ctrl+P', 'Ctrl+A'], 'A', 'Ctrl+Z undoes the last mistake.'),
    ],
    'First Aid & Emergency Help': [
        (3, 'What is the first rule of first aid?', ['Run away', 'Stay calm and call an adult', 'Shout loudly', 'Give medicine at once'], 'B', 'First stay calm and call an adult for help.'),
        (3, 'To stop bleeding from a cut, we should:', ['Press a clean cloth firmly on the wound', 'Put soil on the wound', 'Wash it with dirty water', 'Leave it open'], 'A', 'Pressing a clean cloth firmly helps stop the bleeding.'),
        (3, 'For a small burn, we should:', ['Put oil on it', 'Put toothpaste on it', 'Cool it with clean running water', 'Cover it with soil'], 'C', 'A small burn should be cooled with clean running water.'),
        (3, 'In an emergency in Pakistan, which number calls Rescue for an ambulance?', ['15', '100', '999', '1122'], 'D', 'Rescue 1122 is called for an ambulance in an emergency.'),
    ],
    'Ratio, Proportion & Average': [
        (3, 'What is the simplified ratio of 6 mangoes to 3 oranges?', ['2:1', '6:1', '3:2', '1:2'], 'A', 'Divide both numbers by 3: 6:3 = 2:1.'),
        (3, 'If 2 rotis need 1 cup of flour, how many cups do 4 rotis need?', ['1 cup', '2 cups', '3 cups', '4 cups'], 'B', '4:2 simplifies to 2:1, so 4 rotis need 2 cups.'),
        (3, 'What is the average of 10, 20 and 30?', ['10', '30', '20', '60'], 'C', '(10 + 20 + 30) ÷ 3 = 60 ÷ 3 = 20.'),
        (3, 'To find an average, what do we do?', ['Multiply all numbers', 'Subtract the smallest number', 'Add numbers and multiply by how many there are', 'Add numbers and divide by how many there are'], 'D', 'Average = total of numbers ÷ how many numbers there are.'),
    ],
    'Reading Comprehension & Summary Writing': [
        (3, 'What is the main idea of a paragraph?', ['The first word', 'The most important point', 'The longest sentence', 'A new word'], 'B', 'The main idea is the most important point of the paragraph.'),
        (3, "In the lesson, what does the word 'wide' mean for the Indus River?", ['Very deep', 'Very fast', 'Broad from one side to the other', 'Full of boats'], 'C', 'Wide means broad from one side to the other.'),
        (3, 'A good summary is written in:', ['Your own words', 'Copied full sentences', 'Only one word', 'Your own opinion'], 'A', 'A summary is short and written in your own words, without opinion.'),
        (3, 'About how long is a summary compared with the original text?', ['The same length', 'Twice as long', 'Ten times longer', 'About one-third as long'], 'D', 'A summary is usually about one-third the length of the original.'),
    ],
    'Earth, Sun & the Solar System': [
        (3, 'How many planets move around the Sun?', ['Seven', 'Eight', 'Nine', 'Ten'], 'B', 'There are eight planets in our Solar System.'),
        (3, 'Earth is which planet from the Sun?', ['First', 'Second', 'Fourth', 'Third'], 'D', 'Mercury, Venus, then Earth — Earth is third.'),
        (3, 'What causes day and night on Earth?', ['Earth spinning on its axis', 'The Moon moving', 'Clouds covering the Sun', 'Earth stopping'], 'A', "Earth's spin in about 24 hours causes day and night."),
        (3, 'How long does Earth take to go once around the Sun?', ['24 hours', 'About 30 days', 'About 365 days', 'About 10 years'], 'C', 'One full journey around the Sun takes about 365 days, one year.'),
    ],
    'Urdu Mazmoon: Mera Pasandeeda Mashghala': [
        (3, 'What are the three parts of a good mazmoon?', ['Beginning, middle and ending', 'Title, picture and name', 'Questions, answers and marks', 'Reading, writing and speaking'], 'A', 'A mazmoon has a beginning (tamheed), middle details and an ending (khatima).'),
        (3, 'In the beginning of a mazmoon, you should:', ['Write all details at once', 'Introduce your topic in two or three sentences', 'Write the ending first', 'Only write your name'], 'B', 'The beginning introduces the topic in two or three sentences.'),
        (3, 'When should you start a new paragraph in a mazmoon?', ['After every word', 'Never', 'For each new idea', 'Only at the end'], 'C', 'Make a new paragraph for each new idea.'),
        (3, 'Which of these is given as an example of a hobby in the lesson?', ['Sleeping all day', 'Watching the road', 'Breaking toys', 'Gardening'], 'D', 'Reading, cricket and gardening are given as hobby examples.'),
    ],
    'Shah Latif: Sindh jo Azeem Shair': [
        (3, 'Where is the shrine of Shah Abdul Latif Bhittai?', ['Karachi', 'Bhit Shah', 'Sukkur', 'Lahore'], 'B', 'Shah Latif lived at Bhit Shah, where his shrine is today.'),
        (3, "What is the name of Shah Latif's famous book of poetry?", ['Shah Jo Risalo', 'Diwan-e-Ghalib', 'Bang-e-Dara', 'Kulliyat'], 'A', 'His poetry is collected in Shah Jo Risalo.'),
        (3, 'The parts of Shah Jo Risalo are called:', ['Chapters', 'Lessons', 'Stories', 'Surs'], 'D', 'The Risalo is divided into parts called Surs, like Sur Kalyan.'),
        (3, "Which instrument is used when singing Shah Latif's poetry?", ['Guitar', 'Piano', 'Tambooro', 'Drum set'], 'C', 'His poetry is sung with the tambooro.'),
    ],
    'Rights of Parents & Neighbours': [
        (3, 'What does the Quran teach about speaking to parents?', ['Speak loudly to them', "Do not even say 'uff' to them in anger", 'Ignore them', 'Only talk to them on Eid'], 'B', "Allah commands kindness to parents and not saying 'uff' in anger."),
        (3, 'When parents grow old, children should:', ['Leave them alone', 'Send them away', 'Stop praying for them', 'Take special care of them'], 'D', 'Children must care for old parents as parents cared for them.'),
        (3, 'According to the lesson, a true believer:', ['Harms his neighbour', 'Makes loud noise at night', 'Does not harm his neighbour', 'Never greets neighbours'], 'C', 'The Prophet (peace be upon him) taught that a believer does not harm his neighbour.'),
        (3, 'Which is a right of neighbours mentioned in the lesson?', ['Sharing food with them', 'Taking their things', 'Blocking their door', 'Shouting at them'], 'A', 'We should help neighbours and share food with them.'),
    ],
    'Famous Places & Heroes of Pakistan': [
        (3, 'Mohenjo-daro is famous because it is:', ['A new city', 'One of the oldest cities in the world', 'The capital of Pakistan', 'A sea port'], 'B', 'Mohenjo-daro was built about 4,500 years ago near the Indus River.'),
        (3, 'Who is the founder of Pakistan?', ['Allama Iqbal', 'Fatima Jinnah', 'Quaid-e-Azam Muhammad Ali Jinnah', 'Liaquat Ali Khan'], 'C', 'Quaid-e-Azam Muhammad Ali Jinnah founded Pakistan on 14 August 1947.'),
        (3, "What are the Quaid's guiding words?", ['Faith, Unity and Discipline', 'Work, Play, Rest', 'Read, Write, Speak', 'Health, Wealth, Fame'], 'A', 'His guiding words are Faith, Unity and Discipline.'),
        (3, 'Fatima Jinnah is called:', ['Poet of the East', 'Founder of Pakistan', 'Queen of Sindh', 'Madar-e-Millat'], 'D', 'Fatima Jinnah is called Madar-e-Millat, Mother of the Nation.'),
    ],
    'Email & Safe Browsing': [
        (3, 'Every email address must contain which sign?', ['#', '@', '%', '&'], 'B', 'An email address has a name, the @ sign and a service name.'),
        (3, 'Before pressing Send on an email, you should:', ['Check the address carefully', 'Delete the subject', 'Add your password', 'Close the computer'], 'A', 'Check the address carefully before pressing Send.'),
        (3, 'Which of these should you never share with strangers online?', ['Your favourite colour', 'The name of a game', 'A joke', 'Your home address and passwords'], 'D', 'Never share your address, school name, photos or passwords with strangers.'),
        (3, 'If a stranger online asks you personal questions, you should:', ['Answer everything', 'Send your photo', 'Stop and tell a parent or teacher', 'Share your password'], 'C', 'Stop and tell a parent or teacher at once.'),
    ],
    'Study Timetable & Exam Preparation': [
        (3, 'In a study timetable, which subjects should get more time?', ['Difficult subjects like Maths', 'Easy subjects', 'No subjects', 'Only drawing'], 'A', 'Give more time to difficult subjects like Maths.'),
        (3, 'How long should a break be after 30 to 40 minutes of study?', ['2 hours', '5 to 10 minutes', 'No break ever', 'One full day'], 'B', 'Keep short breaks of 5 to 10 minutes.'),
        (3, 'When is the best time to first revise a lesson?', ['The night before the exam only', 'After one year', 'On the same day it is taught', 'Never'], 'C', 'Revise each lesson on the same day it is taught.'),
        (3, 'In the exam hall, which questions should you attempt first?', ['The hardest questions', 'No questions', 'Only the last question', 'The easy questions'], 'D', 'Attempt the easy questions first, then check your paper at the end.'),
    ],
}
