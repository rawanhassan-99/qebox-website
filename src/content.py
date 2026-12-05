"""All site copy, in Arabic and English.

Every fact here comes from the old website (web.qebox.app), the new app
screens, or the QEBOX dashboard. Edit text here, then run build.py.
"""

# ---------- Facts shared by both languages ----------
SITE_URL = "https://rawanhassan-99.github.io/qebox-website"  # live address: canonical URLs, sitemap and the QR code. Change it if you connect your own domain.
IOS_URL = "https://apps.apple.com/app/id6444313828"
ANDROID_URL = "https://play.google.com/store/apps/details?id=com.qebox"
HOTLINE = "15448"
WHATSAPP = "201024695239"
WHATSAPP_DISPLAY = "01024695239"
EMAIL = "qeboxwholesaler@gmail.com"
FACEBOOK = "https://www.facebook.com/Qeboxwholesaler"
INSTAGRAM = "https://www.instagram.com/qebox22"
YEAR = 2026
POSTAL_CODE = "5450008"
# Wingate branch (Google Maps listing: "Qebox market, ٦ شارع تكلا بك, ADH Dhahereyah WA Izbat as Safih, El Raml 1, Alexandria Governorate 5450008").
# Used by the hero "Our branch in Wingate" button and the footer directions link.
BRANCH_MAP_URL = "https://www.google.com/maps/dir/?api=1&destination=Qebox%20market%2C%20%D9%A6%20%D8%B4%D8%A7%D8%B1%D8%B9%20%D8%AA%D9%83%D9%84%D8%A7%20%D8%A8%D9%83%2C%20ADH%20Dhahereyah%20WA%20Izbat%20as%20Safih%2C%20El%20Raml%201%2C%20Alexandria%20Governorate%205450008"

# Category tiles: image key, Arabic, English, tile colours (top, bottom) sampled from the app.
# Images in static/assets/img/cats/<key>.webp are transparent cut-outs, so labels stay real text
# in both languages. The grid ends with a "+" tile that sends people to the app for the rest.
CATEGORIES = [
    ("produce", "الخضروات والفاكهة", "Fruits & Vegetables", "#E8742E", "#C65517"),
    ("dairy", "الألبان والبيض وبقالة", "Dairy, Eggs & Grocery", "#4A8A82", "#30685E"),
    ("meat", "لحوم طازجة ومجمدات", "Fresh & Frozen Meat", "#CC8049", "#AC5F30"),
    ("bakery", "المخبوزات", "Bakery", "#6575C6", "#4958A5"),
    ("rice", "أرز ومكرونة وأخرى", "Rice, Pasta & More", "#4A8A7E", "#30685E"),
    ("cooking", "مستلزمات الطبخ", "Cooking Essentials", "#C54A40", "#9D2F27"),
    ("spices", "توابل وخلطات", "Spices & Mixes", "#E8742E", "#C65615"),
    ("hotdrinks", "مشروبات ساخنة", "Hot Drinks", "#3D7DB3", "#275B87"),
    ("snacks", "سناكس وحلويات", "Snacks & Sweets", "#B66283", "#9A4A67"),
    ("personal", "العناية الشخصية", "Personal Care", "#9570A1", "#795183"),
    ("household", "العناية بالمنزل والمنظفات", "Household & Cleaning", "#6878C8", "#4C58A6"),
]

# The first six tiles of the app's home screen (labels as the app shows them), for the
# "Shop by category" preview in the app section. Colours sampled from the app.
APP_CATEGORIES = [
    ("games", "ألعاب وخردوات", "Games & Scraps", "#5E985B", "#3B723B"),
    ("pets", "حيوانات أليفة", "Pets", "#ECB453", "#DC9627"),
    ("offers", "عروض كيبوكس", "Qebox Offers", "#C9804D", "#AC602F"),
    ("school", "أدوات مكتبية و ألعاب", "School Supplies & Games", "#C3574D", "#A02D2A"),
    ("produce", "الخضروات والفاكهة", "Fruits & Vegetables", "#4D7FB2", "#2A5987"),
    ("tissues", "الورقيات", "Tissues", "#E57938", "#B9480C"),
]

# Delivery zones (from the QEBOX dashboard, Area Configuration > Zones): English, Arabic
AREAS = [
    ("Alex West Compound", "كمبوند أليكس ويست"), ("Al Hadrah Qebli", "الحضرة قبلي"), ("Amreya", "العامرية"),
    ("Anfoushi", "الأنفوشي"), ("Asafra", "العصافرة"), ("Azarita", "الأزاريطة"), ("Bahary", "بحري"),
    ("Bakos", "باكوس"), ("Bolkly", "بولكلي"), ("Camp Chezar", "كامب شيزار"), ("Cleopatra", "كليوباترا"),
    ("Dekhela", "الدخيلة"), ("El Atareen", "العطارين"), ("El Gomrok", "الجمرك"), ("El Ibrahimiya", "الإبراهيمية"),
    ("El Labban", "اللبان"), ("El Maamora", "المعمورة"), ("El Maamora Beach", "شاطئ المعمورة"),
    ("El Mandara", "المندرة"), ("El Manshiyya", "المنشية"), ("El Max", "المكس"), ("El Qabary", "القباري"),
    ("El Saraya", "السرايا"), ("El Soyof", "السيوف"), ("Fleming", "فلمنج"), ("Gianaclis", "جناكليس"),
    ("Glim", "جليم"), ("Jewar Compound", "كمبوند جوار"), ("Kafr Abdu", "كفر عبده"), ("Karmoz", "كرموز"),
    ("King Mariut", "كينج مريوط"), ("Kom El Deka", "كوم الدكة"), ("Louran", "لوران"),
    ("Mahatet El Raml", "محطة الرمل"), ("Miami", "ميامي"), ("Moharam Bek", "محرم بك"), ("Montaza", "المنتزه"),
    ("Mostafa Kamal", "مصطفى كامل"), ("Roshdy", "رشدي"), ("Saba Pasha", "سابا باشا"),
    ("San Stefano", "سان ستيفانو"), ("Shatby", "الشاطبي"), ("Shods", "شدس"), ("Sidi Bishr", "سيدي بشر"),
    ("Sidi Gaber", "سيدي جابر"), ("Smouha", "سموحة"), ("Sporting", "سبورتنج"), ("Stanley", "ستانلي"),
    ("Tharwat", "ثروت"), ("Victoria", "فيكتوريا"), ("Wardeyan", "الورديان"), ("Zezenia", "زيزينيا"),
]

# Area names the app mock-up's "Delivering to" pill cycles through (English names from AREAS).
ROTATE_AREAS = ["Smouha", "Sidi Bishr", "Stanley", "Miami", "Montaza", "Sporting"]

ICONS = {  # inline stroke icons on a 24x24 grid, drawn with currentColor (1.75 stroke)
    "phone": '<rect x="5" y="2" width="14" height="20" rx="3"/><path d="M11 18h2"/>',
    "clock": '<circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3.5 2"/>',
    "check": '<path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.6 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "tag": '<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4z"/><circle cx="7.5" cy="7.5" r="1.2"/>',
    "truck": '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.6a1 1 0 0 0-.2-.6l-3.5-4.4a1 1 0 0 0-.8-.4H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>',
    "headset": '<path d="M3 11h3a2 2 0 0 1 2 2v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-5a9 9 0 0 1 18 0v5a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3"/><path d="M21 16v2a4 4 0 0 1-4 4h-5"/>',
    "search": '<circle cx="11" cy="11" r="7.5"/><path d="m20.5 20.5-4.2-4.2"/>',
    "sparkles": '<path d="M10 3l2.2 6.8L19 12l-6.8 2.2L10 21l-2.2-6.8L1 12l6.8-2.2L10 3ZM19 3v6m-3-3h6"/>',
    "route": '<circle cx="6" cy="19" r="2.5"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="2.5"/>',
    "pin": '<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>',
    "coin": '<circle cx="8" cy="8" r="6"/><path d="M18.1 10.4A6 6 0 1 1 10.3 18"/><path d="M7 6h1v4"/><path d="m16.7 13.9.7.7-2.8 2.8"/>',
    "heart": '<path d="M19 14c1.5-1.5 3-3.2 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.8 0-3 .5-4.5 2-1.5-1.5-2.7-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4 3 5.5l7 7z"/>',
    "globe": '<circle cx="12" cy="12" r="9.5"/><path d="M12 2.5a14.5 14.5 0 0 0 0 19 14.5 14.5 0 0 0 0-19M2.5 12h19"/>',
    "gift": '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"/><path d="M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
    "chevron": '<path d="m6 9 6 6 6-6"/>',
    "plus": '<path d="M5 12h14M12 5v14"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "call": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2.5"/><path d="m22 7-9 5.7a2 2 0 0 1-2 0L2 7"/>',
}

T = {
"ar": {
  "lang": "ar", "dir": "rtl", "locale": "ar_EG", "other": "en", "other_label": "English", "other_short": "EN",
  "title": "كيبوكس ماركت | سوبر ماركت أونلاين وتوصيل البقالة في الإسكندرية",
  "description": "كيبوكس تطبيق سوبر ماركت في الإسكندرية: بقالة وخضار وفاكهة ولحوم وألبان ومنظفات، بأسعار تنافسية وعروض مستمرة وتوصيل لحد باب بيتك.",
  "privacy_desc": "سياسة الخصوصية في كيبوكس ماركت: إزاي بنحمي معلوماتك الشخصية وبنستخدمها.",
  "returns_desc": "سياسة الاستبدال والاسترجاع في كيبوكس ماركت: تواصل مع خدمة العملاء خلال 24 ساعة من استلام طلبك.",
  "brand": "كيبوكس ماركت", "skip": "تخطَّ إلى المحتوى",
  "nav": [("#about", "من نحن"), ("#why", "ليه كيبوكس"), ("#categories", "الأقسام"), ("#areas", "مناطق التوصيل"), ("#contact", "الخط الساخن 15448")],
  "home": "الرئيسية", "menu": "القائمة", "download": "حمّل التطبيق",
  "hero_kicker": "سوبر ماركت كامل في تطبيق واحد",
  "hero_h1a": "كل احتياجات بيتك،", "hero_h1b": "لحد بابك.",
  "hero_p": "منتجات غذائية وسلع أساسية وخضار وفاكهة طازجة، بأسعار تنافسية وعروض مستمرة، وتوصيل لحد باب البيت في الإسكندرية.",
  "qr_text": "امسح الكود بكاميرا موبايلك، وهيفتح لك المتجر المناسب لجهازك.",
  "qr_alt": "كود QR لتحميل تطبيق كيبوكس",
  "hero_delivery": "توصيل لكل أنحاء الإسكندرية",
  "store_ios_small": "حمّله من", "store_android_small": "احصل عليه من",
  "shot_cats_alt": "شاشة الأقسام في تطبيق كيبوكس", "shot_track_alt": "شاشة تتبّع الطلب في تطبيق كيبوكس",
  "not_found_title": "الصفحة مش موجودة | كيبوكس ماركت", "not_found_h": "الصفحة دي مش موجودة", "not_found_p": "يمكن الرابط اتغيّر أو اتكتب غلط.",
  "why_kicker": "ليه كيبوكس؟", "why_h2": "تجربة تسوّق أسهل، أسرع، وأوفر",
  "why": [
    ("phone", "كل احتياجاتك في تطبيق واحد", "بقالة وألبان ولحوم وخضار وعناية شخصية ومنظفات، كلها في مكان واحد سهل الاستخدام."),
    ("clock", "وفّر وقتك ومجهودك", "من غير ما تنزل أو تلف على المحلات، اطلب وأنت في البيت."),
    ("check", "منتجات متنوعة بجودة عالية", "تشكيلة واسعة مختارة بعناية، من الخضار والفاكهة الطازجة للسلع الأساسية."),
    ("tag", "أسعار تنافسية وعروض مستمرة", "عروض متجددة وأكواد خصم ونقاط كيبوكس، كلها جوه التطبيق."),
    ("truck", "توصيل لحد باب البيت", "توصيل سريع أو في ميعاد تختاره، وتتابع طلبك خطوة بخطوة."),
    ("headset", "خدمة عملاء جاهزة تساعدك", "كلمنا على 15448 أو واتساب، أو من «تواصل مع الدعم» جوه التطبيق."),
  ],
  "cats_kicker": "تسوّق حسب القسم", "cats_h2": "كل اللي بيتك محتاجه", "cats_more_tile": "كل الأقسام في التطبيق",
  "how_kicker": "إزاي تطلب من كيبوكس", "how_h2": "خمس خطوات وطلبك عندك",
  "how": [
    ("حمّل التطبيق", "من App Store أو Google Play."),
    ("حدّد عنوانك", "اختار عنوان التوصيل أو احفظ أكتر من عنوان."),
    ("تصفّح المنتجات والعروض", "دوّر بالاسم أو تسوّق حسب القسم."),
    ("أكّد طلبك", "راجع السلة واختار طريقة الدفع."),
    ("استلم لحد بابك", "تابع طلبك من التحضير لحد ما يوصلك."),
  ],
  "app_kicker": "اكتشف تطبيق كيبوكس", "app_h2": "كل اللي تحتاجه عشان تطلب بسهولة",
  "app_categories_caption": "تسوّق حسب القسم.",
  "app_coins_alt": "بطاقة رصيد نقاط كيبوكس",
  "app_coins_label": "نقاط كيبوكس",
  "app_coins_caption": "شوف رصيد كوينز كيبوكس من حسابك.",
  "app": [
    ("sparkles", "مساعد الطلب بالذكاء الاصطناعي", "يساعدك تختار المنتجات وتجهّز طلبك بسهولة."),
    ("coin", "كوينز كيبوكس وبرنامج الولاء", "اجمع كوينز من طلباتك ضمن برنامج الولاء."),
    ("search", "بحث وأقسام واضحة", "دوّر على أي منتج أو تسوّق من أكتر من 20 قسم."),
    ("route", "تتبّع طلبك", "تم الطلب، التحضير، في الطريق، مع ميعاد الوصول المتوقع."),
    ("pin", "عناويني", "احفظ عناوينك وبدّل بينها بسهولة."),
    ("heart", "المفضلة", "احفظ المنتجات اللي بتشتريها دايمًا."),
    ("globe", "عربي وEnglish", "غيّر لغة التطبيق في أي وقت."),
  ],
  "offers_kicker": "عروض كيبوكس", "offers_h2": "عروض جديدة باستمرار",
  "offers_p": "عروض الفلاير، وصفقات Deal El Weekend، وخصومات على منتجات مختارة، وأكواد خصم ونقاط كيبوكس. العروض بتتجدد باستمرار، افتح التطبيق وشوف أحدثها.",
  "offers_cta": "شوف العروض في التطبيق",
  "areas_kicker": "مناطق التوصيل", "areas_h2": "بنوصّل لأكتر من 50 منطقة في الإسكندرية",
  "areas_p": "دي المناطق اللي بنوصّلها. وعند تحديد عنوانك في التطبيق هتعرف على طول إذا كان التوصيل متاح.",
  "areas_none": "منطقتك مش ظاهرة؟ كلّمنا على 15448 ونقولك.", "areas_list_label": "قائمة مناطق التوصيل",
  "areas_pause": "إيقاف الحركة", "areas_play": "تشغيل الحركة",
  "about_kicker": "من نحن", "about_h2": "سوبر ماركت رقمي من 2023",
  "about_p": "كيبوكس تطبيق سوبر ماركت رقمي متكامل انطلق في 2023 عشان يسهّل التسوق اليومي. بنجمع كل احتياجات البيت في مكان واحد، بتشكيلة واسعة من المنتجات الغذائية والسلع الأساسية والخضار والفاكهة الطازجة، مع الالتزام بالجودة وأفضل أسعار السوق.",
  "vision_h": "رؤيتنا", "vision_p": "أن نكون الخيار الأول للأسر اللي بتدوّر على تجربة تسوّق ذكية، موثوقة، سهلة وموفّرة، بتعتمد على التكنولوجيا لتبسيط الحياة اليومية.",
  "mission_h": "رسالتنا", "mission_p": "تجربة تسوّق سهلة وموثوقة من تطبيق واحد، بجودة مضمونة وأسعار تنافسية وعروض مستمرة توفّر وقتك ومجهودك.",
  "faq_h2": "أسئلة شائعة",
  "faq": [
    ("يعني إيه كيبوكس؟", "كيبوكس تطبيق سوبر ماركت رقمي بيجمع كل احتياجات البيت في مكان واحد، من البقالة والخضار والفاكهة للعناية الشخصية والمنظفات، مع توصيل لحد باب البيت في الإسكندرية."),
    ("إزاي أطلب؟", "الطلب من التطبيق بس: حمّل تطبيق كيبوكس، حدّد عنوانك، اختار منتجاتك من الأقسام أو البحث، وأكّد الطلب. تقدر تتابع طلبك من التطبيق لحد ما يوصلك."),
    ("كيبوكس بيوصّل فين؟", "بنوصّل لأكتر من 50 منطقة في الإسكندرية، زي سموحة وسيدي بشر والمنتزه ومحطة الرمل وغيرها. شوف القائمة الكاملة في قسم مناطق التوصيل، أو حدّد عنوانك في التطبيق."),
    ("إيه طرق الدفع المتاحة؟", "تقدر تدفع كاش عند الاستلام أو أونلاين بالكارت من خلال التطبيق."),
    ("أعرف أحدث العروض إزاي؟", "من الصفحة الرئيسية في التطبيق: عروض الفلاير، وDeal El Weekend، وقسم عروض كيبوكس، وأكواد الخصم في حسابك."),
    ("أتواصل مع خدمة العملاء إزاي؟", "اتصل على الخط الساخن 15448، أو كلّمنا واتساب على 01024695239، أو من «تواصل مع الدعم» في التطبيق."),
    ("إيه سياسة الاستبدال والاسترجاع؟", "تواصل مع خدمة العملاء خلال 24 ساعة من استلام الطلب. لازم المنتج يكون غير مستخدم وفي حالته وغلافه الأصلي، مع إثبات الطلب أو الفاتورة. قبول الطلب بيعتمد على حالة المنتج وطبيعة الطلب."),
  ],
  "cta_h2a": "طلبات البيت بقت", "cta_h2b": "أسهل.", "cta_p": "حمّل تطبيق كيبوكس دلوقتي واطلب كل احتياجاتك لحد بابك.",
  "footer_tag": "كل احتياجات بيتك، لحد بابك.",
  "f_links": "روابط سريعة", "f_support": "خدمة العملاء", "f_follow": "تابعنا", "f_app": "حمّل التطبيق",
  "hotline": "الخط الساخن", "whatsapp": "واتساب", "email": "البريد الإلكتروني",
  "address": "6 شارع تكلا بك، الظاهرية، قسم أول الرمل، الإسكندرية",
  "branch_map": "الاتجاهات على خرائط Google", "hero_branch": "فرعنا في ونجت",
  "privacy": "سياسة الخصوصية", "returns": "سياسة الاستبدال والاسترجاع",
  "rights": "كيبوكس ماركت. كل الحقوق محفوظة.", "back_home": "الرجوع للرئيسية",
  "privacy_title": "سياسة الخصوصية | كيبوكس ماركت",
  "privacy_body": [
    "نحن لا نبيع معلوماتك الشخصية ولا نعيرها لأطراف أخرى لأغراض تسويقية بدون موافقة صريحة منك، ويقتصر استخدامنا لمعلوماتك على ما هو منصوص عليه في سياسة الخصوصية.",
    "نحرص على حماية خصوصيتك كمبدأ في غاية الأهمية، وندرك أنك ومعلوماتك من أهم مواردنا. لذلك نخزّن المعلومات ونعالجها على أجهزة محمية بوسائل أمان تقنية، ونستعين بأطراف أخرى للتحقق من مبادئ الخصوصية لدينا والتصديق عليها.",
  ],
  "returns_title": "سياسة الاستبدال والاسترجاع | كيبوكس ماركت",
  "returns_body": [
    "قرار قبول طلب الاسترجاع يختلف من طلب لآخر وفقًا لحالة المنتج وطبيعة الطلب.",
    "في حالة طلب الاسترجاع أو الاستبدال، يرجى التواصل مع خدمة العملاء خلال 24 ساعة من استلام الطلب.",
    "يجب أن تكون المنتجات غير مستخدمة وفي حالتها الأصلية وبغلافها الأصلي.",
    "يُشترط تقديم إثبات الطلب أو الفاتورة.",
  ],
  "ui": {
    "deliver_to": "التوصيل إلى", "search": "ابحث عن", "search_words": ["أرز", "لبن", "حفاضات"],
    "shop_by": "تسوّق حسب القسم", "support": "تواصل مع الدعم", "offers": "عروض كيبوكس", "areas": "مناطق التوصيل",
    "order": "طلبك", "one_item": "منتج واحد", "arrives": "يصل قبل", "time": "١٢:٥٠ م",
    "steps": ["تم الطلب", "التحضير", "في الطريق"], "screen_label": "معاينة لتطبيق كيبوكس",
  },
  "app_page_title": "حمّل تطبيق كيبوكس", "app_page_p": "بنحوّلك للمتجر المناسب لجهازك…", "app_page_choose": "لو التحويل ما اشتغلش، اختار متجرك:",
},
"en": {
  "lang": "en", "dir": "ltr", "locale": "en_US", "other": "ar", "other_label": "العربية", "other_short": "ع",
  "title": "QEBOX Market | Online Supermarket & Grocery Delivery in Alexandria",
  "description": "QEBOX supermarket app in Alexandria: groceries, fresh produce, meat, dairy and household essentials at competitive prices, delivered to your door.",
  "privacy_desc": "How QEBOX Market protects and uses your personal information.",
  "returns_desc": "QEBOX Market return and replacement policy: contact customer service within 24 hours of receiving your order.",
  "brand": "QEBOX Market", "skip": "Skip to content",
  "nav": [("#about", "About Us"), ("#why", "Why Qebox"), ("#categories", "Categories"), ("#areas", "Delivery Areas"), ("#contact", "Hotline 15448")],
  "home": "Home", "menu": "Menu", "download": "Download the app",
  "hero_kicker": "A full supermarket in one app",
  "hero_h1a": "Everything you need,", "hero_h1b": "delivered to your door.",
  "hero_p": "Groceries, everyday essentials and fresh fruit and vegetables at competitive prices, with regular offers and delivery to your door in Alexandria.",
  "qr_text": "Scan with your phone camera and it opens the right store for your device.",
  "qr_alt": "QR code to download the Qebox app",
  "hero_delivery": "Delivery across Alexandria",
  "store_ios_small": "Download on the", "store_android_small": "Get it on",
  "shot_cats_alt": "Categories screen in the Qebox app", "shot_track_alt": "Order tracking screen in the Qebox app",
  "not_found_title": "Page not found | QEBOX Market", "not_found_h": "This page doesn't exist", "not_found_p": "The link may have changed or been mistyped.",
  "why_kicker": "Why Qebox?", "why_h2": "Shopping that's easier, faster and better value",
  "why": [
    ("phone", "Everything in one app", "Groceries, dairy, meat, produce, personal care and cleaning supplies, all in one easy-to-use place."),
    ("clock", "Save time and effort", "No trips between shops. Order from home."),
    ("check", "Wide variety, high quality", "A wide, carefully chosen range, from fresh fruit and vegetables to pantry staples."),
    ("tag", "Competitive prices, regular offers", "Fresh deals, discount codes and Qebox points, all inside the app."),
    ("truck", "Delivered to your door", "Fast delivery or a time slot you choose, with step-by-step order tracking."),
    ("headset", "Support that's ready to help", "Call 15448, message us on WhatsApp, or use Contact Support in the app."),
  ],
  "cats_kicker": "Shop by category", "cats_h2": "Everything your home needs", "cats_more_tile": "All categories in the app",
  "how_kicker": "How Qebox works", "how_h2": "Five steps to your door",
  "how": [
    ("Download the app", "From the App Store or Google Play."),
    ("Set your address", "Choose where to deliver, or save several addresses."),
    ("Browse products and offers", "Search by name or shop by category."),
    ("Place your order", "Review your basket and choose how to pay."),
    ("Receive it at your door", "Track your order from preparation to delivery."),
  ],
  "app_kicker": "Discover the Qebox app", "app_h2": "Everything you need to order with ease",
  "app_categories_caption": "Shop by category.",
  "app_coins_alt": "Qebox Coins balance card",
  "app_coins_label": "Qebox Coins",
  "app_coins_caption": "Check your Qebox Coins balance in your profile.",
  "app": [
    ("sparkles", "AI ordering assistant", "Get help choosing products and putting your order together."),
    ("coin", "Qebox Coins and loyalty", "Earn Qebox Coins on orders through our loyalty program."),
    ("search", "Search and clear categories", "Find any product or browse more than 20 categories."),
    ("route", "Order tracking", "Placed, preparing, on the way, with an estimated arrival time."),
    ("pin", "My addresses", "Save your addresses and switch between them easily."),
    ("heart", "Favourites", "Save the products you buy all the time."),
    ("globe", "Arabic and English", "Switch the app language any time."),
  ],
  "offers_kicker": "Qebox offers", "offers_h2": "New offers all the time",
  "offers_p": "Flyer offers, Deal El Weekend, discounts on selected products, discount codes and Qebox points. Offers change regularly, so open the app to see the latest.",
  "offers_cta": "See offers in the app",
  "areas_kicker": "Delivery areas", "areas_h2": "We deliver to 50+ areas in Alexandria",
  "areas_p": "These are the areas we deliver to. When you set your address in the app, it tells you right away whether delivery is available.",
  "areas_none": "Don't see your area? Call 15448 and we'll let you know.", "areas_list_label": "List of delivery areas",
  "areas_pause": "Pause animation", "areas_play": "Play animation",
  "about_kicker": "About us", "about_h2": "A digital supermarket since 2023",
  "about_p": "Qebox is an all-in-one digital supermarket app launched in 2023 to make everyday shopping easier. We bring everything your home needs into one place, with a wide range of groceries, essentials and fresh fruit and vegetables, committed to quality and the best market prices.",
  "vision_h": "Our vision", "vision_p": "To be the first choice for families looking for a smart, reliable, easy and affordable way to shop, using technology to simplify daily life.",
  "mission_h": "Our mission", "mission_p": "An easy, reliable shopping experience in one app, with guaranteed quality, competitive prices and regular offers that save you time and effort.",
  "faq_h2": "Frequently asked questions",
  "faq": [
    ("What is Qebox?", "Qebox is a digital supermarket app that brings everything your home needs into one place, from groceries and fresh produce to personal care and cleaning supplies, delivered to your door in Alexandria."),
    ("How can I place an order?", "Orders are placed in the app only: download the Qebox app, set your address, pick products from the categories or search, and confirm. You can track your order in the app until it arrives."),
    ("Where does Qebox deliver?", "We deliver to more than 50 areas across Alexandria, including Smouha, Sidi Bishr, Montaza, Mahatet El Raml and many more. See the full list under Delivery Areas, or set your address in the app."),
    ("What payment methods are available?", "You can pay cash on delivery or online by card through the app."),
    ("How can I discover the latest offers?", "On the app's home screen: flyer offers, Deal El Weekend, the Qebox Offers category, and the discount codes in your account."),
    ("How can I contact customer service?", "Call our hotline 15448, message us on WhatsApp at 01024695239, or use Contact Support in the app."),
    ("What is the return and replacement policy?", "Contact customer service within 24 hours of receiving your order. Items must be unused, in their original condition and packaging, with proof of order or the invoice. Acceptance depends on the product's condition and the nature of the request."),
  ],
  "cta_h2a": "Home shopping just got", "cta_h2b": "easier.", "cta_p": "Download the Qebox app now and get everything you need delivered to your door.",
  "footer_tag": "Everything you need, delivered to your door.",
  "f_links": "Quick links", "f_support": "Customer support", "f_follow": "Follow us", "f_app": "Get the app",
  "hotline": "Hotline", "whatsapp": "WhatsApp", "email": "Email",
  "address": "6 Takla Bek St, El Dahereya, Raml 1, Alexandria",
  "branch_map": "Get directions", "hero_branch": "Our branch in Wingate",
  "privacy": "Privacy Policy", "returns": "Return & Replacement Policy",
  "rights": "QEBOX Market. All rights reserved.", "back_home": "Back to home",
  "privacy_title": "Privacy Policy | QEBOX Market",
  "privacy_body": [
    "We do not sell or lend your personal information to third parties for marketing purposes without your explicit consent, and we only use your information as described in this privacy policy.",
    "Protecting your privacy matters greatly to us, and we understand that you and your information are among our most important resources. We store and process information on computers protected by technical security measures, and we use third parties to verify and certify our privacy principles.",
  ],
  "returns_title": "Return & Replacement Policy | QEBOX Market",
  "returns_body": [
    "Whether a return request is accepted depends on the condition of the product and the nature of the request.",
    "For a return or replacement, please contact customer service within 24 hours of receiving your order.",
    "Products must be unused and in their original condition and packaging.",
    "Proof of order or the invoice is required.",
  ],
  "ui": {
    "deliver_to": "Deliver to", "search": "Search for", "search_words": ["rice", "milk", "diapers"],
    "shop_by": "Shop by category", "support": "Contact support", "offers": "Qebox offers", "areas": "Delivery areas",
    "order": "Your order", "one_item": "1 item", "arrives": "Arrives by", "time": "12:50 PM",
    "steps": ["Placed", "Preparing", "On the way"], "screen_label": "Preview of the Qebox app",
  },
  "app_page_title": "Download the Qebox app", "app_page_p": "Taking you to the right store for your device…", "app_page_choose": "If nothing happens, choose your store:",
},
}
