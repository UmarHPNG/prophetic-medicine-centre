"""Editorial and legal pages rendered by the prose template.

Each page: title, intro, sections (h, p list, ul list). Legal text is a working
draft for the client's lawyer; [brackets] mark details only the client can give.
"""
from .topics import B

def sec(h, p=(), ul=()):
    return dict(h=h, p=list(p), ul=list(ul))

PROSE = {}

# ----------------------------------------------------------------- About
PROSE["about"] = dict(
    title=B("About the Centre", "عن المركز"),
    intro=B("Prophetic Medicine Centre brings together the Qur’an and authentic Sunnah, careful scholarship, modern evidence and licensed clinical care, and keeps each of them honest about what it can and cannot say.",
            "يجمع مركز الطب النبوي بين القرآن والسنة الصحيحة والبحث الشرعي الرصين والأدلة الحديثة والرعاية السريرية المرخّصة، مع الوضوح في حدود ما يقوله كلٌّ منها."),
    sections=[
        sec(B("Our story", "قصتنا"), [B("Many people want to follow the Sunnah in what they eat and how they care for their health, but much of what they find online mixes narrations, folklore and sales claims. The Centre was started to give them one trustworthy place to learn, ask and buy.",
                                           "يرغب كثيرون في اتباع السنة في طعامهم ورعاية صحتهم، لكن كثيرًا مما يجدونه على الإنترنت يخلط بين الأحاديث والموروث الشعبي والادعاءات التسويقية. أُسّس المركز ليكون مكانًا واحدًا موثوقًا للتعلّم والسؤال والشراء.")]),
        sec(B("Mission and vision", "رسالتنا ورؤيتنا"), [B("Our mission is to make the Prophetic tradition on health accessible, accurately sourced and safe to act on. Our vision is a global reference that scholars, clinicians and families can all trust.",
                                                         "رسالتنا أن نجعل الهدي النبوي في الصحة متاحًا، موثّق المصادر، وآمنًا عند العمل به. ورؤيتنا أن نكون مرجعًا عالميًا يثق به العلماء والأطباء والأسر.")]),
        sec(B("Our approach", "منهجنا"), [B("We answer four questions separately on every topic: what scripture says, how it was used historically, what modern science shows, and how it is regulated today.", "نجيب عن أربعة أسئلة منفصلة في كل موضوع: ماذا تقول النصوص، وكيف استُخدم تاريخيًا، وماذا يُظهر العلم الحديث، وكيف يُنظَّم اليوم.")],
            [B("A religious mention is never presented as clinical proof.", "لا نعرض ورود الشيء في النصوص دليلًا سريريًا."),
             B("Every page names its author, reviewers and the date it was checked.", "كل صفحة تذكر كاتبها ومراجعيها وتاريخ مراجعتها."),
             B("We do not sell anything as a cure.", "لا نبيع أي شيء على أنه علاج شافٍ."),
             B("Clinical services run only where they are licensed.", "لا تُقدَّم الخدمات السريرية إلا حيث تكون مرخّصة.")]),
        sec(B("Research partners", "شركاء البحث"), [B("We will list academic and institutional partners here once agreements are signed. We do not show partner names or logos before then.", "سنذكر هنا الشركاء الأكاديميين والمؤسسيين بعد توقيع الاتفاقيات، ولا نعرض أسماءهم أو شعاراتهم قبل ذلك.")]),
        sec(B("Our team", "فريقنا"), [B("Our team brings together Islamic scholars, physicians, pharmacists, dietitians and bilingual editors. Each clinician’s licence is checked before they see patients.", "يجمع فريقنا علماء شرعيين وأطباء وصيادلة وأخصائيي تغذية ومحررين ثنائيي اللغة، ونتحقق من ترخيص كل ممارس قبل أن يعاين المرضى.")]),
        sec(B("Press and contact", "الإعلام والتواصل"), [B("For press enquiries, use our contact page and choose “Press”. We reply within two working days.", "للاستفسارات الإعلامية استخدم صفحة التواصل واختر «الإعلام»، ونرد خلال يومي عمل.")]),
    ])

PROSE["governance"] = dict(
    title=B("Clinical governance and review", "الحوكمة السريرية والمراجعة"),
    intro=B("How we make sure what we publish, sell and do in clinic is accurate and safe.", "كيف نضمن دقة ما ننشره ونبيعه ونقدّمه في العيادة وسلامته."),
    sections=[
        sec(B("Clinical governance", "الحوكمة السريرية"), [B("Clinical services follow written policies for triage, red-flag symptoms, referral, documentation, consent, infection control, complaints and incident reporting. A named clinical lead is accountable for quality.",
                                                         "تتبع الخدمات السريرية سياسات مكتوبة للفرز والأعراض الخطرة والإحالة والتوثيق والموافقة ومكافحة العدوى والشكاوى والإبلاغ عن الحوادث، ويتولى مسؤولية الجودة قائدٌ سريري مسمّى.")]),
        sec(B("Scholarly advisory panel", "المجلس الشرعي الاستشاري"), [B("Qualified scholars verify every Qur’an and hadith reference: the Arabic text, the source, the grading and the translation. Nothing is published until a named scholar approves it.",
                                                                    "يتحقق علماء مؤهلون من كل مرجع قرآني وحديثي: النص العربي والمصدر والدرجة والترجمة، ولا يُنشر شيء حتى يعتمده عالمٌ مسمّى.")]),
        sec(B("Who approves what", "مَن يعتمد ماذا"), [], [
            B("Islamic scholar: narrations, translations, grading and interpretation.", "العالم الشرعي: الأحاديث والترجمات والدرجة والتفسير."),
            B("Medical editor: medical statements, cautions and red flags.", "المحرر الطبي: العبارات الطبية والتحذيرات والأعراض الخطرة."),
            B("Pharmacist and regulatory reviewer: product classification, labels and permitted claims.", "الصيدلي والمراجع التنظيمي: تصنيف المنتجات والنشرات والادعاءات المسموحة."),
            B("Content editor: drafts pages and submits them for approval.", "المحرر: يكتب الصفحات ويرفعها للاعتماد."),
            B("Clinicians: patient records and care plans, with access logged.", "الأطباء: سجلات المرضى وخطط الرعاية، مع تسجيل الوصول.")]),
        sec(B("Corrections and disputes", "التصحيحات والاعتراضات"), [B("Anyone can request a correction or dispute a source. Each request is logged, reviewed by the right specialist, and the page’s revision history shows what changed.", "يمكن لأي شخص طلب تصحيح أو الاعتراض على مصدر، ويُسجَّل كل طلب ويراجعه المختص، ويُظهر سجلّ المراجعات ما تغيّر.")]),
    ])

PROSE["careers"] = dict(
    title=B("Careers", "الوظائف"), intro=B("We are building a team of scholars, clinicians and editors who care about getting things right.", "نبني فريقًا من العلماء والأطباء والمحررين الحريصين على الدقة."),
    sections=[sec(B("Roles we expect to open", "وظائف نتوقع طرحها"), [], [
        B("Islamic scholar and hadith reviewer", "عالم شرعي ومراجع للحديث"), B("Medical editor", "محرر طبي"), B("Clinical pharmacist and regulatory reviewer", "صيدلي سريري ومراجع تنظيمي"),
        B("Licensed physicians for online and in-person care", "أطباء مرخّصون للرعاية عن بُعد والحضورية"), B("Registered dietitian", "أخصائي تغذية مسجّل"), B("Bilingual content editor (Arabic and English)", "محرر محتوى ثنائي اللغة (عربي وإنجليزي)")]),
        sec(B("How to apply", "كيف تتقدم"), [B("Send your CV and a short cover note through our contact page, choosing “Careers”. Full job descriptions are published here when each role opens.", "أرسل سيرتك الذاتية ونبذة قصيرة عبر صفحة التواصل مع اختيار «الوظائف»، وتُنشر الأوصاف الكاملة هنا عند فتح كل وظيفة.")])])

# ----------------------------------------------------------------- Research
PROSE["research"] = dict(
    title=B("Medicine and research", "الطب والبحث العلمي"),
    intro=B("Research into the foods and remedies of the Prophetic tradition, held to the same standard as any other science.", "أبحاث في أطعمة الهدي النبوي وعلاجاته، بالمعايير نفسها التي تُطبَّق على أي علم آخر."),
    sections=[
        sec(B("Research themes", "محاور البحث"), [], [
            B("Black seed chemistry and safety", "كيمياء الحبة السوداء وسلامتها"), B("Honey quality, authenticity and testing", "جودة العسل وأصالته وفحصه"),
            B("Olive derivatives and the Mediterranean diet", "مشتقات الزيتون والنظام المتوسطي"), B("Barley nutrition and beta-glucan", "تغذية الشعير والبيتا جلوكان"),
            B("Dates and metabolic health", "التمور والصحة الأيضية"), B("Botanical toxicology and adulteration", "السموم النباتية والغش"), B("Formulation and product safety", "التركيب وسلامة المنتجات")]),
        sec(B("How strong is the evidence?", "ما قوة الدليل؟"), [B("We always say which kind of evidence a finding comes from. A result in a test tube or in animals does not mean the same thing will happen in people.", "نذكر دائمًا نوع الدليل الذي جاءت منه النتيجة، فما يظهر في أنبوب الاختبار أو لدى الحيوانات لا يعني حدوثه لدى البشر.")],
            [B("Hypothesis: an idea that has not been tested.", "فرضية: فكرة لم تُختبر."), B("Laboratory: cells or chemicals in a lab.", "مخبري: خلايا أو مواد في المختبر."),
             B("Animal studies.", "دراسات على الحيوانات."), B("Human trials: small or large studies in people.", "تجارب بشرية: دراسات صغيرة أو كبيرة على البشر."),
             B("Established clinical guidance: recommended by health authorities.", "إرشادات سريرية معتمدة: توصي بها الجهات الصحية.")]),
        sec(B("Quality assurance", "ضمان الجودة"), [B("Every product we sell has a supplier review, a certificate of analysis where appropriate, batch tracking and a recall procedure.", "لكل منتج نبيعه مراجعة للمورّد، وشهادة تحليل عند الاقتضاء، وتتبّع للتشغيلة، وإجراء للسحب.")]),
        sec(B("Product development", "تطوير المنتجات"), [B("Any future product of our own must pass classification, manufacturing, testing and authorisation before it can be marketed as a medicine.", "يجب أن يجتاز أي منتج مستقبلي خاص بنا التصنيف والتصنيع والفحص والترخيص قبل تسويقه دواءً.")]),
        sec(B("Clinical trials", "التجارب السريرية"), [B("We are not running any clinical trials. Trials will be listed here only after ethics approval, with their registration number.", "لا نجري أي تجارب سريرية حاليًا، ولن تُدرج هنا إلا بعد موافقة لجنة الأخلاقيات مع رقم تسجيلها.")]),
        sec(B("Regulatory status", "الوضع التنظيمي"), [B("We work within the rules of the Saudi Food and Drug Authority (SFDA) and the regulators of each country we serve. No product claim is published without regulatory review.", "نعمل وفق أنظمة الهيئة العامة للغذاء والدواء وجهات التنظيم في كل دولة نخدمها، ولا يُنشر ادعاء لمنتج دون مراجعة تنظيمية.")]),
        sec(B("Academic collaborations and enquiries", "التعاون الأكاديمي والاستفسارات"), [B("Universities, hospitals and manufacturers can propose collaborations using the form below.", "يمكن للجامعات والمستشفيات والمصنّعين اقتراح التعاون عبر النموذج أدناه.")]),
    ])

# ----------------------------------------------------------------- Pilgrim
PROSE["pilgrim"] = dict(
    title=B("Pilgrim health", "صحة الحجاج"),
    intro=B("Practical health guidance for Hajj and Umrah, from preparing at home to recovering after you return.", "إرشادات صحية عملية للحج والعمرة، من الاستعداد في بلدك إلى التعافي بعد العودة."),
    sections=[
        sec(B("Before you travel", "قبل السفر"), [B("See your doctor 4–6 weeks before you leave, especially if you have a long-term condition.", "راجع طبيبك قبل السفر بـ 4 إلى 6 أسابيع، خاصةً إن كانت لديك حالة مزمنة.")],
            [B("Check required and recommended vaccinations on the Saudi Ministry of Health website and with your country’s travel health service.", "تحقق من التطعيمات الإلزامية والموصى بها على موقع وزارة الصحة السعودية ومع خدمة صحة المسافرين في بلدك."),
             B("Get comfortable walking shoes and break them in.", "احصل على حذاء مريح للمشي واعتد عليه قبل السفر."),
             B("Carry a letter listing your conditions and medicines.", "احمل خطابًا يذكر حالاتك الصحية وأدويتك.")]),
        sec(B("Medicines", "الأدوية"), [], [B("Bring enough for the whole trip plus extra days, in original packs.", "أحضر ما يكفي للرحلة كلها وأيامًا إضافية، في عبواتها الأصلية."),
                                          B("Keep insulin and other heat-sensitive medicines cool.", "احفظ الإنسولين والأدوية الحساسة للحرارة باردة."),
                                          B("Ask about adjusting diabetes medicines for long walks and changed meal times.", "اسأل عن تعديل أدوية السكري مع المشي الطويل وتغيّر مواعيد الوجبات.")]),
        sec(B("Heat and water", "الحرارة والماء"), [B("Drink water regularly before you feel thirsty, use an umbrella, rest in shade and avoid the hottest hours where you can. Know the signs of heatstroke: hot dry skin, confusion and fainting need emergency help.",
                                                     "اشرب الماء بانتظام قبل الشعور بالعطش، واستخدم المظلة، واسترح في الظل، وتجنّب ساعات الذروة قدر الإمكان. واعرف علامات ضربة الشمس: الجلد الحار الجاف والتشوّش والإغماء تستدعي إسعافًا عاجلًا.")]),
        sec(B("Mobility", "التنقّل"), [B("Plan for long distances. Wheelchairs and carts are available at the Holy Mosques; arrange help early if you need it.", "خطّط للمسافات الطويلة، فالكراسي المتحركة والعربات متاحة في الحرمين، فرتّب المساعدة مبكرًا إن احتجتها.")]),
        sec(B("After you return", "بعد العودة"), [B("See a doctor if you develop a fever, cough or diarrhoea within two weeks, and say you have been on pilgrimage.", "راجع الطبيب إن أصبت بحمّى أو سعال أو إسهال خلال أسبوعين، وأخبره بأدائك النسك.")]),
    ])

PROSE["whuc"] = dict(
    title=B("WHUC Foundation and partner initiatives", "مؤسسة WHUC والمبادرات الشريكة"),
    intro=B("Information about organisations working on pilgrim health and care. Listing an organisation here does not mean a formal partnership.", "معلومات عن مؤسسات تعمل في صحة الحجاج ورعايتهم، وإدراج أي مؤسسة هنا لا يعني شراكةً رسمية."),
    sections=[
        sec(B("WHUC Foundation", "مؤسسة WHUC"), [B("The WHUC Foundation works on the health and welfare of pilgrims. Visit the Foundation’s own website for its programmes and how to support them.", "تعمل مؤسسة WHUC في مجال صحة الحجاج ورعايتهم. زُر موقع المؤسسة للتعرّف على برامجها وطرق دعمها.")]),
        sec(B("AfiyaCare", "AfiyaCare"), [B("An external organisation offering care services. We link to it for information only.", "جهة خارجية تقدم خدمات رعاية، ونضع رابطها للمعلومات فقط.")]),
        sec(B("Afiyahomes", "Afiyahomes"), [B("An external organisation offering accommodation for visitors and patients. We link to it for information only.", "جهة خارجية تقدم السكن للزوار والمرضى، ونضع رابطها للمعلومات فقط.")]),
    ])

# ----------------------------------------------------------------- Remedies hub extras
PROSE["safety"] = dict(
    title=B("Safety and contraindications", "السلامة وموانع الاستخدام"),
    intro=B("Natural does not always mean safe. These are the general rules we apply to every food, remedy and therapy on this site.", "الطبيعي ليس آمنًا دائمًا. هذه القواعد العامة التي نطبّقها على كل غذاء وعلاج وممارسة في هذا الموقع."),
    sections=[
        sec(B("Always tell your doctor", "أخبر طبيبك دائمًا"), [B("Tell your doctor and pharmacist about every remedy and supplement you take, even food-based ones.", "أخبر طبيبك والصيدلي بكل علاج ومكمّل تتناوله، ولو كان غذائيًا.")]),
        sec(B("Take extra care if you", "احرص أكثر إن كنت"), [], [
            B("are pregnant or breastfeeding", "حاملًا أو مرضعة"), B("are giving something to a baby or child", "تعطي شيئًا لرضيع أو طفل"),
            B("take blood thinners, diabetes or blood pressure medicines", "تتناول مميّعات الدم أو أدوية السكري أو الضغط"),
            B("have kidney or liver disease", "مصابًا بأمراض الكلى أو الكبد"), B("have surgery planned", "مقبلًا على جراحة")]),
        sec(B("Never", "لا تفعل أبدًا"), [], [
            B("stop a prescribed medicine because of a remedy", "إيقاف دواء موصوف بسبب علاج شعبي"), B("give honey to a baby under 12 months", "إعطاء العسل لرضيع دون 12 شهرًا"),
            B("buy remedies from sellers who promise cures", "شراء العلاجات من باعة يَعِدون بالشفاء"), B("have hijama with reused equipment", "إجراء الحجامة بأدوات معاد استخدامها")]),
        sec(B("Report a side effect", "الإبلاغ عن أثر جانبي"), [B("If a product you bought from us caused a problem, tell us through the complaints page and report it to your country’s regulator (in Saudi Arabia, the SFDA).", "إن سبّب لك منتج اشتريته منا مشكلة، فأخبرنا عبر صفحة الشكاوى وأبلغ الجهة التنظيمية في بلدك (في السعودية: الهيئة العامة للغذاء والدواء).")]),
    ])

PROSE["historical"] = dict(
    title=B("Historical practices", "الممارسات التاريخية"),
    intro=B("Some treatments appear in classical texts but are not offered or recommended today. We describe them for understanding, not for use.", "تظهر بعض العلاجات في الكتب التراثية لكنها لا تُقدَّم ولا يُنصح بها اليوم، ونصفها للفهم لا للاستخدام."),
    sections=[
        sec(B("Why we include them", "لماذا نذكرها"), [B("Knowing what was practised, and why some practices were discouraged even then, helps readers judge claims they meet elsewhere.", "معرفة ما كان يُمارس، ولماذا نُهي عن بعضه حتى في زمنه، تساعد القرّاء على تقييم الادعاءات التي يصادفونها.")]),
        sec(B("Cauterisation (kayy)", "الكيّ"), [B("Named in Sahih al-Bukhari 5680 alongside honey and cupping, and discouraged in the same narration. We do not offer it.", "ورد في صحيح البخاري 5680 مع العسل والحجامة، ونُهي عنه في الحديث نفسه، ولا نقدّمه.")]),
    ])

PROSE["evidence-ratings"] = dict(
    title=B("How we rate evidence", "كيف نقيّم الأدلة"),
    intro=B("Two separate ratings: one for the authenticity of a religious source, one for the strength of modern clinical evidence. One never stands in for the other.", "تقييمان منفصلان: أحدهما لصحة المصدر الشرعي، والآخر لقوة الدليل السريري الحديث، ولا يقوم أحدهما مقام الآخر."),
    sections=[
        sec(B("Source authenticity", "صحة المصدر"), [B("Narrations carry the grading given by recognised hadith scholars (for example sahih, hasan or da‘if), confirmed by our scholarly panel.", "تحمل الأحاديث الدرجة التي حكم بها علماء الحديث المعتبرون (مثل صحيح أو حسن أو ضعيف)، ويؤكدها مجلسنا الشرعي.")]),
        sec(B("Clinical certainty", "اليقين السريري"), [B("We rate how confident we can be that an effect is real, using four levels adapted from the GRADE approach.", "نقيّم مدى ثقتنا بأن التأثير حقيقي بأربعة مستويات مستندة إلى منهجية GRADE.")],
            [B("High: further research is very unlikely to change the result.", "مرتفع: يُستبعد جدًا أن تغيّر الأبحاث الإضافية النتيجة."),
             B("Moderate: further research may change the result.", "متوسط: قد تغيّر الأبحاث الإضافية النتيجة."),
             B("Low: further research is likely to change the result.", "منخفض: يُرجّح أن تغيّر الأبحاث الإضافية النتيجة."),
             B("Very low: we are very uncertain.", "منخفض جدًا: نحن غير متيقنين إطلاقًا.")]),
    ])

PROSE["source-verification"] = dict(
    title=B("How we verify sources", "كيف نتحقق من المصادر"),
    intro=B("Every Qur’an verse and hadith on this site goes through the same checks before it is published.", "يمر كل نص قرآني وحديث في هذا الموقع بالفحوصات نفسها قبل نشره."),
    sections=[
        sec(B("The checks", "الفحوصات"), [], [
            B("The Arabic text is compared with a printed critical edition.", "يُقارَن النص العربي بطبعة محققة."),
            B("The collection, book and number are confirmed and linked.", "يُتحقق من المصدر والكتاب والرقم وتُربط."),
            B("The grading is recorded with who graded it.", "تُسجَّل الدرجة ومَن حكم بها."),
            B("The translation is reviewed by a qualified translator and a scholar.", "يراجع الترجمةَ مترجمٌ مؤهل وعالمٌ شرعي."),
            B("A reviewer’s name and the approval date are shown on the page.", "يظهر اسم المراجع وتاريخ الاعتماد على الصفحة.")]),
        sec(B("We never auto-generate quotations", "لا نولّد الاقتباسات آليًا"), [B("No narration is written or translated by software for publication without human verification.", "لا يُكتب أي حديث أو يُترجم آليًا للنشر دون تحقق بشري.")]),
    ])

# ----------------------------------------------------------------- Legal (drafts)
def legal(title_en, title_ar, intro_en, intro_ar, secs):
    return dict(title=B(title_en, title_ar), intro=B(intro_en, intro_ar), sections=secs, legal=True)

PROSE["privacy"] = legal("Privacy and health data notice", "إشعار الخصوصية والبيانات الصحية",
    "How Prophetic Medicine Centre collects, uses and protects your information.", "كيف يجمع مركز الطب النبوي معلوماتك ويستخدمها ويحميها.",
    [sec(B("Two separate kinds of records", "نوعان منفصلان من السجلات"), [B("Shop and account information (orders, addresses, invoices) is kept separately from health information (consultations, intake forms, results). Shop and support staff cannot see health records.", "تُحفظ بيانات المتجر والحساب (الطلبات والعناوين والفواتير) منفصلةً عن البيانات الصحية (الاستشارات ونماذج الاستقبال والنتائج)، ولا يطّلع موظفو المتجر والدعم على السجلات الصحية.")]),
     sec(B("Legal basis", "الأساس النظامي"), [B("We process personal data under the Saudi Personal Data Protection Law and the laws of each country we serve, including the rules on transferring data across borders.", "نعالج البيانات الشخصية وفق نظام حماية البيانات الشخصية السعودي وأنظمة كل دولة نخدمها، بما في ذلك قواعد نقل البيانات عبر الحدود.")]),
     sec(B("Your rights", "حقوقك"), [], [B("See the data we hold about you", "الاطلاع على بياناتك لدينا"), B("Ask us to correct it", "طلب تصحيحها"), B("Withdraw consent for marketing at any time", "سحب الموافقة على التسويق في أي وقت"), B("Ask for deletion where the law allows", "طلب حذفها حيث يسمح النظام")]),
     sec(B("Advertising and analytics", "الإعلانات والتحليلات"), [B("We never send health data to advertising or analytics tools. Analytics only run if you accept them.", "لا نرسل البيانات الصحية أبدًا إلى أدوات الإعلان أو التحليلات، ولا تعمل التحليلات إلا بموافقتك.")]),
     sec(B("Contact", "التواصل"), [B("Contact our data protection officer through the contact page, choosing “Privacy”.", "تواصل مع مسؤول حماية البيانات عبر صفحة التواصل باختيار «الخصوصية».")])])
PROSE["terms"] = legal("Terms of use", "شروط الاستخدام", "The rules for using this website and buying from our shop.", "قواعد استخدام هذا الموقع والشراء من متجرنا.",
    [sec(B("Using the site", "استخدام الموقع"), [B("Content is for education and does not replace professional advice.", "المحتوى للتثقيف ولا يُغني عن الاستشارة المهنية.")]),
     sec(B("Orders", "الطلبات"), [B("Prices include VAT where shown. We may cancel an order if a product cannot legally ship to your country.", "تشمل الأسعار ضريبة القيمة المضافة حيث تُعرض، وقد نلغي الطلب إن تعذّر شحن المنتج نظاميًا إلى بلدك.")]),
     sec(B("Governing law", "النظام الحاكم"), [B("These terms are governed by the laws of the Kingdom of Saudi Arabia.", "تخضع هذه الشروط لأنظمة المملكة العربية السعودية.")])])
PROSE["accessibility"] = legal("Accessibility statement", "بيان إمكانية الوصول", "We aim to meet WCAG 2.2 level AA in English and Arabic.", "نسعى لاستيفاء معيار WCAG 2.2 بمستوى AA باللغتين العربية والإنجليزية.",
    [sec(B("What we do", "ما نقوم به"), [], [B("Full keyboard navigation and visible focus", "تنقّل كامل بلوحة المفاتيح وتركيز مرئي"), B("Right-to-left layouts for Arabic", "تخطيطات من اليمين إلى اليسار للعربية"), B("Colour contrast of at least 4.5:1 for text", "تباين ألوان لا يقل عن 4.5:1 للنصوص"), B("Captions for videos", "ترجمة نصية للفيديوهات"), B("Respect for reduced-motion settings", "احترام إعدادات تقليل الحركة")]),
     sec(B("Tell us about a problem", "أخبرنا بأي مشكلة"), [B("Use our contact page and choose “Accessibility”. We aim to reply within five working days.", "استخدم صفحة التواصل واختر «إمكانية الوصول»، ونسعى للرد خلال خمسة أيام عمل.")])])
PROSE["cookies"] = legal("Cookie preferences", "تفضيلات ملفات تعريف الارتباط", "Choose which optional cookies we may use. Essential cookies keep the site and your cart working.", "اختر ملفات تعريف الارتباط الاختيارية التي نستخدمها، فالأساسية تُبقي الموقع وسلتك تعمل.",
    [sec(B("Essential", "أساسية"), [B("Language, cart and security. Always on.", "اللغة والسلة والأمان. مفعّلة دائمًا.")]),
     sec(B("Analytics (optional)", "التحليلات (اختيارية)"), [B("Anonymous counts of which pages are read, never linked to health data.", "إحصاءات مجهولة للصفحات المقروءة، لا تُربط أبدًا بالبيانات الصحية.")]),
     sec(B("Marketing (optional)", "التسويق (اختيارية)"), [B("Only with your consent. Never on clinical pages.", "بموافقتك فقط، ولا تعمل أبدًا في الصفحات السريرية.")])])
PROSE["medical-disclaimer"] = legal("Medical disclaimer", "إخلاء المسؤولية الطبية", "Please read this before acting on anything on this site.", "يُرجى قراءة هذا قبل العمل بأي شيء في هذا الموقع.",
    [sec(B("Education, not diagnosis", "تثقيف لا تشخيص"), [B("Content on this site is for education. It does not diagnose, treat or replace advice from a qualified professional who knows your situation.", "محتوى هذا الموقع للتثقيف، ولا يشخّص ولا يعالج ولا يُغني عن نصيحة مختص مؤهل يعرف حالتك.")]),
     sec(B("Religious and medical claims are different", "الادعاءات الدينية تختلف عن الطبية"), [B("A food or remedy being mentioned in the Qur’an or Sunnah is not clinical proof or regulatory approval.", "ورود غذاء أو علاج في القرآن أو السنة ليس دليلًا سريريًا ولا موافقة تنظيمية.")]),
     sec(B("No cures", "لا علاجات شافية"), [B("No food, supplement or product sold here is a cure for disease or a substitute for necessary treatment.", "لا يُعدّ أي غذاء أو مكمّل أو منتج يُباع هنا علاجًا شافيًا لمرض أو بديلًا عن علاج ضروري.")]),
     sec(B("Emergencies", "الطوارئ"), [B("If you think you are having an emergency, call your local emergency number now (997 in Saudi Arabia, 999 in the UK, 112 in Nigeria).", "إن ظننت أنك في حالة طارئة فاتصل برقم الطوارئ المحلي فورًا (997 في السعودية، و999 في المملكة المتحدة، و112 في نيجيريا).")])])
PROSE["refunds"] = legal("Shipping, returns and refunds", "الشحن والإرجاع والاسترداد", "Where we ship, how long it takes and how to return an item.", "إلى أين نشحن، وكم يستغرق الشحن، وكيف تُرجع منتجًا.",
    [sec(B("Where we ship", "مناطق الشحن"), [B("Saudi Arabia, other GCC countries, the United Kingdom and Nigeria. Some products cannot ship to every country; the product page tells you before you buy.", "المملكة العربية السعودية ودول الخليج الأخرى والمملكة المتحدة ونيجيريا، ولا يمكن شحن بعض المنتجات إلى كل الدول، وتخبرك صفحة المنتج بذلك قبل الشراء.")]),
     sec(B("Returns", "الإرجاع"), [B("Unopened items can be returned within 14 days. For food safety we cannot take back opened food.", "يمكن إرجاع المنتجات غير المفتوحة خلال 14 يومًا، ولا نقبل إرجاع الأغذية المفتوحة حفاظًا على سلامتها.")]),
     sec(B("Refunds", "الاسترداد"), [B("Refunds go back to your original payment method within 14 working days of us receiving the return.", "يُعاد المبلغ إلى وسيلة الدفع الأصلية خلال 14 يوم عمل من استلامنا المرتجع.")]),
     sec(B("Consultation fees", "رسوم الاستشارات"), [B("Free cancellation up to 24 hours before an appointment. Later cancellations and missed appointments are charged in full.", "الإلغاء مجاني حتى 24 ساعة قبل الموعد، وتُحتسب الرسوم كاملة على الإلغاء المتأخر والمواعيد الفائتة.")])])
PROSE["recalls"] = legal("Product recalls", "سحب المنتجات", "Current and past recalls of products sold by the Centre.", "عمليات السحب الحالية والسابقة للمنتجات التي يبيعها المركز.",
    [sec(B("Current recalls", "عمليات السحب الحالية"), [B("There are no current recalls.", "لا توجد عمليات سحب حالية.")]),
     sec(B("How recalls work", "كيف يتم السحب"), [B("If a batch has a problem we contact everyone who bought it, list it here with the batch number, and tell the regulator.", "إن وُجدت مشكلة في تشغيلة نتواصل مع كل من اشتراها، وندرجها هنا برقمها، ونبلغ الجهة التنظيمية.")])])
PROSE["complaints"] = legal("Complaints", "الشكاوى", "How to complain about a product, an order, a consultation or something on this site.", "كيف تقدّم شكوى بشأن منتج أو طلب أو استشارة أو محتوى في هذا الموقع.",
    [sec(B("How to complain", "كيف تشتكي"), [B("Use the contact form and choose “Complaint”. We acknowledge within 2 working days and aim to resolve within 20.", "استخدم نموذج التواصل واختر «شكوى»، ونؤكد الاستلام خلال يومي عمل ونسعى للحل خلال 20 يومًا.")]),
     sec(B("Clinical complaints", "الشكاوى السريرية"), [B("Complaints about care are reviewed by the clinical lead, separately from shop complaints.", "يراجع القائدُ السريري الشكاوى المتعلقة بالرعاية بمعزل عن شكاوى المتجر.")]),
     sec(B("If you are not satisfied", "إن لم تكن راضيًا"), [B("You can contact the relevant regulator in your country. In Saudi Arabia, that is the Ministry of Health for clinical care and the SFDA for products.", "يمكنك التواصل مع الجهة التنظيمية المختصة في بلدك، وفي السعودية هي وزارة الصحة للرعاية السريرية والهيئة العامة للغذاء والدواء للمنتجات.")])])

LEGAL_KEYS = ["privacy", "terms", "accessibility", "cookies", "medical-disclaimer", "refunds", "recalls", "complaints"]

# ----------------------------------------------------------------- Articles
def A(slug, series, title, dek, body, topic=None):
    return dict(slug=slug, series=series, title=title, dek=dek, body=body, topic=topic)

SERIES = {
    "hadith-of-health": B("Hadith of Health", "حديث في الصحة"),
    "foods-explained": B("Prophetic Foods Explained", "الأطعمة النبوية"),
    "science-sunnah": B("Science and Sunnah", "العلم والسنة"),
    "interviews": B("Practitioner interviews", "حوارات مع الممارسين"),
}

ARTICLES = [
    A("black-seed-research", "science-sunnah", B("Black seed: what the research shows, and what it doesn’t", "الحبة السوداء: ما تُظهره الأبحاث وما لا تُظهره"),
      B("A plain guide to the studies, from blood sugar to inflammation, and where they fall short.", "دليل مبسّط للدراسات، من سكر الدم إلى الالتهاب، ومواطن قصورها."),
      [sec(B("Lots of studies, few answers", "دراسات كثيرة وإجابات قليلة"), [B("Black seed is one of the most studied traditional foods. But most trials are small, short and use different doses, which makes it hard to say what works for whom.", "الحبة السوداء من أكثر الأطعمة التقليدية دراسةً، لكن معظم التجارب صغيرة وقصيرة وتستخدم جرعات مختلفة، ما يصعّب معرفة ما ينفع ولمن.")]),
       sec(B("Where results look promising", "حيث تبدو النتائج واعدة"), [B("Several trials report small improvements in blood sugar and cholesterol. We rate this evidence as low certainty.", "تشير عدة تجارب إلى تحسّن طفيف في سكر الدم والكوليسترول، ونقيّم هذا الدليل بأنه منخفض اليقين.")]),
       sec(B("What this means for you", "ماذا يعني هذا لك"), [B("Enjoy black seed in food. If you are thinking of oil or capsules alongside medicines, talk to a clinician first.", "استمتع بالحبة السوداء في طعامك، وإن كنت تفكر في الزيت أو الكبسولات مع أدويتك فاستشر الطبيب أولًا.")])], "black-seed"),
    A("honey-certificate", "foods-explained", B("How to read a honey lab certificate", "كيف تقرأ الشهادة المخبرية للعسل"),
      B("Moisture, HMF and pollen counts: what the numbers tell you about the jar.", "الرطوبة و HMF وعدد حبوب اللقاح: ما الذي تخبرك به الأرقام عن العبوة."),
      [sec(B("Moisture", "الرطوبة"), [B("Good honey usually has less than 20% water. Higher moisture can mean it was harvested too early and may ferment.", "يحتوي العسل الجيد عادةً على أقل من 20% ماء، وارتفاع الرطوبة قد يعني جنيه مبكرًا واحتمال تخمّره.")]),
       sec(B("HMF", "HMF"), [B("HMF rises when honey is heated or stored for a long time. International standards set an upper limit, often 40 mg/kg.", "يرتفع HMF عند تسخين العسل أو تخزينه طويلًا، وتضع المعايير الدولية حدًّا أعلى له، غالبًا 40 ملغ/كغ.")]),
       sec(B("Pollen analysis", "تحليل حبوب اللقاح"), [B("Shows which flowers the bees visited, and helps confirm labels like “sidr”.", "يُظهر الأزهار التي زارها النحل، ويساعد على تأكيد تسميات مثل «سدر».")])], "honey"),
    A("hijama-who-should-not", "hadith-of-health", B("Hijama: who should not have it", "الحجامة: مَن لا ينبغي له إجراؤها"),
      B("Blood thinners, anaemia, pregnancy and other reasons a practitioner may say no.", "مميّعات الدم وفقر الدم والحمل، وأسباب أخرى قد تجعل الممارس يعتذر."),
      [sec(B("A Sunnah practice with real risks", "سنّة لها مخاطر حقيقية"), [B("Hijama is named in an authentic narration, but it is still a procedure that breaks the skin.", "ورد ذكر الحجامة في حديث صحيح، لكنها تبقى إجراءً يجرح الجلد.")]),
       sec(B("Who should not have it", "مَن لا ينبغي له إجراؤها"), [], [B("People on blood thinners", "متناولو مميّعات الدم"), B("People with anaemia", "مرضى فقر الدم"), B("Pregnant women", "الحوامل"), B("Children", "الأطفال")]),
       sec(B("Ask for a screening first", "اطلب فحصًا أولًا"), [B("Our suitability screening checks your history and medicines before any procedure is booked.", "يتحقق فحص الملاءمة لدينا من تاريخك وأدويتك قبل حجز أي إجراء.")])], "hijama"),
    A("hajj-heat", "interviews", B("Staying safe in the heat during Hajj", "السلامة من الحرارة أثناء الحج"),
      B("A clinician explains the early signs of heat illness and what to do.", "طبيب يشرح العلامات المبكرة للإجهاد الحراري وما يجب فعله."),
      [sec(B("Know the early signs", "اعرف العلامات المبكرة"), [B("Headache, dizziness, heavy sweating and cramps are warning signs. Stop, find shade and drink water.", "الصداع والدوار والتعرّق الغزير والتشنجات علامات إنذار، فتوقف وابحث عن الظل واشرب الماء.")]),
       sec(B("When it is an emergency", "متى تكون حالة طارئة"), [B("Hot, dry skin, confusion or fainting can be heatstroke. Call for help immediately.", "الجلد الحار الجاف أو التشوّش أو الإغماء قد يكون ضربة شمس، فاطلب المساعدة فورًا.")])], "zamzam"),
]
ARTICLE_BY_SLUG = {a["slug"]: a for a in ARTICLES}

FAQS = [
    dict(q=B("Are the products on this site medicines?", "هل المنتجات في هذا الموقع أدوية؟"), a=B("No. Our products are sold as foods, cosmetics or, once approved, supplements. None are sold as cures.", "لا. تُباع منتجاتنا أغذيةً أو مستحضرات تجميل أو مكمّلات بعد اعتمادها، ولا يُباع أيٌّ منها علاجًا شافيًا.")),
    dict(q=B("Who checks the hadith on this site?", "مَن يتحقق من الأحاديث في هذا الموقع؟"), a=B("Our scholarly panel checks every Qur’an and hadith reference against the printed collections before it is published.", "يطابق مجلسنا الشرعي كل مرجع قرآني وحديثي مع المصادر المطبوعة قبل نشره.")),
    dict(q=B("Can I book an online consultation from any country?", "هل يمكنني حجز استشارة عن بُعد من أي دولة؟"), a=B("Only from countries where one of our clinicians is licensed. The booking page checks this for you.", "فقط من الدول التي لدى أحد أطبائنا ترخيص فيها، وتتحقق صفحة الحجز من ذلك.")),
    dict(q=B("Is my health information shared with the shop?", "هل تُشارك معلوماتي الصحية مع المتجر؟"), a=B("No. Health records are kept separately and only your clinicians can see them.", "لا. تُحفظ السجلات الصحية منفصلة ولا يطّلع عليها إلا أطباؤك.")),
    dict(q=B("Where do you ship?", "إلى أين تشحنون؟"), a=B("Saudi Arabia, other GCC countries, the UK and Nigeria. Some products have extra limits.", "إلى السعودية ودول الخليج الأخرى والمملكة المتحدة ونيجيريا، ولبعض المنتجات قيود إضافية.")),
    dict(q=B("Is the Centre open?", "هل المركز مفتوح؟"), a=B("Not yet. We will publish the address once the centre is licensed.", "ليس بعد. سننشر العنوان بعد ترخيص المركز.")),
]

VIDEOS = [
    dict(title=B("What is talbinah and how do you make it?", "ما التلبينة وكيف تُحضَّر؟"), dur="6:20", series="foods-explained"),
    dict(title=B("Reading a hadith reference: collection, number and grading", "قراءة مرجع الحديث: المصدر والرقم والدرجة"), dur="8:45", series="hadith-of-health"),
    dict(title=B("Black seed and your medicines", "الحبة السوداء وأدويتك"), dur="5:10", series="science-sunnah"),
    dict(title=B("Preparing your health for Umrah", "استعد صحيًا للعمرة"), dur="9:30", series="interviews"),
]
COURSES = [
    dict(slug="foundations", title=B("Foundations of Prophetic medicine", "أسس الطب النبوي"), lessons=8, hours=4, level=B("Beginner", "مبتدئ"),
         desc=B("Sources, history and how to read evidence, for anyone new to the subject.", "المصادر والتاريخ وكيفية قراءة الأدلة، لكل مبتدئ في الموضوع.")),
    dict(slug="hadith-sources", title=B("Reading hadith sources", "قراءة مصادر الحديث"), lessons=6, hours=3, level=B("Intermediate", "متوسط"),
         desc=B("Collections, narrators and grading explained for non-specialists.", "شرح المصادر والرواة ودرجات الحديث لغير المتخصصين.")),
    dict(slug="clinicians", title=B("Traditional remedies for clinicians", "العلاجات التقليدية للأطباء"), lessons=5, hours=3, level=B("Professional", "مهني"),
         desc=B("Interactions, adulteration and how to talk to patients about remedies.", "التداخلات والغش وكيفية الحديث مع المرضى عن العلاجات.")),
]
EVENTS = [
    dict(title=B("Webinar: Eating the Sunnah way with diabetes", "ندوة: الأكل على السنة مع مرض السكري"), when=B("Online. Date to be announced", "عن بُعد. يُعلن الموعد قريبًا")),
    dict(title=B("Workshop: Preparing for Hajj with a long-term condition", "ورشة: الاستعداد للحج مع حالة مزمنة"), when=B("In person. Date to be announced", "حضوري. يُعلن الموعد قريبًا")),
]

# ---- dates and sources for existing articles
_ARTICLE_META = {
    "black-seed-research": dict(date="2026-11-04", refs=["study:black-seed-glycaemic-control-2019", "study:black-seed-lipids-2016", "entry:bukhari-5688"]),
    "honey-certificate": dict(date="2026-11-06", refs=["entry:quran-16-69"]),
    "hijama-who-should-not": dict(date="2026-11-09", refs=["study:cupping-review-2012", "entry:bukhari-5680", "entry:bukhari-5696"]),
    "hajj-heat": dict(date="2026-11-11", refs=[]),
}
for _a in ARTICLES:
    _a.update(_ARTICLE_META.get(_a["slug"], {}))

def A2(slug, series, title, dek, body, topic, date, refs):
    d = A(slug, series, title, dek, body, topic); d.update(date=date, refs=refs); return d

ARTICLES += [
    A2("honey-for-coughs", "science-sunnah", B("Honey for coughs: what the Cochrane review found", "العسل للسعال: ما توصلت إليه مراجعة كوكرين"),
       B("Honey probably eases children’s night-time cough. Here is how much, for whom, and when to see a doctor.", "يُرجّح أن العسل يخفف سعال الأطفال الليلي. إليك المقدار ومن يناسبه ومتى تراجع الطبيب."),
       [sec(B("What the evidence says", "ما تقوله الأدلة"), [B("A Cochrane review found honey probably relieves cough and improves sleep better than no treatment in children over one year, and may work about as well as common cough medicines. A 2021 review of adults and children reached a similar view.", "وجدت مراجعة كوكرين أن العسل يُرجّح أن يخفف السعال ويحسّن النوم أكثر من عدم العلاج عند الأطفال فوق سنة، وقد يعادل أدوية السعال الشائعة. وخلصت مراجعة عام 2021 على البالغين والأطفال إلى نتيجة مشابهة.")]),
        sec(B("How to use it", "كيف تستخدمه"), [B("Most studies gave half to two teaspoons before bed. Plain honey in warm water or on a spoon both work.", "أعطت معظم الدراسات من نصف ملعقة إلى ملعقتين صغيرتين قبل النوم، ويصلح العسل وحده بالملعقة أو مذابًا في ماء دافئ.")],
            [B("Never give honey to babies under 12 months: it can cause infant botulism", "لا تعطِ العسل أبدًا لرضيع دون 12 شهرًا لخطر التسمم الوشيقي"), B("Count it as sugar if you or your child has diabetes", "احتسبه سكرًا إن كنت أو طفلك مصابًا بالسكري"), B("Brush teeth afterwards", "نظّف الأسنان بعده")]),
        sec(B("When honey is not enough", "متى لا يكفي العسل"), [B("See a doctor for breathing difficulty, a cough lasting three weeks, or a baby under three months with a fever.", "راجع الطبيب عند صعوبة التنفس، أو سعال يستمر ثلاثة أسابيع، أو حمّى لدى رضيع دون ثلاثة أشهر.")])],
       "honey", "2026-11-12", ["study:honey-cough-children-2018", "study:honey-urti-2021", "entry:quran-16-69", "entry:bukhari-5684"]),
    A2("talbinah-grief", "hadith-of-health", B("Talbinah: the barley dish for the sick and the grieving", "التلبينة: حساء الشعير للمريض والمحزون"),
       B("What ‘Aishah’s advice meant, what barley does for cholesterol, and how to make it at home.", "ما معنى وصية عائشة، وما أثر الشعير في الكوليسترول، وكيف تُعدّ في البيت."),
       [sec(B("The narration", "الحديث"), [B("In Sahih al-Bukhari 5689, ‘Aishah recommended talbinah for the sick and for families grieving a death, reporting that the Prophet ﷺ said it comforts the heart of the patient and takes away some sorrow.", "في صحيح البخاري 5689 كانت عائشة توصي بالتلبينة للمريض وللمحزون على ميّت، وتروي أن النبي ﷺ قال إنها تُجِمّ فؤاد المريض وتذهب ببعض الحزن.")]),
        sec(B("What modern research adds", "ما تضيفه الأبحاث الحديثة"), [B("Barley is rich in beta-glucan, a soluble fibre. A meta-analysis of 11 trials found barley lowered LDL cholesterol modestly. Research on mood is limited, so we do not claim talbinah treats depression.", "الشعير غني بالبيتا غلوكان، وهي ألياف قابلة للذوبان، ووجد تحليل تجميعي لـ 11 تجربة أن الشعير يخفض الكوليسترول الضار بدرجة متواضعة. أما الأبحاث على المزاج فمحدودة، فلا نزعم أن التلبينة تعالج الاكتئاب.")]),
        sec(B("A gentle food for hard days", "طعامٌ لطيف للأيام الصعبة"), [B("When someone is unwell or grieving, a warm, easy meal matters. If low mood lasts for weeks, please speak to a clinician as well.", "حين يمرض أحد أو يحزن، فللوجبة الدافئة السهلة أثرها. وإن طال الحزن أسابيع فتحدّث إلى طبيب أيضًا.")])],
       "talbinah", "2026-11-13", ["entry:bukhari-5689", "study:barley-beta-glucan-2010"]),
    A2("dates-and-diabetes", "foods-explained", B("Can I eat dates if I have diabetes?", "هل يمكنني أكل التمر إن كنت مصابًا بالسكري؟"),
       B("Dates have a low-to-medium glycaemic index. The answer is about how many, and when.", "للتمر مؤشر جلايسيمي منخفض إلى متوسط، والجواب يتعلق بالكمية والتوقيت."),
       [sec(B("What the numbers say", "ما تقوله الأرقام"), [B("A UAE study measured five date varieties in people with and without type 2 diabetes. The glycaemic index was about 46 to 55, which is low to medium, and similar in both groups.", "قاست دراسة إماراتية خمسة أصناف من التمر لدى أشخاص مصابين بالسكري وغير مصابين، فكان المؤشر الجلايسيمي بين 46 و55 تقريبًا، أي منخفضًا إلى متوسط، ومتقاربًا في المجموعتين.")]),
        sec(B("Practical tips", "نصائح عملية"), [], [B("Count dates as carbohydrate: two or three dates are roughly one fruit portion", "احسب التمر ضمن الكربوهيدرات؛ فتمرتان أو ثلاث تعادل حصة فاكهة تقريبًا"), B("Eat them with a meal, or with nuts or yoghurt, not alone", "كُله مع وجبة أو مع المكسرات أو اللبن، لا منفردًا"), B("In Ramadan, break the fast with one to three dates and water, then a balanced meal", "في رمضان أفطر على تمرة إلى ثلاث وماء، ثم وجبة متوازنة"), B("Check your glucose to see your own response", "افحص السكر لتعرف استجابتك الخاصة")]),
        sec(B("Ajwa and the Sunnah", "العجوة والسنة"), [B("The narration about seven ‘Ajwa dates (Sahih al-Bukhari 5445) is a matter of faith and blessing. It does not change the carbohydrate in the dates, so the same counting applies.", "حديث سبع تمرات العجوة (صحيح البخاري 5445) من باب الإيمان والبركة، ولا يغيّر كمية الكربوهيدرات في التمر، فينطبق عليه الحساب نفسه.")])],
       "dates", "2026-11-14", ["study:dates-glycaemic-index-2011", "entry:bukhari-5445"]),
    A2("olive-oil-heart", "science-sunnah", B("Olive oil and the heart: what PREDIMED showed", "زيت الزيتون والقلب: ما أظهرته دراسة بريديميد"),
       B("One of the largest diet trials found fewer heart attacks and strokes with extra-virgin olive oil. Here is what it does and does not mean.", "وجدت إحدى أكبر تجارب التغذية انخفاضًا في النوبات القلبية والسكتات مع زيت الزيتون البكر الممتاز. إليك ما تعنيه وما لا تعنيه."),
       [sec(B("The trial", "التجربة"), [B("PREDIMED followed 7,447 Spanish adults at high heart risk for nearly five years. Those given a Mediterranean diet with extra-virgin olive oil had about 30% fewer heart attacks, strokes and heart deaths than those told to cut fat.", "تابعت دراسة بريديميد 7447 بالغًا إسبانيًا معرّضين لخطر قلبي مرتفع قرابة خمس سنوات، فكانت النوبات القلبية والسكتات والوفيات القلبية أقل بنحو 30% لدى من اتبعوا النظام المتوسطي مع زيت الزيتون البكر مقارنةً بمن نُصحوا بتقليل الدهون.")]),
        sec(B("The caveats", "التحفظات"), [B("The original 2013 paper was retracted for randomisation problems and republished in 2018 after reanalysis. The benefit came from the whole diet, not from adding oil on top of a poor one.", "سُحبت الورقة الأصلية عام 2013 لمشكلات في التوزيع العشوائي وأُعيد نشرها عام 2018 بعد إعادة التحليل، والفائدة جاءت من النظام كله لا من إضافة الزيت إلى نظام سيئ.")]),
        sec(B("In your kitchen", "في مطبخك"), [], [B("Use extra-virgin olive oil instead of butter, ghee or other fats, not as well as them", "استخدم زيت الزيتون البكر بدل الزبدة أو السمن أو غيرها، لا إضافةً إليها"), B("It is still calorie-dense: about 120 kcal per tablespoon", "يبقى غنيًا بالسعرات: نحو 120 سعرة في الملعقة الكبيرة"), B("Store it away from light and heat", "احفظه بعيدًا عن الضوء والحرارة")])],
       "olive-oil", "2026-11-15", ["study:predimed-olive-oil-2018", "entry:tirmidhi-1851", "entry:quran-23-20"]),
    A2("qust-safety", "foods-explained", B("Qust al-Hindi: what to know before you buy", "القسط الهندي: ما يجب معرفته قبل الشراء"),
       B("A remedy named in the Sunnah, a plant that is easy to fake, and why identification matters.", "علاجٌ ورد في السنة، ونباتٌ يسهل غشّه، ولماذا يهمّ التحقق من هويته."),
       [sec(B("In the Sunnah", "في السنة"), [B("Sahih al-Bukhari 5692 and 5696 mention the Indian and sea qust (costus). Scholars generally identify it with the root of Saussurea costus.", "يذكر صحيح البخاري 5692 و5696 القسط الهندي والبحري، ويرى العلماء عمومًا أنه جذر نبات السوسوريا كوستس.")]),
        sec(B("The safety problem", "مشكلة السلامة"), [B("Saussurea costus is a protected species, and products sold as costus have been mislabelled. Some substitutes come from Aristolochia plants, which contain aristolochic acid, a cause of kidney failure and cancer.", "السوسوريا كوستس نوعٌ محمي، وقد بيعت منتجات باسمه وهي مغشوشة، وبعض البدائل من نباتات الأرسطولوخيا التي تحتوي حمض الأرسطولوخيك المسبب للفشل الكلوي والسرطان.")]),
        sec(B("Our position", "موقفنا"), [B("We do not sell qust until a supplier can prove the species with laboratory identification and the product is authorised. Do not swallow costus powders or oils from unknown sources.", "لا نبيع القسط حتى يثبت المورد هوية النبات بفحص مخبري ويُعتمد المنتج. ولا تبتلع مساحيق أو زيوت القسط مجهولة المصدر.")])],
       "qust-al-hindi", "2026-11-16", ["entry:bukhari-5692", "entry:bukhari-5696"]),
    A2("senna-safely", "foods-explained", B("Senna: a strong laxative to use carefully", "السنا: مليّن قوي يُستخدم بحذر"),
       B("Senna works, which is exactly why it needs limits.", "السنا فعّال، ولهذا بالذات يحتاج إلى ضوابط."),
       [sec(B("How it works", "كيف يعمل"), [B("Senna contains sennosides, which stimulate the bowel. It is a licensed over-the-counter medicine in many countries for occasional constipation.", "يحتوي السنا على السينوسيدات التي تنبّه الأمعاء، وهو دواء مرخّص دون وصفة في دول كثيرة للإمساك العارض.")]),
        sec(B("Limits", "الضوابط"), [], [B("Short-term use only, usually no more than a week without advice", "للاستخدام القصير فقط، وغالبًا لا يتجاوز أسبوعًا دون استشارة"), B("Not for children under 12, or in pregnancy, without a doctor", "لا يُعطى لمن دون 12 عامًا أو في الحمل دون طبيب"), B("Avoid with bowel blockage, severe tummy pain, or inflammatory bowel disease", "يُتجنّب مع انسداد الأمعاء أو ألم البطن الشديد أو التهاب الأمعاء"), B("Long-term use can cause low potassium and dependence", "قد يسبب الاستخدام الطويل نقص البوتاسيوم والاعتماد عليه")]),
        sec(B("Try first", "جرّب أولًا"), [B("More water, fibre from figs, dates and barley, and daily movement. If constipation is new and you are over 50, see a doctor.", "مزيدًا من الماء والألياف من التين والتمر والشعير والحركة اليومية. وإن كان الإمساك جديدًا وعمرك فوق الخمسين فراجع الطبيب.")])],
       "senna", "2026-11-17", []),
    A2("zamzam-facts", "hadith-of-health", B("Zamzam water: blessing, quality and bringing it home", "ماء زمزم: البركة والجودة وحمله إلى البلد"),
       B("Where Zamzam comes from, how it is tested, and the rules on carrying and selling it.", "من أين يأتي ماء زمزم، وكيف يُفحص، وما ضوابط حمله وبيعه."),
       [sec(B("Its place in Islam", "مكانته في الإسلام"), [B("Zamzam is honoured as blessed water linked to Hajar and Isma‘il. Pilgrims drink it and carry it home as a gift.", "ماء زمزم مبارك يرتبط بهاجر وإسماعيل عليهما السلام، يشربه الحجاج ويحملونه هديةً إلى بلدانهم.")]),
        sec(B("Quality", "الجودة"), [B("In Saudi Arabia, Zamzam is drawn, treated and bottled under official supervision. Water sold as Zamzam outside these channels may be fake or contaminated.", "يُستخرج ماء زمزم ويُعالج ويُعبّأ في السعودية تحت إشراف رسمي، وقد يكون ما يُباع خارج هذه القنوات مغشوشًا أو ملوثًا.")]),
        sec(B("What we sell", "ما نبيعه"), [B("We list Zamzam only where it is legally authorised and sourced through official distribution. It is water, not a medicine: do not stop treatment in its place.", "لا نعرض ماء زمزم إلا حيث يُسمح بذلك قانونيًا ومن قنوات التوزيع الرسمية. وهو ماء لا دواء، فلا تترك العلاج بسببه.")])],
       "zamzam", "2026-11-17", []),
    A2("research-update-nov-2026", "science-sunnah", B("Research update: what we reviewed this month", "تحديث بحثي: ما راجعناه هذا الشهر"),
       B("Eight studies added to our evidence library, and how they changed our ratings.", "ثماني دراسات أُضيفت إلى مكتبة الأدلة، وكيف غيّرت تقييماتنا."),
       [sec(B("New in the library", "جديد المكتبة"), [B("This month our medical editor summarised eight published studies on black seed, honey, dates, olive oil, barley and cupping. Each has its own page with the citation, who was studied, the limits, and our certainty rating.", "لخّص المحرر الطبي هذا الشهر ثماني دراسات منشورة عن الحبة السوداء والعسل والتمر وزيت الزيتون والشعير والحجامة، ولكلٍّ منها صفحة فيها المرجع ومن شملتهم الدراسة وحدودها وتقييمنا لدرجة اليقين.")]),
        sec(B("What changed", "ما الذي تغيّر"), [], [B("Honey for children’s cough: moderate certainty", "العسل لسعال الأطفال: يقين متوسط"), B("Olive oil within a Mediterranean diet: moderate certainty for heart events", "زيت الزيتون ضمن النظام المتوسطي: يقين متوسط لأحداث القلب"), B("Black seed for blood sugar and cholesterol: still low certainty", "الحبة السوداء للسكر والكوليسترول: يقين منخفض بعد"), B("Cupping for any condition: very low certainty", "الحجامة لأي حالة: يقين منخفض جدًا")]),
        sec(B("Suggest a study", "اقترح دراسة"), [B("If you know of a study we should review, send it through our research enquiry form.", "إن كنت تعرف دراسة ينبغي مراجعتها فأرسلها عبر نموذج استفسارات البحث.")])],
       None, "2026-11-18", ["study:black-seed-glycaemic-control-2019", "study:honey-cough-children-2018", "study:predimed-olive-oil-2018", "study:cupping-review-2012"]),
]
