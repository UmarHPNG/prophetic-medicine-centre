from content.topics import B

def F(name, label, type="text", required=True, full=False, options=None, dir=None, hint=None):
    return dict(name=name, label=B(*label), type=type, required=required, full=full, options=[B(*o) for o in (options or [])], dir=dir, hint=B(*hint) if hint else None)

CATEGORY_INTRO = {
    "honey": B("Raw and single-origin honeys, each with moisture, HMF and pollen results on its certificate.", "أعسال خام ووحيدة المصدر، لكلٍّ منها نتائج الرطوبة وHMF وحبوب اللقاح في شهادته."),
    "black-seed": B("Whole seed and culinary oil, sold as foods. Capsules appear only once registered.", "البذور الكاملة والزيت الغذائي تُباع أغذيةً، ولا تُعرض الكبسولات إلا بعد تسجيلها."),
    "dates": B("Madinah dates and dried fruits, graded and dated by harvest.", "تمور المدينة والفواكه المجففة، مصنّفة ومؤرّخة بموسم الحصاد."),
    "olive": B("Extra-virgin olive oil and table olives with acidity and harvest details.", "زيت الزيتون البكر الممتاز وزيتون المائدة مع بيانات الحموضة والحصاد."),
    "foods": B("Barley, talbinah mixes and other traditional staples.", "الشعير وخلطات التلبينة وغيرها من الأطعمة التقليدية."),
    "care": B("Olive oil soap and simple personal care, free from medical claims.", "صابون زيت الزيتون ومنتجات عناية بسيطة، دون ادعاءات طبية."),
    "supplements": B("Only products registered with the Saudi Food and Drug Authority appear here.", "لا تظهر هنا إلا المنتجات المسجلة لدى الهيئة العامة للغذاء والدواء."),
    "books": B("Our guide book and courses on reading the sources and the evidence.", "دليلنا وكتبنا ودوراتنا في قراءة المصادر والأدلة."),
    "gifts": B("Gift boxes for Eid, Ramadan and returning pilgrims.", "علب هدايا للعيد ورمضان والعائدين من الحج."),
}

FORMS = {
    "track": dict(
        title=B("Track your order", "تتبّع طلبك"),
        desc=B("Enter your order number and the email you used at checkout. We’ll show the latest status and email you a copy.", "أدخل رقم طلبك والبريد الإلكتروني الذي استخدمته عند الدفع، وسنعرض آخر حالة ونرسل نسخة إلى بريدك."),
        kind="track", ok=B("Thanks. We’ve emailed the latest status to the address on your order.", "شكرًا. أرسلنا آخر حالة لطلبك إلى البريد المسجّل فيه."), submit=B("Check status", "تحقق من الحالة"),
        fields=[F("order", ("Order number", "رقم الطلب"), dir="ltr", hint=("Starts with PMC-, from your confirmation email", "يبدأ بـ PMC- ويوجد في رسالة التأكيد")),
                F("email", ("Email", "البريد الإلكتروني"), "email", dir="ltr")],
        aside=[(B("Delivery times", "مدة التوصيل"), B("Within Saudi Arabia, usually 2–5 working days. Times for other countries are shown at checkout.", "داخل المملكة غالبًا 2–5 أيام عمل، وتظهر مدد الدول الأخرى عند الدفع.")),
               (B("Signed-in customers", "العملاء المسجّلون"), B("Your orders and invoices are in your account.", "طلباتك وفواتيرك في حسابك."))],
        links=[(B("Your account", "حسابك"), "account/index.html#orders"), (B("Returns and refunds", "الإرجاع والاسترداد"), "support/refunds.html")]),
    "report": dict(
        title=B("Report a problem with a product", "الإبلاغ عن مشكلة في منتج"),
        desc=B("Tell us about a side effect, a reaction, contamination or a labelling error. We investigate every report and check the batch.", "أخبرنا عن عرض جانبي أو تحسّس أو تلوث أو خطأ في الملصق. نحقق في كل بلاغ ونفحص التشغيلة."),
        kind="report", ok=B("Thank you. Your report has a reference in your email, and our quality team will contact you within one working day.", "شكرًا لك. وصلك رقم مرجعي على بريدك، وسيتواصل معك فريق الجودة خلال يوم عمل."), submit=B("Send report", "أرسل البلاغ"),
        fields=[F("product", ("Product", "المنتج"), "product"),
                F("batch", ("Batch number", "رقم التشغيلة"), dir="ltr", required=False, hint=("Printed near the expiry date", "مطبوع بجوار تاريخ الانتهاء")),
                F("type", ("What kind of problem?", "ما نوع المشكلة؟"), "select", options=[("Side effect or reaction", "عرض جانبي أو تحسّس"), ("Something in the product", "شيء غريب في المنتج"), ("Taste, smell or colour", "الطعم أو الرائحة أو اللون"), ("Label or packaging", "الملصق أو العبوة"), ("Other", "أخرى")]),
                F("doctor", ("Did you need medical care?", "هل احتجت إلى رعاية طبية؟"), "select", options=[("No", "لا"), ("Yes, a doctor or pharmacist", "نعم، طبيب أو صيدلي"), ("Yes, hospital", "نعم، مستشفى")]),
                F("what", ("What happened?", "ماذا حدث؟"), "textarea", full=True),
                F("name", ("Your name", "اسمك")), F("email", ("Email", "البريد الإلكتروني"), "email", dir="ltr"),
                F("keep", ("Please keep the product and packaging. We may ask you to return it for testing.", "يُرجى الاحتفاظ بالمنتج وعبوته، فقد نطلب إعادته للفحص."), "note", required=False, full=True)],
        aside=[(B("Feeling unwell now?", "تشعر بتوعّك الآن؟"), B("Stop using the product. For a severe reaction such as swelling or breathing difficulty, call 997.", "أوقف استخدام المنتج، وعند تحسّس شديد كالتورّم أو صعوبة التنفس اتصل بـ 997.")),
               (B("Report to the regulator", "أبلغ الجهة الرقابية"), B("You can also report directly to the Saudi Food and Drug Authority. We report serious events to them ourselves.", "يمكنك أيضًا الإبلاغ مباشرةً للهيئة العامة للغذاء والدواء، ونحن نبلغها بالحوادث الجسيمة بأنفسنا."))],
        links=[(B("Saudi Food and Drug Authority", "الهيئة العامة للغذاء والدواء"), "https://www.sfda.gov.sa/"), (B("Product recalls", "سحب المنتجات"), "support/recalls.html")]),
    "visit": dict(
        title=B("Book a store visit", "احجز زيارة للمتجر"),
        desc=B("Come in to shop, collect an order, or ask our pharmacist about a product. This is a shop visit, not a medical appointment.", "زُرنا للتسوق أو لاستلام طلب أو لسؤال الصيدلي عن منتج. هذه زيارة للمتجر وليست موعدًا طبيًا."),
        kind="visit", ok=B("Thanks. We’ll text you to confirm your visit.", "شكرًا. سنرسل لك رسالة نصية لتأكيد الزيارة."), submit=B("Request visit", "اطلب الزيارة"),
        fields=[F("purpose", ("Reason for visit", "سبب الزيارة"), "select", options=[("Browse and buy", "التصفح والشراء"), ("Collect an online order", "استلام طلب إلكتروني"), ("Product advice from our pharmacist", "استشارة الصيدلي عن منتج"), ("Gift boxes for a group", "علب هدايا لمجموعة")]),
                F("date", ("Preferred date", "التاريخ المفضّل"), "date", dir="ltr"),
                F("slot", ("Time of day", "وقت اليوم"), "select", options=[("Morning", "صباحًا"), ("Afternoon", "ظهرًا"), ("Evening", "مساءً")]),
                F("people", ("Number of people", "عدد الأشخاص"), "number", dir="ltr"),
                F("name", ("Your name", "اسمك")), F("phone", ("Mobile number", "رقم الجوال"), "tel", dir="ltr"),
                F("access", ("Accessibility needs", "احتياجات الوصول"), "textarea", required=False, full=True, hint=("Wheelchair access, a quiet time, a female staff member", "كرسي متحرك، وقت هادئ، موظفة"))],
        aside=[(B("Need a clinician?", "تحتاج طبيبًا؟"), B("Medical appointments are booked separately and include intake and consent.", "تُحجز المواعيد الطبية منفصلةً وتشمل استمارة البيانات والموافقة.")),
               (B("Opening", "الافتتاح"), B("We confirm your visit by text once the Centre’s opening date and hours are approved.", "نؤكد زيارتك برسالة نصية فور اعتماد موعد افتتاح المركز وساعات عمله."))],
        links=[(B("Book a medical appointment", "احجز موعدًا طبيًا"), "appointments/book.html"), (B("Visit our centre", "زُر مركزنا"), "visit/index.html")]),
    "events": dict(
        title=B("Register your interest", "سجّل اهتمامك"), desc=None, kind="event", ok=B("Thanks. We’ll email you when the date and joining details are confirmed.", "شكرًا. سنراسلك عند تأكيد الموعد وتفاصيل الانضمام."), submit=B("Register interest", "سجّل اهتمامك"),
        fields=[F("event", ("Event", "الفعالية"), "event"), F("name", ("Your name", "اسمك")), F("email", ("Email", "البريد الإلكتروني"), "email", dir="ltr"),
                F("lang", ("Language", "اللغة"), "select", options=[("English", "الإنجليزية"), ("Arabic", "العربية")])],
        aside=[], links=[]),
}

HELP_TOPICS = [
    ("track", B("Track an order", "تتبّع طلبًا"), B("See where your parcel is.", "اعرف أين وصلت شحنتك."), "support/track-order.html"),
    ("refund", B("Returns and refunds", "الإرجاع والاسترداد"), B("14 days on unopened items; faulty items any time.", "14 يومًا للمنتجات غير المفتوحة، والمعيبة في أي وقت."), "support/refunds.html"),
    ("report", B("Report a product problem", "الإبلاغ عن مشكلة في منتج"), B("Side effects, contamination or labelling errors.", "الأعراض الجانبية أو التلوث أو أخطاء الملصقات."), "support/report-product.html"),
    ("recall", B("Product recalls", "سحب المنتجات"), B("Check whether a batch has been recalled.", "تحقق إن كانت تشغيلة ما قد سُحبت."), "support/recalls.html"),
    ("appt", B("Change an appointment", "تعديل موعد"), B("Reschedule or cancel in your patient portal.", "أعد الجدولة أو ألغِ من بوابة المريض."), "appointments/portal.html"),
    ("complaint", B("Make a complaint", "تقديم شكوى"), B("We acknowledge within two working days.", "نؤكد الاستلام خلال يومي عمل."), "support/complaints.html"),
    ("faq", B("FAQs", "الأسئلة الشائعة"), B("Delivery, payments, consultations and more.", "التوصيل والدفع والاستشارات وغيرها."), "support/faq.html"),
    ("contact", B("Contact us", "تواصل معنا"), B("Send a message to our team.", "أرسل رسالة إلى فريقنا."), "support/contact.html"),
]

PRAC_QUAL = {
    "p1": B("Medical degree with a recognised family medicine specialty. Saudi Commission for Health Specialties (SCFHS) licence verified before bookings open.", "شهادة الطب مع تخصص معتمد في طب الأسرة، ويُتحقق من ترخيص الهيئة السعودية للتخصصات الصحية قبل فتح الحجوزات."),
    "p2": B("Degree in clinical nutrition or dietetics, registered with SCFHS as a clinical dietitian.", "شهادة في التغذية العلاجية، ومسجّل لدى الهيئة السعودية للتخصصات الصحية أخصائيَّ تغذية."),
    "p3": B("Pharmacy degree (PharmD or equivalent) with clinical pharmacy experience, licensed by SCFHS.", "شهادة الصيدلة (دكتور صيدلي أو ما يعادلها) مع خبرة في الصيدلة السريرية، ومرخّص من الهيئة السعودية للتخصصات الصحية."),
    "p4": B("Licensed physician with documented cupping training, working under the Ministry of Health rules for hijama centres.", "طبيب مرخّص بتدريب موثّق في الحجامة، يعمل وفق ضوابط وزارة الصحة لمراكز الحجامة."),
}
