# Builds project/English.dc.html as an LTR English mirror of project/Main.dc.html
import sys, re, urllib.parse
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
miss = []
def R(a, b, n=None):
    global s
    c = s.count(a)
    if c == 0 or (n is not None and c != n):
        miss.append((a[:60], c)); return
    s = s.replace(a, b)

# ---- structure / direction ----
R('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">')
R('<title>فاطمة البلوشي — حبر وأثر</title>', '<title>Fatma Ali AlBlooshi | Emirati Author, Speaker &amp; Trainer</title>')
R('<div dir="rtl" style=', '<div dir="ltr" lang="en" style=')
R('.thread{display:block;position:fixed;top:0;right:0;', '.thread{display:block;position:fixed;top:0;left:0;')
R('@keyframes slideSide{from{opacity:0;translate:-60px 0}', '@keyframes slideSide{from{opacity:0;translate:60px 0}')
R('text-decoration: none; margin-left: auto">', 'text-decoration: none; margin-right: auto">')
R('position: absolute; bottom: -22px; right: -12px;', 'position: absolute; bottom: -22px; left: -12px;')
R('transform: translate(-16px, 16px) rotate(-3deg)', 'transform: translate(16px, 16px) rotate(3deg)')
R('position: absolute; bottom: 24px; left: -12px;', 'position: absolute; bottom: 24px; right: -12px;')
R('position: absolute; bottom: 12px; right: 12px;', 'position: absolute; bottom: 12px; left: 12px;', 4)
R('border-right: 2px solid #4A3F80">', 'border-left: 2px solid #4A3F80">')
R('padding: 0 28px 0 0">', 'padding: 0 0 0 28px">')
R('position: absolute; right: -9px; top: 24px;', 'position: absolute; left: -9px; top: 24px;')
R('position: absolute; top: 12px; left: 12px; width: 44px', 'position: absolute; top: 12px; right: 12px; width: 44px', 4)
R(' ←</', ' →</')

# ---- nav / hero ----
R('فاطمة علي <span style="color: #F0AC15">البلوشي</span>', 'Fatma Ali <span style="color: #F0AC15">AlBlooshi</span>')
R('<a href="#en" style="border: 1px solid #4A3F80; color: #F6EFE2; padding: 8px 14px; border-radius: 999px; text-decoration: none; font-size: 14px">EN</a>',
  '<a href="Main.dc.html" lang="ar" style="border: 1px solid #4A3F80; color: #F6EFE2; padding: 8px 14px; border-radius: 999px; text-decoration: none; font-size: 14px">العربية</a>')
R('>احجز جلسة</a>', '>Book a session</a>')
R('aria-label="الأقسام"', 'aria-label="Sections"')
R('>الكتب</a>', '>Books</a>')
R('>بوصلة وأثر</a>', '>Bawsala wa Athar</a>')
R('>خدماتي</a>', '>Services</a>')
R('>بودكاست ريشة</a>', '>Reesha podcast</a>')
R('>مقاطع</a>', '>Reels</a>')
R('>الأخبار</a>', '>News</a>')
R('>تواصل</a>', '>Contact</a>')
R('كاتبة · صانعة محتوى · متحدثة · مدربة في تطوير الذات', 'Writer · Content creator · Speaker · Self-development trainer')
R('من الكلمة…<br><span style="color: #F0AC15">إلى الأثر</span>', 'From the word…<br><span style="color: #F0AC15">to the impact</span>')
R('كل شيء يبدأ بفكرة، أو كلمة، أو شعور يستحق أن يصل. أنا فاطمة علي البلوشي، أكتب وأتحدث وأصنع مساحات يلتقي فيها الناس بأنفسهم.',
  'Everything begins with an idea, a word, or a feeling that deserves to be heard. I’m Fatma Ali AlBlooshi: I write, I speak, and I create spaces where people meet themselves.')
R('>احجز جلسة لفعالياتك مع فاطمة</a>', '>Book Fatma for your event</a>', 2)
R('>اطلب دفتر بوصلة وأثر</a>', '>Order the Bawsala wa Athar journal</a>', 2)
R('alt="فاطمة علي البلوشي، كاتبة إماراتية ومتحدثة ومدربة في تطوير الذات"', 'alt="Fatma Ali AlBlooshi, Emirati writer, speaker and self-development trainer"')
R('«هل هذا الطريق… يشبهني؟»', '“Does this path… feel like me?”', 2)
R("font-weight: 700; font-size: 24px; transform: rotate(-4deg)\">", "font-weight: 700; font-size: clamp(17px, 4.6vw, 24px); white-space: nowrap; transform: rotate(-4deg)\">")
R('✦ الكلمة ✦ الأثر ✦ البوصلة ✦ ريشة ✦ خمسة كتب ✦ جلسات ملهمة ✦ الكلمة ✦ الأثر ✦ البوصلة ✦ ريشة ✦ خمسة كتب ✦ جلسات ملهمة ✦ الكلمة ✦ الأثر ✦ البوصلة ✦ ريشة ✦',
  '✦ The word ✦ The impact ✦ The compass ✦ Reesha ✦ Five books ✦ Inspiring sessions ✦ The word ✦ The impact ✦ The compass ✦ Reesha ✦ Five books ✦ Inspiring sessions ✦ The word ✦ The impact ✦ The compass ✦ Reesha ✦')
R('>إصدارات</div>', '>Books published</div>')
R('>حلقات من ريشة</div>', '>Reesha episodes</div>')
R('>منصات وفعاليات</div>', '>Stages and events</div>')
R('>ألوان للبوصلة</div>', '>Journal colours</div>')

# ---- books ----
R('>الكلمة التي أصبحت كتبًا</p>', '>Words that became books</p>')
R('>خمسة إصدارات، لكل منها حكاية</h2>', '>Five books, each with its own story</h2>')
R('border-radius: 999px">جديد</span></figcaption>', 'border-radius: 999px">New</span></figcaption>')
R('<span>انطباعات القرّاء</span>', '<span>Reader impressions</span>')
R('ماذا قال القرّاء عن «{{revBook}}»؟', 'What readers said about {{revBook}}')
R('>إغلاق ✕</button>', '>Close ✕</button>')
R('<blockquote style="margin: 0; font-size: 17px; line-height: 1.8">«{{r.text}}»</blockquote>', '<blockquote style="margin: 0; font-size: 17px; line-height: 1.8">“{{r.text}}”</blockquote>')
R('>من حفلات التوقيع</h3>', '>From the book signings</h3>')
R('>لحظات مع القرّاء في معارض الكتب وحفلات التوقيع</p>', '>Moments with readers at book fairs and signings</p>')
for i in range(1, 13):
    R(f'alt="فاطمة علي البلوشي مع القرّاء في حفل توقيع كتبها (صورة {i})"', f'alt="Fatma Ali AlBlooshi with readers at a book signing (photo {i})"')
R('>اسحب لمشاهدة المزيد →</p>', '>Swipe to see more →</p>')

# ---- compass ----
R('alt="دفتر بوصلة وأثر باللون {{colorName}}"', 'alt="Bawsala wa Athar journal in {{colorName}}"')
R('>اللون {{colorName}}</span>', '>{{colorName}}</span>')
R('>دفتر تفاعلي</p>', '>An interactive journal</p>')
R('>دفترٌ يعيدك إلى نفسك</h2>', '>A journal that brings you back to yourself</h2>')
R('أسئلة وصفحات ومساحة للكتابة. صنعتُ البوصلة، والأثرُ تكتبه أنت.', 'Questions, pages and space to write. I made the compass; the impact is yours to write.')
R('</span>أسئلة تأملية تساعدك تعرف أين تقف وإلى أين تريد</li>', '</span>Reflective questions to help you see where you stand and where you want to go</li>')
R('</span>صفحات لتحديد أهدافك ومتابعة أثرك</li>', '</span>Pages to set your goals and track your progress</li>')
R('</span>مساحة حرّة للكتابة والتعبير</li>', '</span>Free space to write and express yourself</li>')
R('>اطلبه…</p>', '>Order it…</p>')
R('>لنفسك</span>', '>For yourself</span>')
R('>لشخص قريب منك</span>', '>For someone close to you</span>')
R('>لزميل في العمل</span>', '>For a colleague</span>')
R('أي لون يشبهك؟ <span', 'Which colour feels like you? <span')
R('>90 درهم</span>', '>AED 90</span>')
R('?text=%D8%A3%D8%B1%D9%8A%D8%AF%20%D8%B7%D9%84%D8%A8%20%D8%AF%D9%81%D8%AA%D8%B1%20%D8%A8%D9%88%D8%B5%D9%84%D8%A9%20%D9%88%D8%A3%D8%AB%D8%B1',
  '?text=' + urllib.parse.quote("Hello, I'd like to order the Bawsala wa Athar journal"))
R('>اطلب دفترك عبر واتساب</a>', '>Order yours on WhatsApp</a>')
R('>السعر لا يشمل التوصيل</p>', '>Price does not include delivery</p>')
R('alt="دفاتر بوصلة وأثر بألوانها الأربعة"', 'alt="Bawsala wa Athar journals in all four colours"')
R('>أربعة ألوان، طريق واحد</figcaption>', '>Four colours, one path</figcaption>')
R('alt="دفتر بوصلة وأثر في يد قارئة"', 'alt="A Bawsala wa Athar journal in a reader’s hands"')
R('>بين يديك</figcaption>', '>In your hands</figcaption>')
R('alt="قارئة تتصفح دفتر بوصلة وأثر"', 'alt="A reader looking through the Bawsala wa Athar journal"')
R('>لحظة مع نفسك</figcaption>', '>A moment with yourself</figcaption>')
R('alt="كعوب دفاتر بوصلة وأثر بالألوان الأربعة"', 'alt="Spines of the Bawsala wa Athar journal in four colours"')

# ---- speaking ----
R('>…إلى الكلمة التي تُقال</p>', '>…to the spoken word</p>')
R('>أحوّل رسائلكم إلى جلسات ملهمة</h2>', '>I turn your message into inspiring sessions</h2>')
R('>احتياجكم</div>', '>Your need</div>')
R('>نبدأ من الهدف الذي تريدون الوصول إليه.</div>', '>We start from the goal you want to reach.</div>')
R('>رسالتكم</div>', '>Your message</div>')
R('>نصوغ الفكرة بكلمات تبقى.</div>', '>We shape the idea into words that last.</div>')
R('>جمهوركم</div>', '>Your audience</div>')
R('>نفصّل الجلسة على الفئة والمناسبة.</div>', '>We tailor the session to the audience and the occasion.</div>')
R('>الأثر</div>', '>The impact</div>')
R('>تجربة يأخذها الحضور معهم.</div>', '>An experience your audience takes home.</div>')
R('>اضغط على الفعالية لمشاهدة صورها</p>', '>Tap an event to see its photos</p>')
R('aria-label="الفعاليات"', 'aria-label="Events"')
R('justify-content: center; font-size: 15px">صورة {{ph.n}}</div>', 'justify-content: center; font-size: 15px">Photo {{ph.n}}</div>')

# ---- services ----
R('>خدماتي</p>', '>Services</p>')
R('>ماذا يمكن أن نصنع معًا؟</h2>', '>What can we create together?</h2>')
R('من الكلمة المكتوبة إلى الكلمة التي تُقال، أصمم معكم تجربة في تطوير الذات تناسب جهتكم وجمهوركم.', 'From the written word to the spoken word, I design a self-development experience that fits your organisation and your audience.')
R('>جلسة ملهمة</span>', '>Inspiring session</span>')
R('>حديث يترك أثرًا في المؤتمرات والمنتديات والمناسبات.</span>', '>A talk that leaves an impact at conferences, forums and events.</span>')
R('>حضوري أو عن بُعد</span>', '>In person or online</span>')
R('>احجز →</a>', '>Book →</a>', 3)
R('>02 · الأكثر طلبًا</span>', '>02 · Most requested</span>')
R('>ورشة تفاعلية</span>', '>Interactive workshop</span>')
R('>تمارين وكتابة وحوار مع فريقكم حول هدف واحد.</span>', '>Exercises, writing and conversation with your team around one goal.</span>')
R('>برنامج تدريبي في تطوير الذات</span>', '>Self-development training programme</span>')
R('>رحلة من عدة لقاءات لمجموعة ثابتة، مع متابعة بينها.</span>', '>A journey of several meetings for one group, with follow-up in between.</span>')
R('>بوصلة وأثر للجهات</span>', '>Bawsala wa Athar for organisations</span>')
R('>طلبات بالجملة لفرق العمل والمناسبات، مع إمكانية إضافة شعار الجهة.</span>', '>Bulk orders for teams and events, with the option to add your logo.</span>')
R('>اطلب عرض سعر →</a>', '>Request a quote →</a>')
R('>صناعة محتوى وشراكات</span>', '>Content creation and partnerships</span>')
R('>محتوى يحمل رسالتكم بصوت قريب من الناس.</span>', '>Content that carries your message in a voice close to people.</span>')
R('>مقاطع قصيرة · حملات · تعاونات</span>', '>Short videos · Campaigns · Collaborations</span>')
R('>تواصل →</a>', '>Get in touch →</a>')
R('>احجزوا أو اطلبوا عرضًا</h3>', '>Book or request a quote</h3>')
R('>أخبروني عن مناسبتكم، وأرد عليكم في أقرب وقت.</p>', '>Tell me about your event and I’ll get back to you soon.</p>')
R('font-weight: 700">الاسم<input', 'font-weight: 700">Name<input', 2)
R('font-weight: 700">الجهة<input', 'font-weight: 700">Organisation<input', 2)
R('font-weight: 700">البريد أو الهاتف<input', 'font-weight: 700">Email or phone<input')
R('font-weight: 700">نوع الجلسة<select', 'font-weight: 700">Session type<select')
R('<option>جلسة ملهمة</option><option>ورشة تفاعلية</option><option>برنامج تدريبي في تطوير الذات</option><option>بوصلة وأثر للجهات</option><option>صناعة محتوى وشراكات</option><option>أخرى</option>',
  '<option>Inspiring session</option><option>Interactive workshop</option><option>Self-development training programme</option><option>Bawsala wa Athar for organisations</option><option>Content creation and partnerships</option><option>Other</option>')
R('font-weight: 700">التاريخ المتوقع<input', 'font-weight: 700">Expected date<input')
R('font-weight: 700">عدد الحضور<input', 'font-weight: 700">Number of attendees<input')
R('grid-column: 1 / -1">رسالتكم وهدف الجلسة<textarea', 'grid-column: 1 / -1">Your message and the session’s goal<textarea')
R('>أرسل طلب الحجز</button>', '>Send booking request</button>')

# ---- testimonials ----
R('>انطباعات</p>', '>Impressions</p>')
R('>ماذا قالوا بعد الجلسات والورش؟</h2>', '>What people said after sessions and workshops</h2>')
T = [
 ('«يعطيج العافية. بصراحة بدعتي، وشرحج وايد سلس وسهل، وخليتينا نحس إن الموضوع وايد سهل. والله يوفقنا جميعًا.»', '“Thank you so much. Honestly, you were brilliant. Your explanation was so smooth and simple that you made the whole topic feel easy. May God grant us all success.”'),
 ('«الفضل لله ثم لك، استفدت جدًا من هالمعلومات. كنت مشتت جدًا من وين بدي بلّش، وحاطط ببالي فكرة لتقديم محتوى، مع إنو هالمجال قريب جدًا من مجال دراستي الإعلام والاتصال.»', '“Thanks to God and then to you, I benefited so much from this. I was really lost about where to start. I’d had an idea for creating content in mind, even though the field is very close to what I study, media and communication.”'),
 ('«شكرًا لج مدربة فاطمة، كانت ورشة جدًا مفيدة وممتعة. ننتظر ورشاتج ودوراتج القادمة.»', '“Thank you, Coach Fatma. The workshop was so useful and enjoyable. We’re looking forward to your next workshops and courses.”'),
 ('«أستاذة فاطمة، نورتينا اليوم وأثريتي الشباب بعلمج ومعرفتج. محظوظين بالتعرف عليج.»', '“Ms Fatma, you brightened our day and enriched our young people with your knowledge. We’re lucky to have met you.”'),
 ('«مبدعة ومتألقة وذات تأثير واضح منذ التقيت بك. أستلهم الكثير من عزيمتك، وثقتك بالله، ونظرتك الإيجابية للحياة، وعملك الدؤوب الذي لا يتوقف مهما كانت الصعوبات. دعائي لك بالتوفيق والاستمرار.»', '“Creative, brilliant, and a clear influence since the day I met you. I draw so much inspiration from your determination, your trust in God, your positive outlook on life, and your tireless work that never stops, whatever the difficulties. I pray for your continued success.”'),
]
for a, b in T: R(a, b)
R('>من رسائل الحضور</figcaption>', '>From attendees’ messages</figcaption>', 5)

# ---- partners ----
R('>شركاء الأثر</p>', '>Partners in impact</p>')
R('>جهات تعاونا معهم</h2>', '>Organisations I’ve worked with</h2>')
R('>مؤسسات حكومية، وجامعات، وجهات شبابية جمعتنا بها الكلمة والأثر.</p>', '>Government bodies, universities and youth organisations brought together with us by words and impact.</p>')
for a, b in [('المنتدى الدولي للاتصال الحكومي - إمارة الشارقة', 'International Government Communication Forum, Sharjah'),
             ('وزارة الثقافة والشباب', 'Ministry of Culture and Youth'),
             ('هيئة الشارقة للكتاب', 'Sharjah Book Authority'),
             ('جامعة الذيد', 'University of Al Dhaid'),
             ('جامعة الإمارات العربية المتحدة', 'United Arab Emirates University'),
             ('المؤسسة الاتحادية للشباب', 'Federal Youth Foundation'),
             ('مركز الشباب العربي', 'Arab Youth Center')]:
    R('color: #120F24">' + a + '</div>', 'color: #120F24">' + b + '</div>')

# ---- reesha ----
R('alt="شعار بودكاست ريشة"', 'alt="Reesha podcast logo"')
R('color: #F0AC15">ريشة</h2>', 'color: #F0AC15">Reesha <span lang="ar" style="font-size: .45em; color: #E3DBF2">ريشة</span></h2>')
R('>بعض القصص… أجمل لما نسمعها بصوت أصحابها.</p>', '>Some stories… are more beautiful in the voices of the people who lived them.</p>')
R('>«ريشة» مساحة للحوار، أقترب فيها من الإنسان خلف التجربة، وأستمع إلى حكايات وأفكار ومواقف تستحق أن تُروى.</p>', '>Reesha (Arabic for “feather”) is a space for conversation, where I get close to the person behind the experience and listen to stories, ideas and moments that deserve to be told. Episodes are in Arabic.</p>')
R('>شاهد على يوتيوب</a>', '>Watch on YouTube</a>')
R('alt="الحلقة {{epN}} من بودكاست ريشة: {{epTitle}}"', 'alt="Reesha podcast episode {{epN}}: {{epTitle}}"')
R('شاهد الحلقة <svg', 'Watch episode <svg')
R('>ماذا قال المستمعون؟</h3>', '>What listeners said</h3>')
L = [
 ('«حين يستقر الشغف في أعماق القلب، تتحالف الحواس والجوارح لتصنع من المستحيل معجزةً تُرى وتُحس. شكرًا للمتميزة والمبدعة أ. فاطمة البلوشي، صاحبة الحس الإبداعي وصانعة الأثر، وشكرًا على جهودها وحرصها على إنجاح هذا البودكاست المثري والمؤثر.»', '“When passion settles deep in the heart, every sense works together to turn the impossible into a miracle you can see and feel. Thank you to the outstanding and creative Ms Fatma AlBlooshi, a true creative spirit and maker of impact, for her effort and care in making this enriching, moving podcast a success.”'),
 ('«ما شاء الله، حوار شيق، وكلمات موزونة، ونقاط حساسة، وجهود واضحة. وفقكم الله… استمروا.»', '“Mashallah, an engaging conversation, carefully chosen words, sensitive points and clear effort. May God bless you… keep going.”'),
 ('«صدق يعطيكم العافية، اندمجت فيها لدرجة إني ما حسيت إلا وصلتوا الخاتمة. الموضوع جد نحتاج إن نعرفه ككتّاب، خاصة سالفة العقد اللي يتهاونون فيه بس لأنهم يبون ينشرون الكتاب.»', '“Truly, thank you. I was so absorbed that I didn’t notice until you reached the end. As writers we really need to know this, especially about the contract, which people take lightly just because they want their book published.”'),
 ('«تعلمتُ من بودكاست ريشة أن الإنسان فكرٌ، وبصمةٌ، وأثرٌ، وأن النية السليمة تبارك الجهد والعمل، وأن تقارب الأرواح يولّد اتحاد الأهداف، وأن النوافذ في الحياة كثيرة جدًا لكن الموفق يلهمه الله لانتقاء النوافذ المطلة على العلم والإلهام والأمل. شكرًا لك أ. فاطمة على جهودك ووجودك.»', '“From Reesha I learned that a person is a thought, a mark and an impact; that a sincere intention blesses effort and work; that kindred spirits create shared goals; and that life has countless windows, but God guides the fortunate to choose the ones that open onto knowledge, inspiration and hope. Thank you, Ms Fatma, for your effort and your presence.”'),
 ('«الحلقة ممتعة، والمحاورة ما شاء الله عليها مستمعة جيدة، خلتنا نركز ع القصص اللي ذكرها الضيف. ونترقب منج أختي فاطمة حلقات وضيوف مميزين.»', '“An enjoyable episode. Mashallah, the host is a great listener and kept us focused on the guest’s stories. We look forward to more special episodes and guests from you, sister Fatma.”'),
 ('«استمتعت والله بدون مجاملة، حلقة مثرية، وحبيت القصص اللي يسردها في طفولته وكيف انزرع فيه حب الكتابة والكتب. ما شاء الله فاطمة، اتوفقتي في اختيار ضيوفج، خليتي لحلقاتج معنى.»', '“I honestly enjoyed it, no flattery. A rich episode, and I loved the stories from his childhood and how his love of writing and books took root. Mashallah Fatma, you choose your guests so well. You’ve given your episodes real meaning.”'),
]
for a, b in L: R(a, b)
R('>من تعليقات المستمعين</figcaption>', '>From listeners’ comments</figcaption>', 6)

# ---- reels ----
R('>من إنستغرام</p>', '>From Instagram</p>')
R('>رسالة قصيرة… ممكن تغيّر طريقة تفكيرك</h2>', '>A short message… that might change the way you think</h2>')
for a, b in [('أحيانًا كل اللي نحتاجه إنه نشوف الحياة بعين ثانية', 'Sometimes all we need is to see life through different eyes'),
             ('لا تعط الناس سلطة تحديد قيمتك', 'Don’t give people the power to decide your worth'),
             ('الخير اللي تزرعه اليوم ما يضيع أجره عند رب العالمين', 'The good you plant today is never lost with God'),
             ('أحيانًا الخطوة تسبق وضوح الوجهة والرؤية', 'Sometimes the step comes before the destination is clear')]:
    R('alt="مقطع لفاطمة علي البلوشي على إنستغرام: ' + a + '"', 'alt="Instagram reel by Fatma Ali AlBlooshi (in Arabic): ' + b + '"')
R('تابعني على إنستغرام <span dir="ltr"', 'Follow me on Instagram <span dir="ltr"')

# ---- news ----
R('>في الإعلام</p>', '>In the media</p>')
R('>أحدث الأخبار</h2>', '>Latest news</h2>')
R('alt="فاطمة علي البلوشي مع إصداراتها، من لقاء صحيفة البيان"', 'alt="Fatma Ali AlBlooshi with her books, from her Al Bayan interview"')
R('border-radius: 999px">جديد</span><h3', 'border-radius: 999px">New</span><h3')
R('>فاطمة البلوشي: أتطلع إلى استكشاف مساحات أوسع في السرد والكتابة الأدبية</h3>', '>Fatma AlBlooshi: I look forward to exploring wider spaces in storytelling and literary writing</h3>')
R('>صحيفة البيان · 5 نوفمبر 2026</p>', '>Al Bayan newspaper · 5 November 2026 · in Arabic</p>')
R('>اقرأ اللقاء كاملًا →</span>', '>Read the full interview →</span>')
R('>حين يكتب الكاتب، لا يكتب عن الناس فقط، بل يكتب معهم، ومنهم، ولأجلهم.</p>', '>When a writer writes, they don’t only write about people; they write with them, from them, and for them.</p>')
R('>فاطمة علي البلوشي · يوم الكاتب الإماراتي</p>', '>Fatma Ali AlBlooshi · Emirati Writers’ Day</p>')
R('>كتّاب الإمارات.. صوت المجتمع وصنّاع الوعي والفكر</h3>', '>Emirati writers: the voice of society and makers of awareness and thought</h3>')
R('>صحيفة البيان · 26 مايو 2025</p>', '>Al Bayan newspaper · 26 May 2025 · in Arabic</p>')
R('>اقرأ التقرير كاملًا →</span>', '>Read the full report →</span>')

# ---- contact / footer ----
R('>لنصنع شيئًا معًا</h2>', '>Let’s create something together</h2>')
R('>جلسة، ورشة، شراكة محتوى، أو فكرة مختلفة. أخبروني عنها وأرد عليكم في أقرب وقت.</p>', '>A session, a workshop, a content partnership, or a different idea. Tell me about it and I’ll get back to you soon.</p>')
R('min-width: 92px">واتساب</span>', 'min-width: 92px">WhatsApp</span>')
R('min-width: 92px">البريد</span>', 'min-width: 92px">Email</span>')
R('min-width: 92px">انستقرام</span>', 'min-width: 92px">Instagram</span>')
R('min-width: 92px">ريشة</span>', 'min-width: 92px">Reesha</span>')
R('>قائمة الحلقات على يوتيوب</span>', '>Episode playlist on YouTube</span>')
R('font-weight: 700">البريد الإلكتروني<input', 'font-weight: 700">Email<input')
R('font-weight: 700">نوع الطلب<select', 'font-weight: 700">Request type<select')
R('<option>جلسة أو تحدث عام</option><option>ورشة</option><option>صناعة محتوى وشراكات</option><option>كتابة وتطوير أفكار</option><option>استضافة في بودكاست</option><option>أخرى</option>',
  '<option>Session or public speaking</option><option>Workshop</option><option>Content creation and partnerships</option><option>Writing and developing ideas</option><option>Podcast guest appearance</option><option>Other</option>')
R('grid-column: 1 / -1">فكرتكم<textarea', 'grid-column: 1 / -1">Your idea<textarea')
R('>أرسل الطلب</button>', '>Send request</button>')
R('>الكلمة كانت البداية، والأثر ما زال يكتب باقي الحكاية</div>', '>The word was the beginning; the impact is still writing the rest of the story.</div>')
R('© 2026 فاطمة علي البلوشي · Fatma Ali AlBlooshi', '© 2026 Fatma Ali AlBlooshi · فاطمة علي البلوشي')
R('aria-label="إجراءات سريعة"', 'aria-label="Quick actions"')

# ---- script data ----
R("name: 'الأسود'", "name: 'Black'"); R("name: 'الكحلي'", "name: 'Navy'"); R("name: 'السماوي'", "name: 'Sky blue'"); R("name: 'الأخضر'", "name: 'Green'")
R("const books = ['يكفي إن الله يدري', 'بشكل مفاجئ', 'حين يختارك القدر', 'لحظة وشعور', 'مشاعر قلم'];",
  "const books = ['يكفي إن الله يدري', 'بشكل مفاجئ', 'حين يختارك القدر', 'لحظة وشعور', 'مشاعر قلم'];\n    const enTitles = ['Yakfi Inn Allah Yadri', 'Bi Shakl Mufaji’', 'Heen Yakhtarak Al Qadar', 'Lahtha wa Shuoor', 'Masha’er Qalam'];")
R("const bk = books[Math.max(0, this.state.book)];", "const bk = books[Math.max(0, this.state.book)];\n    const bkEn = enTitles[Math.max(0, this.state.book)] + ' (' + bk + ')';")
R("const ords = ['الإصدار الخامس', 'الإصدار الرابع', 'الإصدار الثالث', 'الإصدار الثاني', 'الإصدار الأول'];", "const ords = ['Fifth book', 'Fourth book', 'Third book', 'Second book', 'First book'];")
EN_REV = {
 'مشاعر قلم': [
  'Light and gentle, and it flows so easily. I’ll keep it with me and reread it every now and then, because it made me feel that life is beautiful and simple, and that if things get hard one day, they will ease, God willing.',
  'Mashallah, what a lovely book, a collection of deep feelings. Honestly, I couldn’t put it down until I finished it.',
  'Light, gentle and never boring. I really enjoyed reading it; it felt as if you were describing my own feelings in some situations.',
  'A simple book with an unusual pull. I finished it the same day. The words are simple but carry deep meaning, and my favourite chapter was “My Father’s Picture”. I love the idea of a little whisper after each chapter.'],
 'لحظة وشعور': [
  'A light book you can finish in one sitting. Overall it radiates positivity and optimism and invites you to care for yourself and lift yourself up. The writing is smooth and beautiful. Some titles are clear, direct messages, and others feel like comfort for the soul, like “Forgive your heart with contentment” and “Be yourself”, my two favourites, and above them I loved “Their presence is a lesson and a beauty”.',
  'Thank you for the book and the creativity in it. I can see how the writing has grown since the previous book. Wishing you more progress and success, God willing.'],
 'بشكل مفاجئ': [
  'A wonderful book, light on the soul and inspiring. It expresses what is inside everyone who can’t put it into words. You’ve done brilliantly; keep going.',
  'Just the beginning… the sentences are beautiful and deep and touch the soul. Even the chapter titles on their own are profound.',
  'The words feel like a comforting pat on the soul, and in places they push you to reflect on yourself. I loved it. As always the book is smooth and light, in simple, direct language that reaches everyone.',
  'Words may fail to describe a book I enjoyed so much for the simplicity of its words, the depth of its expression and the way it reaches the heart. Bi Shakl Mufaji’ takes you into the real world people pass through in their lives. Thank you, Fatma, for all your books. We’re waiting for more.'],
 'يكفي إن الله يدري': [
  'Thank you for this wonderful book: light, soothing words that touch the heart and ease a tired soul. You are always creative in your writing. You know, this book should be in hospitals, for patients going through a hard time and for their families. I feel it would lighten things for them.',
  'This book should be in every home. Thank you to the pen that created it. We’re waiting for the next ones.',
  'The book is a comforting pat on the soul. It reminds you of simple truths we forget in hard and painful times. You might connect it to moments in your own life, and it invites you to lighten their weight on your soul, not to be hard on yourself, and not to give in to the pressure of life and the people around you, because in the end you are in the care and kindness of the Lord of the worlds, and it is enough to know that He knows what is hidden in your heart, your intentions and everything you have been through.'],
}
i = s.index('const realReviews = {'); j = s.index('};', i) + 2
import json
s = s[:i] + 'const realReviews = ' + json.dumps(EN_REV, ensure_ascii=False, indent=2).replace('\n', '\n    ') + ';' + s[j:]
R("return { title: t, ord: ords[i],", "return { title: enTitles[i], ar: t, ord: ords[i],")
R("alt: 'فاطمة علي البلوشي تحمل كتابها «' + t + '»، ' + ords[i]", "alt: 'Fatma Ali AlBlooshi holding her book ' + enTitles[i] + ' (' + t + '), ' + ords[i].toLowerCase()")
R("label: on ? 'إخفاء ▲' : 'إظهار ▼'", "label: on ? 'Hide ▲' : 'Show ▼'")
EV = [
 ("{ label: 'شغف يصنع رسالة وأثر يلهم حياة', sub: '(المنتدى الدولي للاتصال الحكومي 2025)', cap: '«شغف يصنع رسالة وأثر يلهم حياة» · حوارات شمس · المنتدى الدولي للاتصال الحكومي 2025',",
  "{ label: 'A Passion That Shapes a Message, an Impact That Inspires a Life', sub: '(International Government Communication Forum 2025)', cap: '“A Passion That Shapes a Message, an Impact That Inspires a Life” · Hiwarat Shams (حوارات شمس) · International Government Communication Forum 2025',"),
 ("{ label: 'قوة وسائل التواصل الاجتماعي وأدواته في نجاح وإدارة المشاريع - قمة العرب للطيران', cap: '«قوة وسائل التواصل الاجتماعي وأدواته في نجاح وإدارة المشاريع» · قمة العرب للطيران · رأس الخيمة 2024',",
  "{ label: 'The Power of Social Media in Project Success and Management - Arab Aviation Summit', cap: '“The Power of Social Media and Its Tools in Project Success and Management” · Arab Aviation Summit · Ras Al Khaimah 2024',"),
 ("{ label: 'Gitex: Expand North Star', cap: 'Gitex: Expand North Star · دبي',", "{ label: 'GITEX: Expand North Star', cap: 'GITEX: Expand North Star · Dubai',"),
 ("{ label: 'كيف تصبح صانع محتوى (للأطفال)', cap: 'ورشة «كيف تصبح صانع محتوى» للأطفال · جمعية محمد بن خالد آل نهيان لأجيال المستقبل 2024',",
  "{ label: 'How to Become a Content Creator (for children)', cap: '“How to Become a Content Creator” workshop for children · Mohammed bin Khalid Al Nahyan Generations of the Future Association, 2024',"),
 ("{ label: 'الفعالية الشبابية: مصعد التحفيز بالتعاون مع معهد SMT', cap: 'الفعالية الشبابية «مصعد التحفيز» · بالتعاون مع معهد SMT للتدريب',",
  "{ label: 'Youth event: Mas’ad Al Tahfeez (مصعد التحفيز) with SMT Institute', cap: 'Youth event Mas’ad Al Tahfeez (مصعد التحفيز) · in partnership with SMT Training Institute',"),
]
for a, b in EV: R(a, b)
R("alt: 'فاطمة علي البلوشي في فعالية «' + evCur.label + '» (صورة ' + (k + 1) + ')'", "alt: 'Fatma Ali AlBlooshi at ' + evCur.label + ' (photo ' + (k + 1) + ')'")
R("'[رأي قارئ عن ' + bk + ']'", "'[Reader review]'")
R("? 'من رسائل القرّاء' : '[اسم القارئ ' + n + ']'", "? 'From readers’ messages' : '[Reader name]'")
R("revBook: bk,", "revBook: bkEn,")
EP = [
 ("title: 'أثر الكلمة ما بين الكاتب والجمهور', guest: 'مع الكاتبة فايقة العلي'", "title: 'The impact of words between writer and audience', guest: 'With writer Faiqa Al Ali'"),
 ("title: 'وراء الغلاف', guest: 'مع الكاتب والناشر عبدالعزيز محمد'", "title: 'Behind the cover', guest: 'With writer and publisher Abdulaziz Mohammed'"),
 ("title: 'بين القانون والكتابة… ثقة ومسؤولية', guest: 'مع الكاتبة والمحامية عائشة الظاهري'", "title: 'Between law and writing… trust and responsibility', guest: 'With writer and lawyer Aisha Al Dhaheri'"),
 ("title: 'بوصلة الكوتش: أخلاقيات ومهارة وأثر', guest: 'مع الكوتش عبير المطروشي'", "title: 'The coach’s compass: ethics, skill and impact', guest: 'With coach Abeer Al Matrooshi'"),
 ("title: 'من الكلمة إلى الوطن… كيف يصنع الشاب أثره؟', guest: 'مع الكاتب سعود الشيباني'", "title: 'From the word to the nation… how do young people make their mark?', guest: 'With writer Saud Al Shaibani'"),
 ("title: 'من الحنين… إلى الكلمة والأثر', guest: 'مع الكاتبة رباب الطاهري'", "title: 'From nostalgia… to the word and its impact', guest: 'With writer Rabab Al Taheri'"),
 ("title: 'من غرس القيم إلى صناعة الأثر', guest: 'مع الكاتب وليد المرزوقي · ختام الموسم الأول'", "title: 'From planting values to making an impact', guest: 'With writer Waleed Al Marzooqi · Season 1 finale'"),
]
for a, b in EP: R(a, b)

# book caption: add Arabic title under the English one
R('{{k.title}} <span style="display: {{k.newShow}};', '{{k.title}} <span lang="ar" style="display: block; font-size: 15px; font-weight: 500; color: #5A5170">{{k.ar}}</span><span style="display: {{k.newShow}};')

# isolate Arabic inside parentheses so it doesn't scramble the English line
s = re.sub(r'\(([\u0600-\u06FF][\u0600-\u06FF ]*)\)', lambda m: '(\u2068' + m.group(1) + '\u2069)', s)
s = s.replace("' (' + bk + ')'", "' (\u2068' + bk + '\u2069)'").replace("' (' + t + '), '", "' (\u2068' + t + '\u2069), '")
open(dst, 'w', encoding='utf-8').write(s)
# report leftover Arabic outside comments
body = re.sub(r'<!--.*?-->', '', s, flags=re.S)
left = [l.strip()[:120] for l in body.split('\n') if re.search('[\u0600-\u06FF]', l)]
print('MISSING:', miss)
print('ARABIC LINES:', len(left))
for l in left: print('  ', l)
