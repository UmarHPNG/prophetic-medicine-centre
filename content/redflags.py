from content.topics import B
# Red flags and referral guidance. Emergency numbers: 997 (Saudi Red Crescent), 911 (Saudi unified line), 999 UK, 112 EU.
RED_FLAGS = [
    dict(h=B("Call an ambulance now", "اطلب الإسعاف فورًا"), tone="danger", items=[
        B("Chest pain or pressure, especially spreading to the arm, jaw or back, or with sweating", "ألم أو ضغط في الصدر، خصوصًا إن امتد إلى الذراع أو الفك أو الظهر أو صاحبه تعرّق"),
        B("Signs of stroke: face drooping, arm weakness, slurred speech. Note the time they started", "علامات السكتة: ميلان الوجه، ضعف الذراع، تلعثم الكلام. سجّل وقت بدايتها"),
        B("Severe difficulty breathing, or blue or grey lips", "صعوبة شديدة في التنفس أو ازرقاق الشفتين أو شحوبهما"),
        B("Severe allergic reaction: swelling of the lips or tongue, wheeze, or collapse", "حساسية شديدة: تورّم الشفتين أو اللسان أو صفير أو انهيار"),
        B("Heavy bleeding that will not stop", "نزيف غزير لا يتوقف"),
        B("Fitting, unresponsiveness or sudden confusion", "تشنّج أو فقدان الاستجابة أو تشوّش مفاجئ"),
        B("Hot, dry skin with confusion in the heat (heatstroke)", "جلد حار جاف مع تشوّش في الحر (ضربة الشمس)"),
        B("Thoughts of ending your life, or having harmed yourself", "أفكار إنهاء الحياة أو إيذاء النفس"),
    ]),
    dict(h=B("See a doctor today", "راجع طبيبًا اليوم"), tone="warn", items=[
        B("A baby under 3 months with a temperature of 38°C or more", "رضيع دون 3 أشهر حرارته 38° أو أكثر"),
        B("Sudden, severe headache unlike any before, or headache with stiff neck and rash", "صداع مفاجئ شديد لم يسبق له مثيل، أو صداع مع تيبّس الرقبة وطفح"),
        B("Vomiting blood, or black, tarry stools", "تقيؤ دم أو براز أسود قطراني"),
        B("Signs of dehydration: very little urine, dizziness on standing, a dry mouth in a child", "علامات الجفاف: قلة البول الشديدة، الدوخة عند الوقوف، جفاف الفم عند الطفل"),
        B("Bleeding or severe pain in pregnancy, or reduced baby movements", "نزيف أو ألم شديد أثناء الحمل، أو قلة حركة الجنين"),
        B("A red, hot, spreading area of skin with fever, including after hijama", "منطقة جلد حمراء ساخنة تتسع مع حمّى، ومن ذلك ما بعد الحجامة"),
        B("Yellow skin or eyes after taking a herbal product", "اصفرار الجلد أو العينين بعد تناول منتج عشبي"),
    ]),
    dict(h=B("Book a routine appointment", "احجز موعدًا اعتياديًا"), tone="info", items=[
        B("Unexplained weight loss", "فقدان وزن غير مبرر"),
        B("A cough lasting more than three weeks", "سعال يستمر أكثر من ثلاثة أسابيع"),
        B("A change in bowel habit lasting more than three weeks", "تغيّر في عادات الإخراج يستمر أكثر من ثلاثة أسابيع"),
        B("A lump that is new or growing", "كتلة جديدة أو آخذة في الكبر"),
        B("Low mood or worry most days for two weeks or more", "حزن أو قلق معظم الأيام لأسبوعين أو أكثر"),
    ]),
]
