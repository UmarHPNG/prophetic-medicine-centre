#!/usr/bin/env python3
"""Static site generator for Prophetic Medicine Centre.

    python3 build.py            -> writes ./out (en/, ar/, assets/, index.html, sitemap.xml)

Every page is rendered once per language from the same template and content,
so English and Arabic can never drift apart structurally. URLs are relative so
the site works from any host or sub-folder; set SITE_URL for absolute
canonical/hreflang links once the domain is confirmed (spec §26).
"""
import json
import os
import posixpath
import re
import shutil

from jinja2 import Environment, FileSystemLoader, pass_context, select_autoescape

from content.topics import TOPICS, TOPIC_BY_SLUG, GRADE_LABEL, B
from content.redflags import RED_FLAGS
from content.recipes import RECIPES
from content.extra import FORMS, CATEGORY_INTRO, HELP_TOPICS, PRAC_QUAL
ARTICLE_PHOTO = {"black-seed-research": "topic-black-seed", "honey-certificate": "p-wildflower-honey", "hijama-who-should-not": "topic-hijama", "hajj-heat": "hajj",
                 "honey-for-coughs": "topic-honey", "talbinah-grief": "topic-talbinah", "dates-and-diabetes": "p-ajwa-dates", "olive-oil-heart": "topic-olive-oil",
                 "qust-safety": "herbs-mortar", "senna-safely": "topic-senna", "zamzam-facts": "topic-zamzam", "research-update-nov-2026": "research"}
from content.studies import STUDIES, STUDY_BY_SLUG, LEVELS
from content.library import ENTRIES, ENTRY_BY_SLUG
from content.shop import PRODUCTS, PRODUCT_BY_SLUG, CATEGORIES, REGIONS, VAT
from content.care import (SERVICES, SERVICE_BY_SLUG, CONSULT_CATS, PRACTITIONERS, COUNTRIES,
                          CONDITIONS, CONDITION_BY_SLUG, CANCEL)
from content.pages import (PROSE, LEGAL_KEYS, ARTICLES, ARTICLE_BY_SLUG, SERIES, FAQS, VIDEOS, COURSES, EVENTS)
from content.ui import T, ui
from content.photos import ALT, SECTION_PHOTO
from PIL import Image as _Img

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "out")
SITE_URL = "https://prophetic-medicine-centre.vercel.app"  # change to the client domain when it is connected
LANGS = ("en", "ar")

env = Environment(loader=FileSystemLoader(os.path.join(ROOT, "templates")),
                  autoescape=select_autoescape(["html"]), trim_blocks=True, lstrip_blocks=True)

# ------------------------------------------------------------------ helpers
@pass_context
def f_tr(ctx, v):
    if isinstance(v, dict) and "en" in v:
        return v[ctx["lang"]]
    return v if v is not None else ""

@pass_context
def g_t(ctx, key, **kw):
    s = ui(key, ctx["lang"])
    for k, val in kw.items():
        s = s.replace("{" + k + "}", str(val))
    return s

@pass_context
def g_u(ctx, target):
    """Relative URL from the current page to another page in the same language."""
    anchor = ""
    if "#" in target:
        target, anchor = target.split("#", 1)
        anchor = "#" + anchor
    if not target:
        return anchor
    cur_dir = posixpath.dirname(ctx["lang"] + "/" + ctx["cur"])
    rel = posixpath.relpath(ctx["lang"] + "/" + target, cur_dir or ".")
    return rel + anchor

@pass_context
def g_alt(ctx):
    other = "ar" if ctx["lang"] == "en" else "en"
    cur_dir = posixpath.dirname(ctx["lang"] + "/" + ctx["cur"])
    return posixpath.relpath(other + "/" + ctx["cur"], cur_dir)

@pass_context
def g_asset(ctx, name):
    cur_dir = posixpath.dirname(ctx["lang"] + "/" + ctx["cur"])
    return posixpath.relpath("assets/" + name, cur_dir)

@pass_context
def f_money(ctx, n):
    s = f"{n:,.2f}"
    return f"{s} SAR" if ctx["lang"] == "en" else f"{s} ر.س"

SIZE_AR = [("capsules", "كبسولة"), ("kg", "كغ"), ("ml", "مل"), ("Book", "كتاب"), ("Box", "صندوق"), (" g", " غ"), (" L", " لتر")]

@pass_context
def f_size(ctx, s):
    if ctx["lang"] == "ar":
        for a, b in SIZE_AR:
            s = s.replace(a, b)
    return s

def f_slug_letter(s):
    return s[:1].upper()

IMG_DIR = os.path.join(ROOT, "static/img")
PHOTO_DIM = {f[:-4]: _Img.open(os.path.join(IMG_DIR, f)).size for f in os.listdir(IMG_DIR) if f.endswith(".jpg")}
env.filters.update(tr=f_tr, money=f_money, size=f_size)
env.globals.update(PHOTO_DIM=PHOTO_DIM, ALT=ALT, SECTION_PHOTO=SECTION_PHOTO,
                   ARTICLE_PHOTO=ARTICLE_PHOTO)
env.globals.update(t=g_t, u=g_u, alt=g_alt, asset=g_asset, GRADE=GRADE_LABEL, TOPICS=TOPICS, TOPIC=TOPIC_BY_SLUG, TOPIC_BY_SLUG=TOPIC_BY_SLUG, STUDIES=STUDIES, LEVELS=LEVELS, RED_FLAGS=RED_FLAGS, RECIPES=RECIPES, FAQS=FAQS, VIDEOS=VIDEOS, COURSES=COURSES, EVENTS=EVENTS, CATEGORY_INTRO=CATEGORY_INTRO, HELP_TOPICS=HELP_TOPICS, PRAC_QUAL=PRAC_QUAL,
                   ENTRY=ENTRY_BY_SLUG, PRODUCT=PRODUCT_BY_SLUG, PRODUCTS=PRODUCTS, CATEGORIES=CATEGORIES, REGIONS=REGIONS,
                   SERVICES=SERVICES, CONSULT_CATS=CONSULT_CATS, PRACTITIONERS=PRACTITIONERS, COUNTRIES=COUNTRIES,
                   CONDITIONS=CONDITIONS, ARTICLES=ARTICLES, SERIES=SERIES, ENTRIES=ENTRIES, STUDY_BY_SLUG=STUDY_BY_SLUG, B=B, VAT=VAT, CANCEL=CANCEL,
                   SITE_URL=SITE_URL)

# ------------------------------------------------------------------ navigation (spec §3 + addendum nav)
MENU = [
    dict(key="nav_about", short=B("About","من نحن"), href="about/index.html", intro=B("Who we are, how we work and who checks our content.", "مَن نحن، وكيف نعمل، ومَن يراجع محتوانا."),
         links=[(B("Our story and approach", "قصتنا ومنهجنا"), "about/index.html"), (B("Clinical governance", "الحوكمة السريرية"), "about/governance.html"),
                (B("Scholarly advisory panel", "المجلس الشرعي"), "about/governance.html#scholarly-advisory-panel"), (B("Research partners", "شركاء البحث"), "about/index.html#research-partners"),
                (B("Our team", "فريقنا"), "about/index.html#our-team"), (B("Careers", "الوظائف"), "about/careers.html"), (B("Press and contact", "الإعلام والتواصل"), "support/contact.html")]),
    dict(key="nav_assess", short=B("Assessment","التقييم"), href="assessment/index.html", intro=B("Licensed assessments, screening, referrals and follow-up.", "تقييمات مرخّصة وفحوصات وإحالات ومتابعة."),
         links=[(s["name"], f"assessment/{s['slug']}.html") for s in SERVICES] + [(B("Practitioner directory", "دليل الممارسين"), "assessment/practitioners.html"), (B("Fees and eligibility", "الرسوم والأهلية"), "assessment/fees.html")]),
    dict(key="nav_online", short=B("Online consultation","الاستشارة عن بُعد"), href="online-consultation/index.html", intro=B("Video appointments with licensed clinicians.", "مواعيد فيديو مع أطباء مرخّصين."),
         links=[(B("How it works", "كيف تعمل"), "online-consultation/index.html#how-it-works"), (B("Book an online consultation", "احجز استشارة عن بُعد"), "appointments/book.html"),
                (B("Virtual consultation room", "غرفة الاستشارة الافتراضية"), "online-consultation/room.html"), (B("Patient portal", "بوابة المريض"), "appointments/portal.html"),
                (B("Questions", "أسئلة شائعة"), "online-consultation/index.html#questions")]),
    dict(key="nav_foods", short=B("Foods","الأطعمة"), href="foods/index.html", intro=B("Foods named in the Qur’an and authentic hadith.", "أطعمة ورد ذكرها في القرآن والأحاديث الصحيحة."),
         links=[(t["name"], f"topics/{t['slug']}.html") for t in TOPICS if t["foods"]] + [(B("Recipes and preparation", "الوصفات وطرق التحضير"), "foods/recipes/index.html"), (B("Ingredient A–Z", "المكوّنات من أ إلى ي"), "library/a-z.html")]),
    dict(key="nav_remedies", short=B("Remedies","العلاجات"), href="remedies/index.html", intro=B("Remedies and therapies, with risks and evidence ratings.", "العلاجات والممارسات مع مخاطرها وتقييم أدلتها."),
         links=[(t["name"], f"topics/{t['slug']}.html") for t in TOPICS if t["remedies"]] + [(B("Safety and contraindications", "السلامة وموانع الاستخدام"), "remedies/safety.html"),
                (B("Historical practices", "الممارسات التاريخية"), "remedies/historical.html"), (B("Evidence ratings", "تقييم الأدلة"), "research/evidence-ratings.html")]),
    dict(key="nav_research", short=B("Research","البحث"), href="research/index.html", intro=B("Research themes, quality assurance and collaborations.", "محاور البحث وضمان الجودة والتعاون."),
         links=[(B("Research overview", "نظرة على البحث"), "research/index.html"), (B("Evidence library", "مكتبة الأدلة"), "research/evidence.html"), (B("Scientific publications", "الدراسات العلمية"), "research/studies/index.html"),
                (B("Evidence ratings", "تقييم الأدلة"), "research/evidence-ratings.html"),
                (B("Quality assurance", "ضمان الجودة"), "research/index.html#quality-assurance"), (B("Clinical trials", "التجارب السريرية"), "research/index.html#clinical-trials"),
                (B("Innovation enquiries", "استفسارات الابتكار"), "research/index.html#enquiry")]),
    dict(key="nav_shop", short=B("Shop","المتجر"), href="shop/index.html", intro=B("Tested products with batch numbers and lab certificates.", "منتجات مفحوصة بأرقام تشغيلة وشهادات مخبرية."),
         links=[(c["name"], f"shop/category/{c['slug']}.html") for c in CATEGORIES] + [(B("Cart", "السلة"), "shop/cart.html"), (B("Track your order", "تتبّع طلبك"), "support/track-order.html"), (B("Shipping and returns", "الشحن والإرجاع"), "support/refunds.html")]),
    dict(key="nav_hadith", short=B("Hadith library","مكتبة الحديث"), href="library/index.html", intro=B("Hadith, Qur’an references, evidence and Health A–Z.", "الأحاديث والمراجع القرآنية والأدلة والصحة من الألف إلى الياء."),
         links=[(B("Hadith library", "مكتبة الحديث"), "library/hadith.html"), (B("Qur’an references", "المراجع القرآنية"), "library/hadith.html#quran"),
                (B("Source verification", "التحقق من المصادر"), "library/source-verification.html"), (B("Medical evidence library", "مكتبة الأدلة الطبية"), "research/evidence.html"),
                (B("Health A–Z", "الصحة من الألف إلى الياء"), "health-a-z/index.html"), (B("Topic index", "فهرس المواضيع"), "library/a-z.html"),
                (B("Search", "البحث"), "library/search.html"), (B("Saved reading lists", "قوائم القراءة المحفوظة"), "account/index.html#reading")]),
    dict(key="nav_education", short=B("Education","التعليم"), href="education/index.html", intro=B("Journal, videos, courses and workshops.", "المجلة والفيديوهات والدورات وورش العمل."),
         links=[(B("Journal", "المجلة"), "education/journal.html")] + [(v, f"education/journal.html#{k}") for k, v in SERIES.items() if any(a["series"] == k for a in ARTICLES)] +
               [(B("Courses", "الدورات"), "education/courses.html"), (B("Workshops and events", "ورش العمل والفعاليات"), "education/events.html"),
                (B("Research updates", "تحديثات البحث"), "education/research-update-nov-2026.html"), (B("Newsletter", "النشرة البريدية"), "education/newsletter.html")]),
]

UTIL = [("nav_visit", "visit/index.html"), ("nav_pilgrim", "pilgrim/index.html"), ("nav_az", "health-a-z/index.html"), ("nav_contact", "support/contact.html")]

FOOTER = [
    ("f_learn", [("nav_foods", "foods/index.html"), ("nav_remedies", "remedies/index.html"), ("nav_hadith", "library/hadith.html"), ("nav_az", "health-a-z/index.html"), ("nav_articles", "education/journal.html"), ("nav_pilgrim", "pilgrim/index.html")]),
    ("f_care", [("nav_assess", "assessment/index.html"), ("nav_online", "online-consultation/index.html"), ("nav_book", "appointments/book.html"), ("portal", "appointments/portal.html"), ("nav_visit", "visit/index.html")]),
    ("f_shop", [("all_products", "shop/index.html"), ("cart", "shop/cart.html"), ("account", "account/index.html"), ("authenticity", "research/index.html#quality-assurance")]),
    ("f_centre", [("nav_about", "about/index.html"), ("nav_research", "research/index.html"), ("nav_education", "education/index.html"), ("nav_contact", "support/contact.html"), ("nav_support", "support/customer-service.html")]),
]
LEGAL_LINKS = [(PROSE[k]["title"], f"support/{k}.html") for k in LEGAL_KEYS]
env.globals.update(MENU=MENU, UTIL=UTIL, FOOTER=FOOTER, LEGAL_LINKS=LEGAL_LINKS)

# ------------------------------------------------------------------ page registry
PAGES = []

def page(path, tpl, title, desc=None, section=None, crumbs=(), schema=None, **ctx):
    PAGES.append(dict(path=path, tpl=tpl, title=title, desc=desc or title, section=section, crumbs=list(crumbs), schema=schema, ctx=ctx))

H = (B("Home", "الرئيسية"), "index.html")

page("index.html", "home.html", B("Prophetic Medicine Centre", "مركز الطب النبوي"),
     B("Learn what the Qur’an and Sunnah say about foods and remedies, what research shows, and speak to a licensed clinician.", "تعرّف على ما ورد في القرآن والسنة عن الأطعمة والعلاجات، وما تُظهره الأبحاث، وتحدّث إلى طبيب مرخّص."),
     section="home", schema="org")

# About
page("about/index.html", "prose.html", PROSE["about"]["title"], PROSE["about"]["intro"], "nav_about", [H], doc=PROSE["about"])
page("about/governance.html", "prose.html", PROSE["governance"]["title"], PROSE["governance"]["intro"], "nav_about", [H, (PROSE["about"]["title"], "about/index.html")], doc=PROSE["governance"])
page("about/careers.html", "prose.html", PROSE["careers"]["title"], PROSE["careers"]["intro"], "nav_about", [H, (PROSE["about"]["title"], "about/index.html")], doc=PROSE["careers"])

# Assessment
AS = (B("Assessment and diagnosis", "التقييم والتشخيص"), "assessment/index.html")
page("assessment/index.html", "assessment.html", AS[0], B("Licensed health assessments, screening, diagnostic testing and follow-up.", "تقييمات صحية مرخّصة وفحوصات وتشخيص ومتابعة."), "nav_assess", [H])
for s in SERVICES:
    page(f"assessment/{s['slug']}.html", "service.html", s["name"], s["scope"], "nav_assess", [H, AS], s=s, schema="service")
page("assessment/practitioners.html", "practitioners.html", B("Practitioner directory", "دليل الممارسين"), B("Licensed clinicians, their languages and where they can see you.", "الأطباء المرخّصون ولغاتهم وأين يمكنهم معاينتك."), "nav_assess", [H, AS])
for pr in PRACTITIONERS:
    page(f"assessment/practitioners/{pr['id']}.html", "practitioner.html", pr["name"], pr["title"], "nav_assess", [H, AS, (B("Practitioners", "الممارسون"), "assessment/practitioners.html")], p=pr)
page("assessment/fees.html", "fees.html", B("Fees and eligibility", "الرسوم والأهلية"), B("What each service costs and who it is for.", "تكلفة كل خدمة والفئة المستهدفة."), "nav_assess", [H, AS])

# Online consultation & appointments
OC = (B("Online consultation", "الاستشارة عن بُعد"), "online-consultation/index.html")
page("online-consultation/index.html", "online.html", B("Speak to a qualified healthcare professional online", "تحدّث إلى أخصائي رعاية صحية مؤهَّل عن بُعد"),
     B("Video appointments with licensed clinicians in English and Arabic.", "مواعيد فيديو مع أطباء مرخّصين بالعربية والإنجليزية."), "nav_online", [H])
page("online-consultation/room.html", "room.html", B("Virtual consultation room", "غرفة الاستشارة الافتراضية"), B("Secure waiting room and video consultation.", "غرفة انتظار آمنة واستشارة بالفيديو."), "nav_online", [H, OC], bare=True)
# page("online-consultation/clinician.html", "clinician.html", B("Clinician dashboard", "لوحة الطبيب"), B("Schedule, intake review, notes and referrals.", "الجدول ومراجعة النماذج والملاحظات والإحالات."), "nav_online", [H, OC])
page("appointments/book.html", "book.html", B("Book an appointment", "احجز موعدًا"), B("Choose a service, check eligibility, pick a time and complete your health form.", "اختر الخدمة، وتحقق من الأهلية، واختر الموعد، وأكمل نموذجك الصحي."), "nav_online", [H, OC])
page("appointments/portal.html", "portal.html", B("Patient portal", "بوابة المريض"), B("Your appointments, summaries, messages and documents.", "مواعيدك وملخصاتك ورسائلك ومستنداتك."), "nav_online", [H])

# Foods / Remedies / Topics
FO = (B("Foods and drinks", "الأطعمة والأشربة"), "foods/index.html")
RE = (B("Remedies and therapies", "العلاجات"), "remedies/index.html")
page("foods/index.html", "topics_hub.html", FO[0], B("An encyclopaedia of foods named in the Qur’an and authentic narrations.", "موسوعة للأطعمة الواردة في القرآن والأحاديث الصحيحة."), "nav_foods", [H], which="foods")
page("foods/recipes/index.html", "recipes.html", B("Recipes and preparation", "الوصفات وطرق التحضير"), B("Everyday dishes with the foods of the Sunnah: talbinah, barley soup, dates, figs and olive oil.", "أطباق يومية بأطعمة السنة: التلبينة وشوربة الشعير والتمر والتين وزيت الزيتون."), "nav_foods", [H, FO])
for rc in RECIPES:
    page(f"foods/recipes/{rc['slug']}.html", "recipe.html", rc["name"], rc["dek"], "nav_foods", [H, FO, (B("Recipes", "الوصفات"), "foods/recipes/index.html")], r=rc)
page("remedies/index.html", "topics_hub.html", RE[0], B("Traditional remedies and therapies, with sources, evidence, risks and who should avoid them.", "العلاجات والممارسات التقليدية مع مصادرها وأدلتها ومخاطرها ومَن ينبغي له تجنّبها."), "nav_remedies", [H], which="remedies")
page("remedies/safety.html", "prose.html", PROSE["safety"]["title"], PROSE["safety"]["intro"], "nav_remedies", [H, RE], doc=PROSE["safety"])
page("remedies/historical.html", "prose.html", PROSE["historical"]["title"], PROSE["historical"]["intro"], "nav_remedies", [H, RE], doc=PROSE["historical"])
for tp in TOPICS:
    parent = RE if (tp["therapy"] or not tp["foods"]) else FO
    page(f"topics/{tp['slug']}.html", "topic.html", tp["name"], tp["summary"], "nav_remedies" if parent is RE else "nav_foods", [H, parent], tp=tp, schema="medpage")

# Research
RS = (B("Research", "البحث العلمي"), "research/index.html")
page("research/index.html", "prose.html", PROSE["research"]["title"], PROSE["research"]["intro"], "nav_research", [H], doc=PROSE["research"], form="research")
page("research/evidence-ratings.html", "prose.html", PROSE["evidence-ratings"]["title"], PROSE["evidence-ratings"]["intro"], "nav_research", [H, RS], doc=PROSE["evidence-ratings"])
page("research/evidence.html", "evidence.html", B("Medical evidence library", "مكتبة الأدلة الطبية"), B("Every outcome we rate, by topic and certainty.", "كل نتيجة قيّمناها، حسب الموضوع ودرجة اليقين."), "nav_research", [H, RS])
page("research/studies/index.html", "studies.html", B("Studies we have reviewed", "دراسات راجعناها"), B("Published research on Prophetic foods and remedies, summarised in plain words with its limits.", "أبحاث منشورة عن الأطعمة والعلاجات النبوية، ملخّصة بلغة بسيطة مع حدودها."), "nav_research", [H, RS])
for st in STUDIES:
    page(f"research/studies/{st['slug']}.html", "study.html", st["short"], st["plain"], "nav_research", [H, RS, (B("Studies", "الدراسات"), "research/studies/index.html")], s=st, schema="study")
# page("research/study-template.html", "study.html", B("Study record (template)", "سجل الدراسة (نموذج)"), B("The fields every reviewed study shows.", "الحقول التي يعرضها كل سجل دراسة مراجَعة."), "nav_research", [H, RS])

# Shop
SH = (B("Shop", "المتجر"), "shop/index.html")
page("shop/index.html", "shop.html", SH[0], B("Honey, black seed, dates, olive products and more, each with its batch and lab certificate.", "العسل والحبة السوداء والتمور ومنتجات الزيتون وغيرها، لكلٍّ منها رقم تشغيلة وشهادة مخبرية."), "nav_shop", [H])
for p in PRODUCTS:
    page(f"shop/{p['slug']}.html", "product.html", p["name"], p["desc"], "nav_shop", [H, SH], p=p, schema="product")
for c in CATEGORIES:
    page(f"shop/category/{c['slug']}.html", "category.html", c["name"], CATEGORY_INTRO[c["slug"]], "nav_shop", [H, SH], cat=c)
page("shop/cart.html", "cart.html", B("Your cart", "سلّتك"), None, "nav_shop", [H, SH])
page("shop/checkout.html", "checkout.html", B("Checkout", "إتمام الشراء"), None, "nav_shop", [H, SH, (B("Cart", "السلة"), "shop/cart.html")])
page("account/index.html", "account.html", B("Your account", "حسابك"), B("Orders, invoices, addresses, reading lists and preferences.", "الطلبات والفواتير والعناوين وقوائم القراءة والتفضيلات."), None, [H])

# Visit
VI = (B("Visit our centre", "زُر مركزنا"), "visit/index.html")
page("visit/index.html", "visit.html", VI[0], B("Our centres, opening hours, services and directions.", "مراكزنا وساعات العمل والخدمات والاتجاهات."), "util", [H])
page("visit/book-visit.html", "formpage.html", FORMS["visit"]["title"], FORMS["visit"]["desc"], "util", [H, VI], f=FORMS["visit"])
page("visit/first-centre.html", "branch.html", B("Our first centre", "مركزنا الأول"), B("A clinic, hijama room and shop under one roof.", "عيادة وغرفة حجامة ومتجر تحت سقف واحد."), "util", [H, VI])

# Library
LI = (B("Knowledge library", "المكتبة المعرفية"), "library/index.html")
page("library/index.html", "library.html", LI[0], B("Hadith, Qur’an references, scholarly commentary and medical evidence in one place.", "الأحاديث والمراجع القرآنية والشروح العلمية والأدلة الطبية في مكان واحد."), "nav_hadith", [H])
page("library/hadith.html", "hadith_library.html", B("Hadith and Qur’an library", "مكتبة الحديث والقرآن"), B("Arabic text, citation, grading and status for every entry.", "النص العربي والعزو والدرجة والحالة لكل مدخل."), "nav_hadith", [H, LI])
for e in ENTRIES:
    page(f"library/{e['slug']}.html", "entry.html", e["title"], e["context"], "nav_hadith", [H, LI, (B("Hadith library", "مكتبة الحديث"), "library/hadith.html")], e=e)
page("library/source-verification.html", "prose.html", PROSE["source-verification"]["title"], PROSE["source-verification"]["intro"], "nav_hadith", [H, LI], doc=PROSE["source-verification"], form="correction")
page("library/a-z.html", "az.html", B("Topic index A–Z", "فهرس المواضيع"), B("Every food, remedy, condition and source on the site.", "كل الأطعمة والعلاجات والحالات والمصادر في الموقع."), "nav_hadith", [H, LI])
page("library/search.html", "search.html", B("Search", "البحث"), B("Search in English or Arabic.", "ابحث بالعربية أو الإنجليزية."), "nav_hadith", [H, LI])

# Health A–Z
AZ = (B("Health A–Z", "الصحة من الألف إلى الياء"), "health-a-z/index.html")
page("health-a-z/index.html", "conditions.html", AZ[0], B("Plain-language guides to common conditions, warning signs and where traditional foods fit.", "أدلة مبسّطة للحالات الشائعة وعلامات الخطر وموضع الأطعمة التقليدية منها."), "util", [H])
for c in CONDITIONS:
    page(f"health-a-z/{c['slug']}.html", "condition.html", c["name"], c["overview"], "util", [H, AZ], c=c, schema="medpage")
page("health-a-z/red-flags.html", "redflags.html", B("Red flags: when to get urgent help", "علامات الخطر: متى تطلب المساعدة العاجلة"), B("Symptoms that need an ambulance, a doctor today, or a routine appointment, before trying any remedy.", "أعراض تستدعي الإسعاف أو طبيبًا اليوم أو موعدًا اعتياديًا، قبل تجربة أي علاج."), "util", [H, AZ])

# Education
ED = (B("Education and media", "التعليم والإعلام"), "education/index.html")
page("education/index.html", "education.html", ED[0], B("Articles, videos, courses and events.", "مقالات وفيديوهات ودورات وفعاليات."), "nav_education", [H])
page("education/journal.html", "journal.html", B("Journal", "المجلة"), B("Reviewed articles on foods, remedies, sources and research.", "مقالات مراجَعة عن الأطعمة والعلاجات والمصادر والأبحاث."), "nav_education", [H, ED])
for a in ARTICLES:
    page(f"education/{a['slug']}.html", "article.html", a["title"], a["dek"], "nav_education", [H, ED, (B("Journal", "المجلة"), "education/journal.html")], a=a, schema="article")
# page("education/videos.html", "videos.html", B("Video library", "مكتبة الفيديو"), None, "nav_education", [H, ED])
page("education/courses.html", "courses.html", B("Courses and workshops", "الدورات وورش العمل"), None, "nav_education", [H, ED])
page("education/events.html", "events.html", B("Workshops and events", "ورش العمل والفعاليات"), B("Webinars, in-person workshops and courses. Register your interest and we’ll send the date.", "ندوات وورش حضورية ودورات؛ سجّل اهتمامك وسنرسل لك الموعد."), "nav_education", [H, ED], f=FORMS["events"])
page("education/newsletter.html", "newsletter.html", B("Newsletter", "النشرة البريدية"), B("One email a month with new articles, reviewed studies and seasonal guides.", "رسالة شهرية بالمقالات الجديدة والدراسات المراجَعة والأدلة الموسمية."), "nav_education", [H, ED])

# Pilgrim
PI = (B("Pilgrim health", "صحة الحجاج"), "pilgrim/index.html")
page("pilgrim/index.html", "prose.html", PROSE["pilgrim"]["title"], PROSE["pilgrim"]["intro"], "util", [H], doc=PROSE["pilgrim"], extra="pilgrim")
page("pilgrim/whuc-foundation.html", "prose.html", PROSE["whuc"]["title"], PROSE["whuc"]["intro"], "util", [H, PI], doc=PROSE["whuc"])

# Support & legal
SU = (B("Support", "الدعم"), "support/faq.html")
page("support/faq.html", "faq.html", B("Questions and answers", "الأسئلة والأجوبة"), None, "util", [H])
page("support/customer-service.html", "helpdesk.html", B("Customer service", "خدمة العملاء"), B("Orders, deliveries, returns, product problems and appointments.", "الطلبات والتوصيل والإرجاع ومشكلات المنتجات والمواعيد."), "util", [H])
page("support/track-order.html", "formpage.html", FORMS["track"]["title"], FORMS["track"]["desc"], "util", [H, (B("Customer service", "خدمة العملاء"), "support/customer-service.html")], f=FORMS["track"])
page("support/report-product.html", "formpage.html", FORMS["report"]["title"], FORMS["report"]["desc"], "util", [H, (B("Customer service", "خدمة العملاء"), "support/customer-service.html")], f=FORMS["report"])
page("support/contact.html", "contact.html", B("Contact us", "تواصل معنا"), B("Customer service, complaints, press and accessibility.", "خدمة العملاء والشكاوى والإعلام وإمكانية الوصول."), "util", [H])
for k in LEGAL_KEYS:
    page(f"support/{k}.html", "prose.html", PROSE[k]["title"], PROSE[k]["intro"], "util", [H, SU], doc=PROSE[k], form="cookies" if k == "cookies" else None)

# Admin (demonstrates spec §18 roles)
# page("admin/index.html", "admin.html", B("Admin and editorial workflow", "الإدارة وسير العمل التحريري"), B("Role-based access, approval queue and audit log.", "صلاحيات حسب الدور وقائمة الاعتماد وسجل التدقيق."), None, [H])
page("404.html", "404.html", B("Page not found", "الصفحة غير موجودة"), None, None, [])


# ------------------------------------------------------------------ search index
def norm_ar(s):
    s = re.sub("[ً-ْٰـ]", "", s)
    return (s.replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ٱ", "ا").replace("ى", "ي").replace("ة", "ه"))

def build_index(lang):
    L = lambda v: v[lang] if isinstance(v, dict) else v
    O = lambda v: v["ar" if lang == "en" else "en"] if isinstance(v, dict) else ""
    items = []
    kinds = {"topic": B("Food or remedy", "غذاء أو علاج"), "entry": B("Hadith / Qur’an", "حديث / قرآن"), "product": B("Product", "منتج"),
             "condition": B("Health A–Z", "الصحة من أ إلى ي"), "service": B("Service", "خدمة"), "article": B("Article", "مقال"),
             "page": B("Page", "صفحة"), "study": B("Study", "دراسة"), "recipe": B("Recipe", "وصفة"), "clinician": B("Clinician", "طبيب")}
    for t_ in TOPICS:
        items.append(dict(k="topic", t=L(t_["name"]), s=L(t_["summary"]), u=f"topics/{t_['slug']}.html",
                          x=" ".join([O(t_["name"]), L(t_["alt"]), O(t_["alt"]), t_["latin"]]), g=t_["overall"]))
    for e in ENTRIES:
        items.append(dict(k="entry", t=L(e["title"]), s=L(e["ref"]), u=f"library/{e['slug']}.html", x=" ".join([e["arabic"], e["translation"], O(e["title"]), L(e["collection"])]), c=e["kind"]))
    for p in PRODUCTS:
        items.append(dict(k="product", t=L(p["name"]), s=L(p["desc"]), u=f"shop/{p['slug']}.html", x=O(p["name"])))
    for c in CONDITIONS:
        items.append(dict(k="condition", t=L(c["name"]), s=L(c["overview"]), u=f"health-a-z/{c['slug']}.html", x=O(c["name"])))
    for pr in PRACTITIONERS:
        items.append(dict(k="clinician", t=L(pr["name"]), s=L(pr["title"]), u=f"assessment/practitioners/{pr['id']}.html", x=O(pr["name"])))
    for s in SERVICES:
        items.append(dict(k="service", t=L(s["name"]), s=L(s["scope"]), u=f"assessment/{s['slug']}.html", x=O(s["name"])))
    for a in ARTICLES:
        items.append(dict(k="article", t=L(a["title"]), s=L(a["dek"]), u=f"education/{a['slug']}.html", x=O(a["title"])))
    for rc in RECIPES:
        items.append(dict(k="recipe", t=L(rc["name"]), s=L(rc["dek"]), u=f"foods/recipes/{rc['slug']}.html", x=O(rc["name"])))
    for st in STUDIES:
        items.append(dict(k="study", t=L(st["short"]), s=L(st["plain"]), u=f"research/studies/{st['slug']}.html", x=st["journal"] + " " + st["authors"]))
    for pg in PAGES:
        if pg["tpl"] in ("prose.html", "faq.html", "contact.html", "online.html", "visit.html", "formpage.html", "helpdesk.html", "events.html", "newsletter.html", "redflags.html", "recipes.html", "studies.html"):
            items.append(dict(k="page", t=L(pg["title"]), s=L(pg["desc"]), u=pg["path"], x=O(pg["title"])))
    for it in items:
        it["n"] = norm_ar((it["t"] + " " + it["s"] + " " + it.get("x", "")).lower())
    return dict(kinds={k: L(v) for k, v in kinds.items()}, items=items)


# ------------------------------------------------------------------ header photos
COND_PHOTO = {"type-2-diabetes": "s-metabolic-health", "high-blood-pressure": "bp", "high-cholesterol": "topic-olive-oil",
              "constipation": "topic-figs", "indigestion-reflux": "s-digestive-health", "sleep-problems": "s-sleep-wellbeing",
              "iron-deficiency-anaemia": "s-diagnostic-testing", "heat-exhaustion": "hajj",
              "cold-and-cough": "topic-honey", "overweight": "s-nutrition-dietetics", "irritable-bowel": "s-digestive-health", "fatty-liver": "s-metabolic-health",
              "joint-pain": "s-follow-up-care", "low-mood-grief": "quran-study", "eczema": "topic-olive-oil", "red-flags": "doctor-hijab"}
HEAD_PHOTO = {"about/index.html": "olive-tree", "about/governance.html": "doctor-hijab", "about/careers.html": "pharmacist",
              "research/index.html": "research", "research/evidence.html": "lab-glass", "research/evidence-ratings.html": "lab-glass",
              "pilgrim/index.html": "hajj", "pilgrim/whuc-foundation.html": "madinah", "library/index.html": "manuscript",
              "library/hadith.html": "quran-study", "library/source-verification.html": "manuscript", "library/a-z.html": "olive-branch",
              "library/search.html": "none", "remedies/safety.html": "pharmacist", "remedies/historical.html": "topic-cauterisation",
              "health-a-z/index.html": "doctor-hijab", "assessment/practitioners.html": "doctor-hijab", "assessment/fees.html": "clinic",
              "education/index.html": "quran-study", "education/journal.html": "dates-quran", "education/courses.html": "quran-study",
              "visit/index.html": "clinic", "visit/first-centre.html": "clinic", "support/faq.html": "olive-branch", "support/contact.html": "olive-branch",
              "foods/index.html": "topic-olive-oil", "remedies/index.html": "herbs-mortar", "admin/index.html": "none"}

def head_photo(path):
    if path in HEAD_PHOTO:
        return HEAD_PHOTO[path]
    if path.startswith("support/"):
        return "none"
    if path.startswith("assessment/practitioners/"):
        return {"p1": "doctor-hijab", "p2": "dietitian", "p3": "pharmacist", "p4": "topic-hijama"}.get(path.split("/")[2][:-5], "clinic")
    if path.startswith("assessment/"):
        return "s-" + path.split("/")[1][:-5]
    if path.startswith("foods/recipes/"):
        sl = path.split("/")[2][:-5]
        return next((r["photo"] for r in RECIPES if r["slug"] == sl), "honey-jars")
    if path.startswith("research/studies/"):
        return "lab-glass"
    if path.startswith("health-a-z/"):
        return COND_PHOTO.get(path.split("/")[1][:-5], "olive-branch")
    if path.startswith("education/"):
        return ARTICLE_PHOTO.get(path.split("/")[1][:-5])
    if path.startswith("library/"):
        return "manuscript"
    return None

# ------------------------------------------------------------------ render
def depth_prefix(path):
    return "../" * path.count("/")

def render():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    css = "".join(open(os.path.join(ROOT, "static/css", f), encoding="utf-8").read() for f in ("base.css", "components.css", "motion.css"))
    open(os.path.join(OUT, "assets/site.css"), "w", encoding="utf-8").write(css)
    shutil.copy(os.path.join(ROOT, "static/js/app.js"), os.path.join(OUT, "assets/app.js"))
    shutil.copytree(IMG_DIR, os.path.join(OUT, "assets/img"))
    shutil.copy(os.path.join(ROOT, "static/favicon.svg"), os.path.join(OUT, "assets/favicon.svg"))
    for lang in LANGS:
        json.dump(build_index(lang), open(os.path.join(OUT, f"assets/search-{lang}.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        for pg in PAGES:
            tpl = env.get_template(pg["tpl"])
            html = tpl.render(lang=lang, dir="rtl" if lang == "ar" else "ltr", cur=pg["path"], title=pg["title"], desc=pg["desc"],
                              section=pg["section"], crumbs=pg["crumbs"], schema=pg["schema"], root=depth_prefix(pg["path"]), head_photo=head_photo(pg["path"]), **pg["ctx"])
            dest = os.path.join(OUT, lang, pg["path"])
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, "w", encoding="utf-8").write(html)
    # entry page: send visitors to their language
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(env.get_template("root.html").render())
    # sitemap and robots
    base = SITE_URL or ""
    urls = "".join(f"<url><loc>{base}/{l}/{p['path']}</loc><xhtml:link rel=\"alternate\" hreflang=\"en\" href=\"{base}/en/{p['path']}\"/><xhtml:link rel=\"alternate\" hreflang=\"ar\" href=\"{base}/ar/{p['path']}\"/></url>"
                   for p in PAGES if p["path"] != "404.html" and not p["path"].startswith("admin") for l in LANGS)
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + urls + "</urlset>")
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nDisallow: /en/admin/\nDisallow: /ar/admin/\nDisallow: /en/appointments/portal.html\nDisallow: /ar/appointments/portal.html\nSitemap: {base}/sitemap.xml\n")
    n = sum(len(fs) for _, _, fs in os.walk(OUT))
    print(f"Built {len(PAGES)} pages x {len(LANGS)} languages, {n} files")


if __name__ == "__main__":
    render()
