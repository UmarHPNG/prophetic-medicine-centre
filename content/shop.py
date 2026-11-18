"""Shop catalogue (spec §5 Product page, §11).

PREVIEW DATA. Prices, stock, batches and suppliers are samples so that cart,
tax and checkout logic can be tested end to end. Replace with the approved
supplier catalogue before launch (spec §26).
"""
from .topics import B

REGIONS = [
    dict(code="SA", name=B("Saudi Arabia", "المملكة العربية السعودية"), ship=25),
    dict(code="GCC", name=B("Other GCC countries", "دول الخليج الأخرى"), ship=60),
    dict(code="UK", name=B("United Kingdom", "المملكة المتحدة"), ship=120),
    dict(code="NG", name=B("Nigeria", "نيجيريا"), ship=140),
]
VAT = 0.15  # Saudi VAT, to be confirmed for each selling entity

CATEGORIES = [
    dict(slug="honey", name=B("Honey and bee products", "العسل ومنتجات النحل"), icon="honey"),
    dict(slug="black-seed", name=B("Black seed products", "منتجات الحبة السوداء"), icon="seed"),
    dict(slug="dates", name=B("Dates and fruits", "التمور والفواكه"), icon="dates"),
    dict(slug="olive", name=B("Olive products", "منتجات الزيتون"), icon="olive"),
    dict(slug="foods", name=B("Traditional foods", "الأطعمة التقليدية"), icon="barley"),
    dict(slug="care", name=B("Personal care", "العناية الشخصية"), icon="soap"),
    dict(slug="supplements", name=B("Approved supplements", "المكمّلات المعتمدة"), icon="capsule"),
    dict(slug="books", name=B("Books and courses", "الكتب والدورات"), icon="book"),
    dict(slug="gifts", name=B("Gifts", "الهدايا"), icon="gift"),
]

ALL = ["SA", "GCC", "UK", "NG"]

def P(slug, cat, name, size, price, icon, topic=None, cls=B("Food", "غذاء"), stock=40, ship=ALL, status="available",
      origin=B("Shown on the label", "مدوّن على العبوة"), ingredients=None, allergens=B("None known", "لا يوجد معروف"),
      storage=B("Store in a cool, dry place away from sunlight.", "يُحفظ في مكان بارد وجاف بعيدًا عن الشمس."),
      precautions=None, desc=None, coa=True):
    return dict(slug=slug, cat=cat, name=name, size=size, price=price, icon=icon, topic=topic, cls=cls, stock=stock,
                ship=ship, status=status, origin=origin, ingredients=ingredients or name, allergens=allergens,
                storage=storage, precautions=precautions or [], desc=desc or B("", ""), coa=coa,
                sku="PMC-" + slug.upper().replace("-", "")[:10], batch="[Batch]", expiry="[Expiry date]",
                supplier=B("Vetted supplier, audited by the Centre", "مورّد معتمد يدقّقه المركز"))

PRODUCTS = [
    P("sidr-honey", "honey", B("Sidr honey", "عسل السدر"), "500 g", 185, "honey", "honey", origin=B("Saudi Arabia", "المملكة العربية السعودية"),
      desc=B("Thick, dark honey from bees foraging on sidr trees. Tested for moisture, HMF and pollen.", "عسل كثيف داكن من نحلٍ يرعى أشجار السدر، مفحوص للرطوبة و HMF وحبوب اللقاح."),
      precautions=[B("Not for babies under 12 months.", "لا يُعطى للرضّع دون 12 شهرًا.")], allergens=B("Bee products", "منتجات النحل")),
    P("wildflower-honey", "honey", B("Wildflower honey", "عسل الزهور البرية"), "1 kg", 120, "honey", "honey",
      desc=B("A lighter everyday honey from mixed wildflowers.", "عسل يومي أفتح لونًا من زهور برية متنوعة."),
      precautions=[B("Not for babies under 12 months.", "لا يُعطى للرضّع دون 12 شهرًا.")], allergens=B("Bee products", "منتجات النحل")),
    P("honeycomb", "honey", B("Raw honeycomb", "شمع العسل الخام"), "400 g", 150, "honey", "honey", ship=["SA"], stock=6,
      desc=B("Honey in its natural wax comb. Fragile, so we ship it within Saudi Arabia only.", "عسل في شمعه الطبيعي، وهو هشّ لذا نشحنه داخل المملكة فقط."),
      precautions=[B("Not for babies under 12 months.", "لا يُعطى للرضّع دون 12 شهرًا.")], allergens=B("Bee products", "منتجات النحل")),
    P("black-seed-whole", "black-seed", B("Whole black seed", "حبة سوداء كاملة"), "250 g", 35, "seed", "black-seed",
      desc=B("Cleaned whole Nigella sativa seed for cooking and baking.", "بذور حبة البركة الكاملة المنظّفة للطهي والخَبز.")),
    P("black-seed-oil", "black-seed", B("Black seed culinary oil", "زيت الحبة السوداء للطهي"), "100 ml", 65, "oil", "black-seed",
      desc=B("Cold-pressed oil for use in food. Sold as a food, not a medicine.", "زيت معصور على البارد للاستخدام في الطعام، يُباع غذاءً لا دواءً."),
      precautions=[B("Ask a clinician before regular use if you are pregnant or take blood thinners or diabetes medicines.", "استشر الطبيب قبل الاستخدام المنتظم إن كنتِ حاملًا أو تتناول مميّعات الدم أو أدوية السكري.")]),
    P("black-seed-capsules", "supplements", B("Black seed oil capsules", "كبسولات زيت الحبة السوداء"), "60 capsules", 89, "capsule", "black-seed",
      cls=B("Supplement", "مكمّل غذائي"), status="pending", stock=0, coa=False,
      desc=B("Coming soon. We launch supplements only after our pharmacist and the regulator have approved the classification, label and wording.", "قريبًا. لا نطرح المكمّلات إلا بعد اعتماد الصيدلي والجهة التنظيمية لتصنيفها ونشرتها وصياغتها.")),
    P("ajwa-dates", "dates", B("Ajwa dates", "تمر العجوة"), "1 kg", 140, "dates", "dates", origin=B("Madinah, Saudi Arabia", "المدينة المنورة، المملكة العربية السعودية"),
      desc=B("Soft, dark Ajwa dates from Madinah farms.", "تمر عجوة طريّ داكن من مزارع المدينة المنورة.")),
    P("sukkari-dates", "dates", B("Sukkari dates", "تمر السكري"), "1 kg", 75, "dates", "dates", origin=B("Qassim, Saudi Arabia", "القصيم، المملكة العربية السعودية"),
      desc=B("Sweet, golden dates with a soft bite.", "تمر ذهبي حلو طريّ القوام.")),
    P("dried-figs", "dates", B("Dried figs", "تين مجفف"), "500 g", 55, "fig", "figs",
      desc=B("Naturally dried whole figs.", "تين كامل مجفف طبيعيًا.")),
    P("olive-oil-evoo", "olive", B("Extra virgin olive oil", "زيت زيتون بكر ممتاز"), "750 ml", 79, "oil", "olive-oil",
      desc=B("First cold-pressed, with acidity under 0.8%.", "معصور على البارد أول عصرة، بحموضة أقل من 0.8%.")),
    P("table-olives", "olive", B("Green table olives", "زيتون مائدة أخضر"), "500 g", 32, "olive", "olive-oil",
      desc=B("Brined green olives.", "زيتون أخضر مخلل."), storage=B("Refrigerate after opening.", "يُحفظ في الثلاجة بعد الفتح.")),
    P("talbinah-mix", "foods", B("Talbinah barley mix", "خلطة التلبينة بالشعير"), "400 g", 42, "barley", "talbinah",
      desc=B("Finely ground whole barley with a printed preparation guide.", "شعير كامل مطحون ناعمًا مع دليل تحضير مطبوع."),
      allergens=B("Gluten (barley)", "الغلوتين (الشعير)")),
    P("barley-flour", "foods", B("Whole barley flour", "دقيق الشعير الكامل"), "1 kg", 28, "barley", "talbinah", allergens=B("Gluten (barley)", "الغلوتين (الشعير)"),
      desc=B("Stone-ground whole barley flour for bread and porridge.", "دقيق شعير كامل مطحون بالحجر للخبز والحساء.")),
    P("olive-soap", "care", B("Olive oil soap", "صابون زيت الزيتون"), "2 × 125 g", 30, "soap", "olive-oil", cls=B("Cosmetic", "مستحضر تجميل"), coa=False,
      desc=B("Plain soap made with olive oil. For washing only.", "صابون بسيط مصنوع بزيت الزيتون، للغسل فقط.")),
    P("guide-book", "books", B("Prophetic medicine: a reader’s guide", "الطب النبوي: دليل القارئ"), "Book", 60, "book", None, cls=B("Book", "كتاب"), coa=False,
      desc=B("Our editorial team’s introduction to sources, history and evidence.", "مقدمة فريقنا التحريري في المصادر والتاريخ والأدلة.")),
    P("gift-box", "gifts", B("Sunnah foods gift box", "صندوق هدايا أطعمة السنة"), "Box", 260, "gift", None, ship=["SA", "GCC"],
      desc=B("Sidr honey, Ajwa dates, whole black seed and olive oil in a keepsake box.", "عسل السدر وتمر العجوة والحبة السوداء الكاملة وزيت الزيتون في صندوق تذكاري."),
      allergens=B("Bee products", "منتجات النحل")),
    P("zamzam", "foods", B("Zamzam water", "ماء زمزم"), "5 L", 0, "water", "zamzam", status="restricted", stock=0, ship=[], coa=False,
      desc=B("Not sold online. Distribution is controlled by the Saudi authorities and we will only sell it if legally authorised.", "لا يُباع عبر الإنترنت؛ فتوزيعه تحت رقابة الجهات السعودية، ولن نبيعه إلا بترخيص قانوني.")),
]
PRODUCT_BY_SLUG = {p["slug"]: p for p in PRODUCTS}
