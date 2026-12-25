# Copyright Golden Soft. Proprietary module.
"""Golden Soft's corrections to Odoo's Arabic wording.

Applied on top of Odoo's own Arabic files when they are read, so nothing in
Odoo itself is edited and later Odoo updates keep the corrections."""

# English text -> the Arabic we show, whatever Odoo's file says.
# Keys may be limited to some Odoo modules: (english, (modules...)).
LOYALTY = ("loyalty", "pos_loyalty", "sale_loyalty")
POS = ("point_of_sale", "pos_restaurant", "pos_hr", "pos_self_order", "pos_sale", "pos_discount")
EXACT = {
    "Discard": "إلغاء",
    "Archive": "أرشفة",
    "Duplicate": "نسخ",
    "Edit": "تعديل",
    "Filters": "التصفية",
    "Filter": "تصفية",
    "Subtotal": "المجموع الفرعي",
    "Untaxed Amount": "المبلغ قبل الضريبة",
    "Validate": "اعتماد",
    "Amount": "المبلغ",
    "Pricelist": "قائمة الأسعار",
    "Odoo Server Error": "خطأ في الخادم",
    ("Table", POS): "طاولة",
    ("Tables", POS): "الطاولات",
    ("Tip", POS): "إكرامية",
    ("Add Tip", POS): "إضافة إكرامية",
    ("Change Tip", POS): "تغيير الإكرامية",
    ("Tip Amount", POS): "مبلغ الإكرامية",
    ("Course", POS): "الطبق",
    ("Fired", POS): "أُرسل للمطبخ",
    ("Cart", POS): "الطلب",
    ("Cash In", POS): "إيداع نقدي",
    ("Cash Out", POS): "سحب نقدي",
    ("Cash In/Out", POS): "إيداع / سحب نقدي",
    ("Cash In / Out", POS): "إيداع / سحب نقدي",
    ("Cash in / out", POS): "إيداع / سحب نقدي",
    ("Cash in/out", POS): "إيداع / سحب نقدي",
    ("Register", POS): "الكاشير",
    ("Served By", POS): "النادل",
    ("Offline Orders", POS): "طلبات بدون اتصال",
    ("Tare", POS): "وزن الفارغ",
    ("% Disc", POS): "% خصم",
    ("Edit Plan", POS): "تعديل المخطط",
    ("Plan", POS): "المخطط",
    ("Floor Plan", POS): "مخطط الطابق",
    ("Bill", POS): "الفاتورة",
    # offers (loyalty): labels Odoo's Arabic file leaves in English or empty
    ("Type", LOYALTY): "النوع",
    ("Program Type", LOYALTY): "نوع العرض",
    ("Availability Dates", LOYALTY): "فترة السريان",
    ("Settings", LOYALTY): "الإعدادات",
    ("Pricelist", LOYALTY): "قائمة الأسعار",
    ("For", LOYALTY): "لقوائم الأسعار",
    ("All Pricelist", LOYALTY): "كل قوائم الأسعار",
    ("Discount & Loyalty", LOYALTY): "العروض والخصومات",
    ("Point of Sale", LOYALTY): "نقطة البيع",
}

# Arabic words fixed wherever they appear in a translation.
WORDS = [
    ("إهمال", "إلغاء"),                      # Discard ...
    ("إنشاء نسخة مطابقة", "نسخ"),
    ("أمين الصندوق", "الكاشير"),
    ("أمناء الصندوق", "الكاشيرات"),
    ("الناتج الفرعي", "المجموع الفرعي"),
    ("قائمه الأسعار", "قائمة الأسعار"),
    ("حطأ", "خطأ"),
    ("المتطبات", "المتطلبات"),
    ("عوامل التصفية", "التصفية"),
    ("عامل التصفية", "التصفية"),
]
# Arabic words fixed only where the English says so.
WORDS_IF = [
    ("تحرير", "تعديل", ("Edit", "edit")),
    ("جدول", "طاولة", ("Table", "table")),
    ("الجداول", "الطاولات", ("Tables", "tables")),
    ("نصيحة", "إكرامية", ("Tip", "tip")),
]
WORDS_IF_MODULES = {"جدول": POS, "الجداول": POS, "نصيحة": POS}


def _exact(src, module):
    hit = EXACT.get((src, None))
    if hit:
        return hit
    for key, value in EXACT.items():
        if isinstance(key, tuple) and key[0] == src and (module is None or module in key[1]):
            return value
    return EXACT.get(src)


def fix(src, value, module=None, lang="ar"):
    """Return the corrected Arabic for one translation."""
    if not lang or not lang.startswith("ar"):
        return value
    hit = _exact(src or "", module)
    if hit:
        return hit
    if not value:
        return value
    for old, new in WORDS:
        if old in value:
            value = value.replace(old, new)
    for old, new, needs in WORDS_IF:
        if old not in value or not src or not any(n in src for n in needs):
            continue
        mods = WORDS_IF_MODULES.get(old)
        if mods and module not in mods:
            continue
        value = value.replace(old, new)
    return value


def extra(module):
    """Arabic for English words Odoo's file leaves untranslated in this module."""
    out = {}
    for key, value in EXACT.items():
        if isinstance(key, tuple) and module in key[1]:
            out[key[0]] = value
    return out
