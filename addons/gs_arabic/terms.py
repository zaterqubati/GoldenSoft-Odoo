# Copyright GOLDEN ERP. Proprietary module.
"""Unified dictionary of GOLDEN ERP's Arabic terms (قاموس المصطلحات الموحد).

Each term: the English word that must be in the original text, the Odoo modules it applies to
(None = all), and the Arabic Odoo used -> the Arabic GOLDEN ERP uses. Whole words only, with
Arabic prefixes kept (و، ف، ب، ل، ك، ال، لل، بال) and endings kept (ها، ه، ك، ي، نا ...).

Approved by the owner: Product = الصنف everywhere, Product Category = مجموعة الأصناف,
Bill of Materials = مقادير الطبق, Manufacturing Order = أمر التحضير, Manufacturing = الإنتاج, Floor = الصالة,
Session = وردية الصندوق (the cashier's shift: opening the till to closing it).
The other words are those of the accounting systems used in Yemen and the Gulf, not word for word.
"""
import re

AR = "\u0621-\u064A\u0660-\u0669\u066E-\u06D3"
_DIAC = re.compile("[\u064B-\u0652\u0640]")   # harakat and tatweel, ignored when matching

RESTAURANT = ("pos_restaurant", "pos_self_order", "pos_hr_restaurant", "pos_restaurant_loyalty",
              "point_of_sale", "spreadsheet_dashboard_pos_restaurant")
REGISTER = RESTAURANT + ("pos_hr", "pos_loyalty", "pos_online_payment", "pos_online_payment_self_order",
                         "pos_stock", "pos_mrp", "pos_discount", "pos_sale")

STOCK = ("stock", "stock_account", "mrp", "mrp_account", "pos_stock", "pos_mrp")
ACCOUNTS = ("account", "account_payment", "analytic", "product", "stock_account")

# (English pattern, modules, [(Arabic Odoo used, Arabic we use), ...]) - phrases before words
TERMS = [
    # مجموعات الأصناف (POS Product Categories / Product Category)
    (r"Categor", None, [
        ("فئات منتجات نقاط البيع", "مجموعات الأصناف"), ("فئات منتجات نقطة البيع", "مجموعات الأصناف"),
        ("فئة منتجات نقطة البيع", "مجموعة الأصناف"), ("فئة منتج نقطة البيع", "مجموعة الأصناف"),
        ("فئات نقاط البيع", "مجموعات الأصناف"), ("فئات نقطة البيع", "مجموعات الأصناف"),
        ("فئة نقطة البيع", "مجموعة الأصناف"),
        ("فئات المنتجات", "مجموعات الأصناف"), ("فئات المنتج", "مجموعات الأصناف"),
        ("فئة المنتجات", "مجموعة الأصناف"), ("فئة المنتج", "مجموعة الأصناف"),
        ("فئات منتجات", "مجموعات أصناف"), ("فئة منتجات", "مجموعة أصناف"), ("فئة منتج", "مجموعة أصناف"),
    ]),
    (r"PoS Categor|POS Categor|Point of Sale Categor", None, [
        ("الفئات", "المجموعات"), ("الفئة", "المجموعة"), ("فئات", "مجموعات"), ("فئة", "مجموعة"),
    ]),
    # الصنف / الأصناف (Product)
    (r"[Pp]roduct", None, [
        ("المنتجات", "الأصناف"), ("منتجات", "أصناف"), ("المنتج", "الصنف"), ("منتج", "صنف"),
    ]),
    # مقادير الطبق (Bill of Materials)
    (r"Bills? of [Mm]aterials?|\bBoMs?\b|\bBOMs?\b", None, [
        ("قوائم المواد", "مقادير الأطباق"), ("فواتير المواد", "مقادير الأطباق"), ("قائمة المواد", "مقادير الطبق"),
        ("قوائم مواد", "مقادير أطباق"), ("قائمة مواد", "مقادير طبق"),
    ]),
    # أمر التحضير (Manufacturing Order)
    (r"Manufacturing Orders?|[Pp]roduction Orders?|\bMOs?\b", None, [
        ("أوامر التصنيع", "أوامر التحضير"), ("أمر التصنيع", "أمر التحضير"),
        ("أوامر تصنيع", "أوامر تحضير"), ("أمر تصنيع", "أمر تحضير"),
        ("أوامر الإنتاج", "أوامر التحضير"), ("أمر الإنتاج", "أمر التحضير"),
    ]),
    # الإنتاج (Manufacturing): the kitchen produces, it does not manufacture
    (r"[Mm]anufactur|\b[Pp]roduc(e|ed|tion)\b", None, [
        ("التصنيع", "الإنتاج"), ("تصنيع", "إنتاج"),
    ]),
    (r"\bManufactured\b", None, [("مصنع", "منتَج")]),
    # الصالة (restaurant Floor)
    (r"[Ff]loors?", RESTAURANT, [
        ("الطوابق", "الصالات"), ("طوابق", "صالات"), ("الطابق", "الصالة"), ("طابق", "صالة"),
    ]),
    # الطاولة (Table)
    (r"[Tt]ables?", RESTAURANT, [
        ("الجداول", "الطاولات"), ("جداول", "طاولات"), ("الجدول", "الطاولة"), ("جدول", "طاولة"),
    ]),
    # الإكرامية (Tip)
    (r"\b[Tt]ips?\b", REGISTER, [
        ("النصائح", "الإكراميات"), ("النصيحة", "الإكرامية"), ("نصيحة", "إكرامية"), ("نصائح", "إكراميات"),
    ]),
    # وردية الصندوق (POS Session: the cashier's shift, from opening the till to closing it)
    (r"[Ss]essions?", REGISTER, [
        ("جلسات نقاط البيع", "ورديات الصندوق"), ("جلسات نقطة البيع", "ورديات الصندوق"),
        ("جلسة نقاط البيع", "وردية الصندوق"), ("جلسة نقطة البيع", "وردية الصندوق"), ("جلسة نقطة بيع", "وردية صندوق"),
        ("جلسات نقطة بيع", "ورديات صندوق"), ("الجلسات", "ورديات الصندوق"), ("الجلسة", "وردية الصندوق"),
    ]),
    # الطلب / الطلبات at the register (Order)
    (r"[Oo]rders?", REGISTER, [
        ("الأوامر", "الطلبات"), ("أوامر", "طلبات"), ("الأمر", "الطلب"),
    ]),
    # تكلفة المبيعات (Cost of Goods Sold)
    (r"Cost of (Goods|Revenue)|COGS", None, [
        ("تكلفة البضائع المباعة", "تكلفة المبيعات"), ("تكاليف البضائع المباعة", "تكلفة المبيعات"),
        ("تكاليف الإيرادات", "تكلفة المبيعات"), ("تكلفة الإيرادات", "تكلفة المبيعات"),
    ]),
    # دليل الحسابات (Chart of Accounts)
    (r"Chart of Accounts?", None, [
        ("شجرة الحسابات", "دليل الحسابات"), ("شجرة حسابات", "دليل حسابات"),
        ("مخطط الحسابات", "دليل الحسابات"), ("مخطط حسابات", "دليل حسابات"),
    ]),
    # الجرد (Inventory Adjustment / Physical Inventory)
    (r"Inventory Adjustments?|Physical Inventory", None, [
        ("تعديلات المخزون", "الجرد"), ("تعديل المخزون", "الجرد"), ("المخزون الفعلي", "الجرد الفعلي"),
    ]),
    # تعديل / إلغاء (Edit / Discard)
    (r"\b[Ee]dit", None, [("تحرير", "تعديل")]),
    (r"\b[Dd]iscard", None, [("إهمال", "إلغاء")]),
    # الكاشير (Cashier)
    (r"[Cc]ashiers?|[Rr]egister", None, [("أمناء الصندوق", "الكاشيرات"), ("أمين الصندوق", "الكاشير")]),
    # ---- words of Arabic accounting systems instead of the literal ones ----
    # أنواع الطلب (Presets: dine in, takeaway, delivery)
    (r"[Pp]resets?", REGISTER, [
        ("الإعدادات المعدة مسبقاً", "أنواع الطلب"), ("الإعدادات المسبقة", "أنواع الطلب"),
        ("الإعداد المسبق", "نوع الطلب"), ("إعداد مسبق", "نوع طلب"), ("معد مسبقاً", "نوع الطلب"),
    ]),
    # الوجبات المجمّعة (Combo)
    (r"[Cc]ombos?", REGISTER + ("product",), [
        ("وجبات الكومبو", "الوجبات المجمّعة"), ("التركيبات", "الوجبات المجمّعة"),
        ("الكومبو", "الوجبة المجمّعة"), ("كومبو", "وجبة مجمّعة"),
    ]),
    # المرتجع (Refund at the register)
    (r"[Rr]efund", REGISTER, [("استرداد الأموال", "المرتجع"), ("استرداد أموال", "مرتجع"), ("استرداد أموالها", "إرجاعها")]),
    # المخزن (Warehouse)
    (r"[Ww]arehouses?|\bWH\b", None, [
        ("المستودعات", "المخازن"), ("مستودعات", "مخازن"), ("المستودع", "المخزن"), ("مستودع", "مخزن"),
    ]),
    # التالف (Scrap)
    (r"[Ss]crap", None, [("مخلفات التصنيع", "التالف"), ("مخلفات تصنيع", "تالف")]),
    # سند الاستلام (Receipt of goods)
    (r"[Rr]eceipts?", STOCK, [
        ("إيصالات الاستلام", "سندات الاستلام"), ("الإيصالات", "سندات الاستلام"), ("إيصالات", "سندات استلام"),
        ("الإيصال", "سند الاستلام"), ("إيصال", "سند استلام"),
    ]),
    # الرصيد الحالي (On hand)
    (r"[Oo]n [Hh]and", STOCK + ("point_of_sale",), [
        ("جاهز للاستخدام / في اليد", "المتاح / الرصيد الحالي"), ("كمية الصنف في اليد", "رصيد الصنف الحالي"),
        ("الكمية في اليد", "الرصيد الحالي"), ("الكميات في اليد", "الأرصدة الحالية"),
        ("الكمية المتوفرة", "الرصيد الحالي"), ("الإجمالي في اليد", "إجمالي الرصيد"),
    ]),
    # رقم الدفعة (Lot), one word for it everywhere
    (r"\bLots?\b|SN\b", None, [
        ("رقم المجموعة", "رقم الدفعة"), ("أرقام المجموعات", "أرقام الدفعات"), ("أرقام المجموعة", "أرقام الدفعات"),
        ("رقم مجموعة", "رقم دفعة"),
    ]),
    # التجهيز (Picking), التوريد (Procurement)
    (r"[Pp]ick", STOCK, [("الانتقاء", "التجهيز"), ("انتقاء", "تجهيز")]),
    (r"[Pp]rocurement", STOCK, [("الشراء", "التوريد")]),
    # ملصق (Label), وسم (Tag)
    (r"\b[Ll]abels?\b", None, [
        ("بطاقات عناوين", "ملصقات"), ("بطاقة عنوان", "ملصق"), ("علامات تصنيف", "ملصقات"),
    ]),
    (r"\b[Tt]ags?\b", None, [("علامات تصنيف", "وسوم"), ("علامة تصنيف", "وسم"), ("علامات التصنيف", "الوسوم")]),
    # الاعتماد (Validate)
    (r"[Vv]alidat", ACCOUNTS + STOCK + REGISTER, [("التصديق", "الاعتماد"), ("تصديق", "اعتماد")]),
    # accounts
    (r"[Jj]ournal [Ii]tems?", None, [
        ("عناصر دفتر اليومية", "حركات القيود"), ("عناصر اليومية", "حركات القيود"), ("عناصر يومية", "حركات قيود"),
        ("عنصر دفتر اليومية", "حركة القيد"), ("عنصر اليومية", "حركة القيد"),
    ]),
    (r"[Ff]iscal [Pp]ositions?", None, [
        ("الأوضاع المالية", "التصنيفات الضريبية"), ("الوضع المالي", "التصنيف الضريبي"), ("وضع مالي", "تصنيف ضريبي"),
    ]),
    (r"[Ee]xpenses?", ACCOUNTS + REGISTER, [("النفقات", "المصروفات"), ("نفقات", "مصروفات")]),
    (r"\bIncome\b", ACCOUNTS + REGISTER, [("الدخل", "الإيرادات"), ("دخل", "إيرادات")]),
    (r"\bSigned\b", ("account",), [("الموقع عليها", "بالإشارة"), ("الموقع عليه", "بالإشارة")]),
    (r"^(?!.*Bank).*\bPartners?\b", ACCOUNTS + STOCK, [
        ("الشركاء", "العملاء والموردين"), ("الوكلاء", "العملاء والموردين"), ("الشريك", "العميل/المورد"),
    ]),
    # hints speak of "the system"; the copyright line and Odoo's own paid services keep the name
    (r"(?s)^(?!.*(Copyright|S\.A|Enterprise|Studio|IAP|In-App|odoo\.com|Odoo\.sh)).*\bOdoo\b", None, [("أودو", "النظام")]),
    # attendance
    (r"[Kk]iosk", ("hr_attendance",), [("الكشك", "جهاز الحضور")]),
    # spelling and wording fixes wherever they appear
    (r"", None, [
        ("إنشاء نسخة مطابقة", "نسخ"), ("الناتج الفرعي", "المجموع الفرعي"), ("قائمه الأسعار", "قائمة الأسعار"),
        ("قائمة السعر", "قائمة الأسعار"), ("حطأ", "خطأ"), ("المتطبات", "المتطلبات"),
        ("عوامل التصفية", "التصفية"), ("عامل التصفية", "التصفية"),
    ]),
]

# Arabic prefixes kept in front of a term: و/ف, then ب/ل/ك, then ال (ل + ال is written لل)
D = "[\u064B-\u0652\u0640]*"                  # harakat or tatweel that may follow any letter
_SUFFIX = rf"(?P<s>(?:ات|ها|هما|هم|هن|ه|كما|كم|ك|ي|نا|ا)?{D})"


def _lit(word):
    """A word as a pattern that also matches it written with harakat (منتَج، منتجًا)."""
    return "".join(re.escape(c) + (D if c != " " else "") for c in word)


def _definite(word):
    return word.startswith("ال")


def _join_prefix(p, new):
    """ب/ل/ك in front of a term: ل + ال is written لل, ب + ال stays بال."""
    if not p:
        return new
    if p.startswith("ل") and new.startswith("ال"):
        return "لل" + new[2:]
    return p + new


def _compile(old, new):
    """A pattern for one term with its prefixes and endings, and its replacement."""
    if " " in old:
        # a phrase: as written, with an optional و/ف and ب/ل/ك in front
        pattern = rf"(?<![{AR}])(?P<w>[وف]?{D})(?P<p>[بلك]{D})?{_lit(old)}(?![{AR}])"
        return re.compile(pattern), lambda m: m.group("w") + _join_prefix(m.group("p"), new)
    if _definite(old) and not _definite(new):
        # الجلسة -> وردية الصندوق: the article goes, ب/ل/ك stay (للجلسة -> لوردية الصندوق)
        pattern = rf"(?<![{AR}])(?P<w>[وف]?{D})(?P<p>(?:بال|كال|لل|ال){D}){_lit(old[2:])}(?![{AR}])"

        def repl_phrase(m):
            p = _DIAC.sub("", m.group("p"))
            return m.group("w") + {"ال": "", "لل": "ل", "بال": "ب", "كال": "ك"}[p] + new
        return re.compile(pattern), repl_phrase
    if _definite(old):
        stem_old, stem_new = old[2:], new[2:] if _definite(new) else new
        pattern = rf"(?<![{AR}])(?P<w>[وف]?{D})(?P<p>(?:بال|كال|لل|ال){D}){_lit(stem_old)}{_SUFFIX}(?![{AR}])"
    else:
        stem_old, stem_new = old, new
        pattern = rf"(?<![{AR}])(?P<w>[وف]?{D})(?P<p>[بلك]{D})?{_lit(stem_old)}{_SUFFIX}(?![{AR}])"

    def repl(m):
        return m.group("w") + (m.group("p") or "") + stem_new + (m.group("s") or "")
    return re.compile(pattern), repl


# modules where an English word means something else (spreadsheet: "PRODUCT" of numbers)
SKIP = {r"[Pp]roduct": ("spreadsheet",)}

_RULES = []
for _english, _mods, _pairs in TERMS:
    _RULES.append((re.compile(_english) if _english else None, _mods, SKIP.get(_english, ()),
                   [(_compile(old, new), old[2:] if old.startswith("ال") else old) for old, new in _pairs]))


def apply(src, value, module=None):
    """Use GOLDEN ERP's terms in one Arabic text (the English original decides which terms apply)."""
    if not value:
        return value
    text = value
    for english, mods, skip, pairs in _RULES:
        if mods and module not in mods:
            continue
        if skip and module in skip:
            continue
        if english is not None and not english.search(src or ""):
            continue
        plain = _DIAC.sub("", text)
        for (pattern, repl), old in pairs:
            if old in plain:
                text = pattern.sub(repl, text)
                plain = _DIAC.sub("", text)
    return text
