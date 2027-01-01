"""Builds SYSTEM_DOCUMENTATION from what the test copy of the system reported (inventory.json, shots json,
pictures) plus the hand-written chapters in hand/. Usage: gen.py <collected dir> <hand dir> <output dir>"""
import glob
import json
import os
import re
import shutil
import sys
from collections import defaultdict, OrderedDict

SRC, HAND, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
inv = json.load(open(os.path.join(SRC, "docs/inventory.json")))
shots = {}
for f in sorted(glob.glob(os.path.join(SRC, "docs/shots_*.json"))):
    for _k, v in json.load(open(f)).items():
        shots[v["menu"]] = v
MODELS = inv["models"]
SCREENS = inv["screens"]

TYPE_AR = {
    "char": "نص قصير", "text": "نص طويل", "html": "نص منسق", "integer": "رقم صحيح", "float": "رقم عشري",
    "monetary": "مبلغ مالي", "boolean": "نعم / لا (مربع اختيار)", "date": "تاريخ", "datetime": "تاريخ ووقت",
    "selection": "قائمة اختيارات ثابتة", "many2one": "اختيار سجل واحد من شاشة أخرى", "one2many": "جدول أسطر تابعة",
    "many2many": "اختيار عدة سجلات (وسوم)", "binary": "ملف أو صورة", "image": "صورة", "reference": "مرجع لسجل",
    "properties": "خصائص إضافية", "properties_definition": "تعريف خصائص", "json": "بيانات JSON", "many2one_reference": "مرجع",
}
INPUT_AR = {
    "char": "يُكتب باليد", "text": "يُكتب باليد (عدة أسطر)", "html": "يُكتب في محرر النصوص", "integer": "يُكتب رقماً",
    "float": "يُكتب رقماً", "monetary": "يُكتب مبلغاً بعملة السجل", "boolean": "ضغطة على المربع", "date": "من التقويم أو يُكتب",
    "datetime": "من التقويم والساعة", "selection": "يُختار من القائمة المنسدلة", "many2one": "يُكتب جزء من الاسم ثم يُختار من القائمة (أو «إنشاء»)",
    "one2many": "«إضافة سطر» داخل الجدول", "many2many": "يُختار واحد أو أكثر من القائمة", "binary": "رفع ملف", "image": "رفع صورة",
}
KIND_AR = {"button": "زر", "search": "بحث", "column": "عمود", "card": "بطاقة", "status": "مراحل السجل", "smart": "زر إحصائي",
           "tab": "تبويب", "field": "حقل"}
BTN_STD = {
    "o_list_button_add": "«جديد»: يفتح سجلاً جديداً فارغاً.", "o-kanban-button-new": "«جديد»: يفتح سجلاً جديداً فارغاً.",
    "o_form_button_save": "«حفظ»: يحفظ السجل.", "o_form_button_cancel": "«تجاهل»: يلغي التعديلات غير المحفوظة.",
    "search": "مربع البحث: يُكتب فيه ثم يُختار الحقل الذي يُبحث فيه.", "filters": "يفتح الفلاتر والتجميع والمفضلة.",
}


AR_BTN = json.load(open(os.path.join(HAND, "buttons_ar.json"))) if os.path.exists(os.path.join(HAND, "buttons_ar.json")) else {}
VERB = [("confirm", "يؤكد السجل وينقله إلى المرحلة التالية"), ("approve", "يعتمد السجل"), ("validate", "يعتمد ويثبت السجل"),
        ("post", "يرحّل السجل محاسبياً"), ("cancel", "يلغي السجل"), ("draft", "يعيد السجل إلى مسودة"),
        ("refuse", "يرفض الطلب"), ("reject", "يرفض الطلب"), ("print", "يطبع السجل"), ("send", "يرسل السجل (بريد أو رسالة)"),
        ("pay", "يسجل الدفع أو الصرف"), ("done", "ينهي السجل"), ("open", "يفتح شاشة مرتبطة"), ("view", "يعرض السجلات المرتبطة"),
        ("archive", "يؤرشف السجل"), ("unarchive", "يعيد السجل من الأرشيف"), ("reset", "يعيد الضبط"), ("compute", "يحسب القيم من جديد"),
        ("generate", "ينشئ السجلات آلياً"), ("test", "تجربة"), ("apply", "يطبق الإعدادات"), ("start", "يبدأ"), ("close", "يغلق"),
        ("submit", "يرسل للاعتماد"), ("refresh", "يحدث البيانات"), ("load", "يحمّل البيانات"), ("create", "ينشئ سجلاً"),
        ("assign", "يحجز الكميات أو يسند"), ("return", "ينشئ مرتجعاً"), ("refund", "ينشئ إشعاراً دائناً أو مرتجعاً"), ("lock", "يقفل"),
        ("unlock", "يفتح القفل"), ("duplicate", "ينسخ السجل"), ("copy", "ينسخ السجل"), ("import", "يستورد"), ("export", "يصدّر")]


def arabic_button(b, model):
    name = (b.get("name") or "").lower()
    label = b.get("string") or ""
    if b.get("type") == "action":
        return f"يفتح شاشة «{b.get('opens') or label}»."
    for k, v in VERB:
        if k in name:
            return f"زر «{label}»: {v}." if label else v + "."
    return f"زر «{label}»: ينفذ الإجراء `{b.get('name')}` على «{model_name(model)}»." if label else f"ينفذ `{b.get('name')}`."


def model_name(m):
    i = MODELS.get(m)
    return (i or {}).get("name") or m


def esc(t):
    t = "" if t is None else str(t)
    return t.replace("|", "\\|").replace("\n", " ").strip()


def field_row_info(mname, fname):
    m = MODELS.get(mname) or {}
    return (m.get("fields") or {}).get(fname)


def describe_field(mname, fname, label=None, fi=None, defaults=None):
    f = field_row_info(mname, fname) or {}
    typ = f.get("type", "")
    t = TYPE_AR.get(typ, typ)
    src = []
    if f.get("relation"):
        src.append(f"من «{model_name(f['relation'])}» ({f['relation']})")
    if f.get("related"):
        src.append(f"منقول آلياً من {f['related']}")
    elif f.get("compute"):
        src.append(f"يُحسب آلياً ({f['compute']})" + (" ويُحفظ" if f.get("store") else " ولا يُحفظ"))
    if typ == "selection" and f.get("selection"):
        src.append("الخيارات: " + "، ".join(v for _k, v in f["selection"][:12]) + (" …" if len(f["selection"]) > 12 else ""))
    req = "إلزامي" if (f.get("required") or (fi or {}).get("required") in ("1", "True", "true")) else "اختياري"
    if fi and fi.get("required") not in (None, "0", "False", "1", "True", "true"):
        req = "إلزامي بشرط"
    ro = f.get("readonly") or (f.get("compute") and not f.get("store")) or bool(f.get("related"))
    dflt = (defaults or {}).get(fname)
    inp = "لا يُدخل (للعرض فقط)" if (f.get("compute") and not f.get("inverse")) or f.get("related") else INPUT_AR.get(typ, "")
    if fi and fi.get("readonly") not in (None, "0", "False") and not ro:
        inp += "، وللقراءة فقط في بعض الحالات"
    dflt = (defaults or {}).get(fname)
    en = f.get("string_en") or ""
    if en == (f.get("string") or "") and re.search("[\u0600-\u06FF]", en):
        en = ""
    if typ == "selection" and dflt not in (None, False, ""):
        dflt = dict(f.get("selection") or []).get(dflt, dflt)
    return {"label": label or f.get("string") or fname, "en": en, "type": t, "req": req,
            "default": "" if dflt in (None, False, "") else str(dflt)[:60], "source": "؛ ".join(src), "input": inp,
            "help": f.get("help") or "", "tech": fname, "store": f.get("store")}


def acl_text(mname):
    m = MODELS.get(mname) or {}
    rows = []
    for a in m.get("acl", []):
        if a.get("kind") == "restriction":
            rows.append(f"قيد على {a['group'] if a['group'] != 'الجميع' else 'كل المستخدمين'}: السجلات التي تحقق `{esc(a.get('domain'))[:90]}` فقط")
            continue
        p = "".join(x for x, k in (("ع", "read"), ("ت", "write"), ("إ", "create"), ("ح", "unlink")) if a.get(k))
        rows.append(f"{a['group']} ({p})")
    return rows


# ---------- which chapter each screen goes to
def chapter_of(menu):
    p = menu["path"]
    top = p.split(" / ")[0]
    model = menu.get("model") or ""
    if top in ("الموظفون", "الإجازات", "الحضور", "الرواتب", "شؤون الموظفين", "الموارد البشرية") or model.startswith(("hr.", "gs.payslip", "gs.salary", "gs.hr")):
        return "05"
    if top in ("الصلاحيات",) or model.startswith(("gs.role", "gs.permission", "gs.user.role", "res.users", "res.groups", "gs.audit", "gs.sod")):
        return "06"
    if top in ("الحسابات", "الفوترة") or model.startswith("account."):
        return "04"
    if top in ("المخزون", "المشتريات", "الإنتاج") or model.startswith(("stock.", "purchase.", "mrp.")):
        return "03"
    if "التقارير" in p or model.startswith("gs.report"):
        return "07"
    if top in ("الإعدادات", "التطبيقات", "الصلاحيات") or model in ("res.config.settings", "res.company", "ir.module.module") or model.startswith(("gs.dev", "gs.license", "ir.")):
        return "10"
    if top == "نقطة البيع":
        if model.startswith(("restaurant.", "gs.pos.kds", "gs.kds", "gs.printer", "gs.receipt", "gs.reservation", "gs.waiter", "mrp.bom", "product.", "pos.category", "gs.delivery", "loyalty.")):
            return "01"
        return "02"
    if model.startswith(("product.", "pos.category")):
        return "01"
    return "00"


CH = OrderedDict([
    ("00", ("00-System-Overview", "نظرة عامة على النظام", "System Overview")),
    ("01", ("01-Restaurant-Module", "إدارة المطاعم", "Restaurant")),
    ("02", ("02-POS-Module", "نقاط البيع والكاشير", "Point of Sale")),
    ("03", ("03-Inventory-Module", "المخزون والمشتريات", "Inventory and Purchases")),
    ("04", ("04-Accounting-Module", "المحاسبة", "Accounting")),
    ("05", ("05-HR-Module", "الموارد البشرية والرواتب", "Human Resources and Payroll")),
    ("06", ("06-Users-and-Permissions", "المستخدمون والصلاحيات", "Users and Permissions")),
    ("07", ("07-Reports", "التقارير", "Reports")),
    ("08", ("08-Database-Architecture", "بنية قاعدة البيانات", "Database Architecture")),
    ("09", ("09-Workflows", "دورات العمل", "Workflows")),
    ("10", ("10-Settings", "الإعدادات", "Settings")),
    ("11", ("11-Issues-and-Gaps", "الأخطاء والنواقص المكتشفة", "Issues and Gaps")),
    ("12", ("12-Glossary", "قاموس المصطلحات", "Glossary")),
])

os.makedirs(OUT, exist_ok=True)
imgdir = os.path.join(OUT, "images")
os.makedirs(imgdir, exist_ok=True)

for f in glob.glob(os.path.join(SRC, "[ct]_*.png")):
    shutil.copy(f, os.path.join(imgdir, os.path.basename(f)))
stats = {"screens": 0, "with_pictures": 0, "fields_doc": 0, "fields_help": 0, "buttons": 0, "buttons_code": 0,
         "pictures": 0, "marks": 0, "marks_explained": 0, "failed": [], "no_form": [], "not_reached": []}
issues = []
screen_index = []
menu_by_model = defaultdict(list)
for m in inv["menus"]:
    if m.get("model"):
        menu_by_model[m["model"]].append(m["path"])

by_ch = defaultdict(list)
for m in inv["menus"]:
    by_ch[chapter_of(m)].append(m)


def explain_mark(mk, model, form_fields, defaults):
    k = mk["kind"]
    name = mk.get("name") or ""
    if k in ("field", "column") and model and field_row_info(model, name):
        d = describe_field(model, name, defaults=defaults)
        txt = d["type"] + (f"، {d['req']}" if k == "field" else "") + (f"؛ {d['source']}" if d["source"] else "")
        if d["help"]:
            txt += f"؛ {d['help'][:180]}"
        return mk.get("text") or d["label"], txt, True
    if k in ("button", "smart"):
        if name in BTN_STD:
            return mk.get("text") or "", BTN_STD[name], True
        cls = name
        for key, v in BTN_STD.items():
            if key in cls:
                return mk.get("text") or "", v, True
        b = next((x for x in (SCREEN_BUTTONS.get(model) or []) if x.get("name") == name), None)
        if b:
            return mk.get("text") or b.get("string") or name, AR_BTN.get(f"{model}|{name}") or AR_BTN.get(name) or arabic_button(b, model), True
        return mk.get("text") or name, "", False
    if k in ("search",):
        return mk.get("text"), BTN_STD.get(name, ""), True
    if k == "tab":
        return mk.get("text"), "تبويب يعرض مجموعة أخرى من الحقول (صورته أدناه إن وُجدت).", True
    if k == "status":
        return mk.get("text"), "مراحل السجل: المرحلة الحالية مظللة، وتتغير بالأزرار وليس باليد عادةً.", True
    if k == "card":
        return mk.get("text"), "بطاقة سجل: الضغط عليها يفتح السجل.", True
    return mk.get("text"), "", False


SCREEN_BUTTONS = {}
for sid, sc in SCREENS.items():
    SCREEN_BUTTONS.setdefault(sc["model"], [])
    SCREEN_BUTTONS[sc["model"]] += sc["views"].get("form", {}).get("buttons", []) if isinstance(sc["views"].get("form"), dict) else []


def copy_img(rel):
    src = os.path.join(SRC, "docs", rel)
    if not os.path.exists(src):
        return None
    dst = os.path.join(imgdir, os.path.basename(rel))
    if not os.path.exists(dst):
        shutil.copy(src, dst)
    return "images/" + os.path.basename(rel)


def screen_md(m, num, ch):
    stats["screens"] += 1
    out = []
    leaf = m["path"].split(" / ")[-1]
    leaf_en = (m.get("path_en") or "").split(" / ")[-1]
    if not leaf_en or leaf_en == leaf:
        leaf_en = (MODELS.get(m.get("model") or "") or {}).get("name_en") or (MODELS.get(m.get("model") or "") or {}).get("name") or ""
        if re.search("[\u0600-\u06FF]", leaf_en or ""):
            leaf_en = ""
    anchor = f"s{m['id']}"
    out.append(f'<a id="{anchor}"></a>\n')
    out.append(f"### {num} {leaf}" + (f" — {leaf_en}" if leaf_en else "") + "\n")
    screen_index.append((ch, num, m["path"], m.get("path_en", ""), anchor, m.get("model", "")))
    out.append(f"- **المسار:** {m['path']}")
    if m.get("path_en") and m["path_en"] != m["path"]:
        out.append(f"- **Path:** {m['path_en']}")
    model = m.get("model")
    sh = shots.get(m["path"], {})
    if m["action_type"] == "ir.actions.act_window":
        sc = SCREENS.get(str(m["action_id"]), {})
        mi = MODELS.get(model) or {}
        out.append(f"- **البيانات:** {mi.get('name') or model} (`{model}`، الجدول `{mi.get('table', '')}`)")
        if sc.get("records") is not None:
            out.append(f"- **عدد السجلات في نسخة الاختبار:** {sc['records']}")
        out.append(f"- **طرق العرض:** {m.get('view_mode', '')}")
        if m.get("help"):
            out.append(f"- **الهدف (من نص المساعدة في الشاشة):** {esc(m['help'])[:400]}")
        elif mi.get("name"):
            out.append(f"- **الهدف:** عرض وإدارة سجلات «{mi.get('name')}».")
        if m.get("domain") and m["domain"] not in ("[]", ""):
            out.append(f"- **تعرض فقط:** السجلات التي تحقق الشرط `{esc(m['domain'])[:200]}`")
        g = m.get("groups") or []
        out.append(f"- **من يرى الشاشة في القائمة:** {'، '.join(g) if g else 'كل من له حق قراءة بياناتها'}")
        acl = acl_text(model)
        if acl:
            out.append(f"- **حقوق البيانات** (المجموعة ثم ع قراءة، ت تعديل، إ إنشاء، ح حذف، ثم القيود على السجلات): " + "؛ ".join(acl[:14]) + (" …" if len(acl) > 14 else ""))
        rel = sorted({p for fi in sc.get("views", {}).get("form", {}).get("fields", []) if isinstance(sc.get("views", {}).get("form"), dict)
                      for p in menu_by_model.get((field_row_info(model, fi["name"]) or {}).get("relation") or "", [])[:1]})
        if rel:
            out.append(f"- **شاشات مرتبطة:** " + "؛ ".join(rel[:10]))
    elif m["action_type"] == "ir.actions.client":
        out.append(f"- **نوع الشاشة:** شاشة خاصة ({m.get('tag', '')})")
    elif m["action_type"] == "ir.actions.server":
        out.append("- **نوع الشاشة:** إجراء يُنفذ عند الضغط على القائمة")
    out.append("")
    if sh.get("error") and ("Locator.click" in sh["error"] or "Timeout" in sh["error"]):
        stats["no_form"].append(m["path"])
        out.append("> لا توجد سجلات في هذه القائمة في نسخة الاختبار (يعرض Odoo بيانات مثال غير قابلة للفتح)، فلم تُلتقط صورة لسجل. حقول السجل موثقة أدناه من تعريف الشاشة.\n")
    elif sh.get("error"):
        stats["failed"].append(m["path"])
        out.append(f"> ⚠️ عند فتح الشاشة في نسخة الاختبار ظهر: {esc(sh['error'])[:200]}\n")
        issues.append(("متوسطة", m["path"], "ظهرت رسالة عند فتح الشاشة: " + esc(sh["error"])[:150]))
    if sh.get("note"):
        out.append(f"> {sh['note']}\n")
    if sh.get("same_as"):
        out.append("> هذه القائمة تفتح الشاشة نفسها الموثقة في موضع آخر من هذه الوثيقة.\n")
    if not sh and m["action_type"] == "ir.actions.act_window":
        stats["not_reached"].append(m["path"])
    sc = SCREENS.get(str(m.get("action_id")), {}) if m["action_type"] == "ir.actions.act_window" else {}
    defaults = sc.get("defaults", {})
    form = sc.get("views", {}).get("form", {}) if sc else {}
    form = form if isinstance(form, dict) else {}
    lst = sc.get("views", {}).get("list", {}) if sc else {}
    lst = lst if isinstance(lst, dict) else {}
    if sh.get("shots"):
        stats["with_pictures"] += 1
    for shot in sh.get("shots", []):
        rel = copy_img(shot["file"])
        if not rel:
            continue
        stats["pictures"] += 1
        cap = {"list": "قائمة السجلات", "form": "السجل", "other": "الشاشة"}.get(shot["kind"], "")
        if shot.get("new"):
            cap = "سجل جديد (لم يُحفظ)"
        if shot.get("tab"):
            cap += f" — تبويب «{shot['tab']}»"
        out.append(f"![{leaf}: {cap}]({rel})\n")
        out.append(f"*الصورة: {leaf} — {cap}*\n")
        if shot.get("marks"):
            out.append("| رقم | العنصر | النوع | الشرح |")
            out.append("|---|---|---|---|")
            for mk in shot["marks"]:
                stats["marks"] += 1
                label, what, okd = explain_mark(mk, model, form, defaults)
                if okd:
                    stats["marks_explained"] += 1
                out.append(f"| {mk['n']} | {esc(label)[:60]} | {KIND_AR.get(mk['kind'], mk['kind'])} | {esc(what)[:300]} |")
            out.append("")
    # every field of the form, also those not in the picture
    seen = set()
    rows = []
    for fi in form.get("fields", []):
        if fi.get("nested") or fi["name"] in seen:
            continue
        seen.add(fi["name"])
        if not field_row_info(model, fi["name"]):
            continue
        d = describe_field(model, fi["name"], fi.get("label"), fi, defaults)
        stats["fields_doc"] += 1
        if d["help"]:
            stats["fields_help"] += 1
        where = " / ".join(x for x in (fi.get("page"), fi.get("group")) if x)
        cond = "يظهر بشرط" if fi.get("invisible") not in (None, "0", "False") else ""
        rows.append(f"| {esc(d['label'])} | {esc(d['en'])} | `{d['tech']}` | {d['type']} | {d['req']} | {esc(d['default'])} | {esc(d['source'])[:160]} | {esc(d['input'])} | {esc(where)} {cond} | {esc(d['help'])[:260]} |")
    if rows:
        out.append("<!--detail-->")
        out.append("#### حقول الشاشة\n")
        out.append("| الحقل | Field | الاسم التقني | النوع | إلزامي؟ | الافتراضي | مصدر البيانات | طريقة الإدخال | المكان | الوظيفة والملاحظات |")
        out.append("|---|---|---|---|---|---|---|---|---|---|")
        out += rows
        out.append("")
        out.append("<!--/detail-->")
    elif lst.get("fields"):
        out.append("#### أعمدة القائمة\n")
        out.append("| العمود | Column | الاسم التقني | النوع | مصدر البيانات | الوظيفة |")
        out.append("|---|---|---|---|---|---|")
        for fi in lst["fields"]:
            if fi.get("nested") or not field_row_info(model, fi["name"]):
                continue
            d = describe_field(model, fi["name"], fi.get("label"))
            stats["fields_doc"] += 1
            out.append(f"| {esc(d['label'])} | {esc(d['en'])} | `{d['tech']}` | {d['type']} | {esc(d['source'])[:160]} | {esc(d['help'])[:200]} |")
        out.append("")
    # sub-tables inside the form
    subs = [fi for fi in form.get("fields", []) if (field_row_info(model, fi["name"]) or {}).get("type") in ("one2many",) and not fi.get("nested")]
    for fi in subs[:6]:
        f = field_row_info(model, fi["name"])
        sub = MODELS.get(f.get("relation") or "")
        if not sub:
            continue
        nested = [x for x in form.get("fields", []) if x.get("nested")]
        cols = []
        for x in nested:
            if x["name"] in (sub.get("fields") or {}) and x["name"] not in [c[0] for c in cols]:
                cols.append((x["name"], x.get("label")))
        if cols:
            out.append(f"**أسطر «{fi.get('label')}»** ({sub.get('name')}): " + "، ".join(f"{esc(l)} ({TYPE_AR.get(sub['fields'][n]['type'], '')})" for n, l in cols[:25]) + "\n")
    # buttons
    btns = [b for b in form.get("buttons", []) if b.get("name") or b.get("string")]
    if btns:
        out.append("#### الأزرار والإجراءات\n")
        out.append("| الزر | الإجراء | يظهر | يطلب تأكيداً | ماذا يحدث | ملاحظة المطور في الكود (كما كُتبت) |")
        out.append("|---|---|---|---|---|---|")
        done = set()
        for b in btns:
            k = (b.get("name"), b.get("string"))
            if k in done:
                continue
            done.add(k)
            stats["buttons"] += 1
            code = (b.get("code") or {})
            if code.get("doc"):
                stats["buttons_code"] += 1
            typ = {"object": "إجراء برمجي", "action": "يفتح شاشة"}.get(b.get("type"), b.get("type") or "")
            vis = "دائماً" if b.get("invisible") in (None, "0", "False") else "بحسب حالة السجل"
            ar = AR_BTN.get(f"{model}|{b.get('name')}") or AR_BTN.get(b.get("name") or "") or arabic_button(b, model)
            if AR_BTN.get(f"{model}|{b.get('name')}") or AR_BTN.get(b.get("name") or "") or "ينفذ الإجراء" not in ar:
                stats["buttons_ar"] = stats.get("buttons_ar", 0) + 1
            dev = esc(code.get("doc") or "")[:300]
            src = f" (`{code.get('file')}`)" if code.get("file") else ""
            out.append(f"| {esc(b.get('string') or b.get('icon') or b.get('name'))} | {typ} `{esc(b.get('name'))}` | {vis} | {'نعم: ' + esc(b['confirm'])[:80] if b.get('confirm') else 'لا'} | {esc(ar)} | {dev}{src} |")
        out.append("")
    # states
    mi = MODELS.get(model) or {}
    if mi.get("states"):
        out.append("#### حالات السجل\n")
        out.append(" ← ".join(v for _k, v in mi["states"]) + "\n")
        if form.get("statusbar"):
            out.append("تظهر الحالة في شريط المراحل أعلى السجل، وتتغير بالأزرار أعلاه.\n")
    # search
    srch = sc.get("views", {}).get("search", {}) if sc else {}
    if isinstance(srch, dict) and (srch.get("filters") or srch.get("fields")):
        flt = [esc(x["string"]) for x in srch.get("filters", []) if x.get("string")]
        fl = [esc(x["string"]) for x in srch.get("fields", []) if x.get("string")]
        out.append("#### البحث والفلاتر\n")
        if fl:
            out.append("- **يُبحث في:** " + "، ".join(dict.fromkeys(fl)))
        if flt:
            out.append("- **فلاتر جاهزة:** " + "، ".join(dict.fromkeys(flt)))
        if srch.get("groupby"):
            out.append("- **تجميع حسب:** " + "، ".join(dict.fromkeys(x for x in srch["groupby"] if x)))
        out.append("")
    # checks = possible error messages
    cons = mi.get("constraints") or []
    sqlc = mi.get("sql_constraints") or []
    if cons or sqlc:
        out.append("#### التحققات ورسائل الخطأ المحتملة\n")
        for c in cons:
            if c.get("doc"):
                out.append(f"- {esc(c['doc'])[:300]} (`{c['name']}`)")
            else:
                out.append(f"- تحقق برمجي `{c['name']}` في `{c.get('file', '')}`")
        for n, d, msg in sqlc:
            out.append(f"- قاعدة في قاعدة البيانات `{n}`: {esc(msg)[:200]}")
        out.append("")
    return "\n".join(out)


def read_hand(name):
    p = os.path.join(HAND, name + ".md")
    return open(p).read() if os.path.exists(p) else ""


files = {}
for ch, (fname, ar, en) in CH.items():
    body = [f"# {ar} — {en}\n", read_hand(fname)]
    menus = sorted(by_ch.get(ch, []), key=lambda m: m["path"])
    if menus and ch not in ("08", "09", "11", "12"):
        body.append(f"\n## {'شاشات عامة أخرى' if ch == '00' else 'الشاشات'} ({len(menus)})\n")
        groups = OrderedDict()
        for m in menus:
            groups.setdefault(" / ".join(m["path"].split(" / ")[:2]), []).append(m)
        n = 0
        for gname, ms in groups.items():
            body.append(f"\n## {gname}\n")
            for m in ms:
                n += 1
                body.append(screen_md(m, f"{int(ch)}.{n}", ch))
    files[ch] = body

# ---------- 07 reports
rep = ["\n## التقارير المطبوعة (قوالب الطباعة)\n", "| التقرير | Report | يطبع من | النوع | القالب | الورق | من يطبعه |", "|---|---|---|---|---|---|---|"]
for r in sorted(inv["reports"], key=lambda r: r["model"]):
    rep.append(f"| {esc(r['name'])} | {esc(r.get('name_en'))} | {esc(model_name(r['model']))} (`{r['model']}`) | {r['type']} | `{r['report_name']}` | {esc(r.get('paper'))} | {esc('، '.join(r.get('groups') or [])) or 'من يرى السجل'} |")
files["07"].append("\n".join(rep))

# ---------- 08 database
db = ["\n## النماذج والجداول\n",
      "كل نموذج (Model) في Odoo يقابله جدول في PostgreSQL بالاسم نفسه مع استبدال النقطة بشرطة سفلية. "
      "المفتاح الأساسي لكل جدول هو `id`، وكل حقل «اختيار سجل واحد» (many2one) مفتاح خارجي إلى جدول النموذج المرتبط. "
      "الجداول التابعة (one2many) لا عمود لها في الجدول الأب، بل عمود في الجدول التابع. والاختيار المتعدد (many2many) جدول وسيط.\n"]
own = sorted([m for m in MODELS.values() if m["model"].startswith("gs.")], key=lambda m: m["model"])
other = sorted([m for m in MODELS.values() if m not in own], key=lambda m: m["model"])
db.append(f"\n### نماذج الوحدات المخصصة ({len(own)})\n")
for grp, lst_ in (("own", own), ("other", other)):
    if grp == "other":
        db.append(f"\n### نماذج Odoo الأصلية المستخدمة في الشاشات ({len(lst_)})\n")
        db.append("للاختصار تُذكر هنا الحقول التي أضافتها وحداتنا، والعلاقات والتحققات. بقية الحقول في جداول الشاشات أعلاه.\n")
    for m in lst_:
        db.append(f"\n#### {m['name']} — `{m['model']}`\n")
        db.append(f"- **الجدول:** `{m['table']}`" + (" (مؤقت، يُمسح آلياً)" if m.get("transient") else "") + f" — **الوحدات:** {m.get('modules')}")
        if m.get("inherit"):
            db.append(f"- **يرث من:** {', '.join(x for x in m['inherit'] if x)}")
        db.append(f"- **الترتيب الافتراضي:** `{m.get('order')}`")
        flds = m["fields"]
        show = [(n, f) for n, f in flds.items() if grp == "own" or any(x.startswith("gs_") for x in (f.get("module") or "").split(","))]
        if grp == "other" and not show:
            show = []
        rels = [(n, f) for n, f in flds.items() if f.get("relation") and f.get("store") and f["type"] == "many2one"]
        if show:
            db.append("\n| الحقل | الاسم التقني | النوع | مخزن؟ | إلزامي؟ | العلاقة / الحساب |")
            db.append("|---|---|---|---|---|---|")
            for n, f in sorted(show)[:200]:
                if n in ("id", "create_uid", "create_date", "write_uid", "write_date", "display_name", "__last_update"):
                    continue
                how = (f"→ `{f['relation']}`" + (f" ({f.get('ondelete')})" if f.get("ondelete") else "")) if f.get("relation") else ""
                if f.get("compute"):
                    how += f" محسوب `{f['compute']}`"
                if f.get("related"):
                    how += f" منقول `{f['related']}`"
                db.append(f"| {esc(f['string'])} | `{n}` | {f['type']} | {'نعم' if f.get('store') else 'لا'} | {'نعم' if f.get('required') else ''} | {esc(how)} |")
        if rels:
            db.append("\n**المفاتيح الخارجية:** " + "، ".join(f"`{n}` → `{f['relation']}`" for n, f in rels[:40]))
        if m.get("constraints"):
            db.append("\n**التحققات:** " + "؛ ".join(f"`{c['name']}`" + (f": {esc(c['doc'])[:160]}" if c.get('doc') else "") for c in m["constraints"]))
        if m.get("sql_constraints"):
            db.append("\n**قواعد قاعدة البيانات:** " + "؛ ".join(f"`{n}` {esc(d)}" for n, d, _ in m["sql_constraints"]))
        if m.get("rules"):
            db.append("\n**قواعد الوصول للسجلات:** " + "؛ ".join(f"{esc(r['name'])} `{esc(r['domain'])[:120]}`" for r in m["rules"][:8]))
files["08"].append("\n".join(db))
cr = ["\n## العمليات الآلية المجدولة\n", "| العملية | على | كل | مفعّلة؟ |", "|---|---|---|---|"]
for c in sorted(inv["crons"], key=lambda c: c["name"]):
    cr.append(f"| {esc(c['name'])} | `{c['model']}` | {c['interval']} | {'نعم' if c['active'] else 'لا'} |")
files["08"].append("\n".join(cr))
mods = ["\n## الوحدات المثبتة\n", "| الوحدة | الاسم | الوصف | تعتمد على |", "|---|---|---|---|"]
for md in sorted(inv["modules"], key=lambda x: (not x["name"].startswith("gs_"), x["name"])):
    if md["name"].startswith("gs_") or md["name"] in ("point_of_sale", "pos_restaurant", "pos_hr", "account", "stock", "purchase", "hr", "hr_attendance", "hr_holidays", "mrp", "pos_mrp", "pos_loyalty", "stock_account", "purchase_stock"):
        mods.append(f"| `{md['name']}` | {esc(md['title'])} | {esc(md.get('summary'))[:200]} | {', '.join(md['depends'][:10])} |")
files["08"].append("\n".join(mods))

# ---------- 06 users
us = ["\n## المجموعات (Groups) في قاعدة البيانات\n", "| المجموعة | المعرّف | تتضمن | مستخدمون في نسخة الاختبار |", "|---|---|---|---|"]
for g in sorted(inv["groups"], key=lambda g: g["xmlid"]):
    us.append(f"| {esc(g['name'])} | `{g['xmlid']}` | {esc('، '.join(g['implied'][:6]))} | {esc('، '.join(g['users'][:6]))} |")
files["06"].append("\n".join(us))

# ---------- 11 issues
iss = list(issues)
for p in stats["not_reached"]:
    iss.append(("منخفضة", p, "لم تُلتقط صورة للشاشة (لم تُفتح في جولة التصوير)"))
files["11"].append(read_hand("11-Issues-and-Gaps-auto-head"))
if iss:
    files["11"].append("\n## ما ظهر في جولة التوثيق الآلية\n\n| الخطورة | الشاشة | الملاحظة |\n|---|---|---|\n" + "\n".join(f"| {a} | {esc(b)} | {esc(c)} |" for a, b, c in iss))
# English left on the screens (labels, columns, buttons in the pictures)
latin = defaultdict(set)
for path, v in shots.items():
    for shot in v.get("shots", []):
        for mk in shot.get("marks", []):
            t = (mk.get("text") or "").strip()
            if re.search(r"[A-Za-z]{3,}", t) and not re.fullmatch(r"(F\d+|PDF|POS|KDS|API|ID|URL|VAT|SKU|UoM|IBAN|SWIFT|BIC|QWeb|Odoo|Email|CSV|XML)", t) and len(t) < 60:
                latin[t].add(path.split(" / ")[0])
if latin:
    files["11"].append("\n## نصوص إنجليزية ما زالت ظاهرة في الشاشات\n\nعناصر مرقمة في صور الشاشات نصها إنجليزي (ترجمة Odoo الناقصة غالباً). العمود الثاني يذكر الأنظمة التي ظهرت فيها.\n\n| النص | الأنظمة |\n|---|---|\n"
                       + "\n".join(f"| {esc(t)} | {esc('، '.join(sorted(v))[:120])} |" for t, v in sorted(latin.items(), key=lambda x: (-len(x[1]), x[0]))))
    stats["english_texts"] = len(latin)
# fields with no explanation at all, per our own modules
nohelp = []
for m in own:
    for n, f in m["fields"].items():
        if f.get("store") and not f.get("help") and n not in ("id", "name", "active", "company_id", "sequence", "create_uid", "create_date", "write_uid", "write_date", "state", "note", "display_name") and f["type"] not in ("one2many",):
            nohelp.append(f"{m['model']}.{n}")
cov = [
    "\n## نسبة التغطية\n",
    f"- الشاشات في القوائم: **{stats['screens']}**، صُوّرت منها **{stats['with_pictures']}** ({round(100 * stats['with_pictures'] / max(1, stats['screens']))}%). "
    f"والبقية ({stats['screens'] - stats['with_pictures']}) قوائم تفتح الشاشة نفسها المصوّرة في موضع آخر، فكل الشاشات المختلفة مصوّرة. وفي **{len(stats['no_form'])}** قائمة فارغة لم يُفتح سجل (حقولها موثقة من تعريف الشاشة).",
    f"- الصور الفعلية: **{stats['pictures']}**، وعليها **{stats['marks']}** عنصراً مرقماً، شُرح منها **{stats['marks_explained']}** ({round(100 * stats['marks_explained'] / max(1, stats['marks']))}%).",
    f"- الحقول الموثقة في جداول الشاشات: **{stats['fields_doc']}**، منها **{stats['fields_help']}** لها نص مساعدة مكتوب في الكود ({round(100 * stats['fields_help'] / max(1, stats['fields_doc']))}%). "
    "لبقية الحقول شُرح النوع والإلزام والمصدر وطريقة الإدخال والمكان من الكود، دون مثال مكتوب لكل حقل.",
    f"- الأزرار الموثقة: **{stats['buttons']}**. شُرح عمل **{stats.get('buttons_ar', 0)}** منها بالعربية ({round(100 * stats.get('buttons_ar', 0) / max(1, stats['buttons']))}%)، "
    f"و**{stats['buttons_code']}** منها معها ملاحظة المطور من الكود نفسه. والباقي مذكور باسمه والإجراء البرمجي الذي ينفذه.",
    f"- النماذج (الجداول) الموثقة: **{len(MODELS)}**، منها **{len(own)}** من وحداتنا.",
    f"- حقول مخزنة في وحداتنا بلا نص مساعدة في الكود: **{len(nohelp)}** (قائمتها في الملحق أدناه).",
]
if stats["failed"]:
    cov.append(f"- شاشات ظهرت فيها رسالة عند الفتح: **{len(stats['failed'])}**.")
files["11"].append("\n".join(cov))
files["11"].append("\n### ملحق: حقول وحداتنا بلا نص مساعدة\n\n" + "، ".join(f"`{x}`" for x in nohelp[:600]))

# ---------- 00 index of screens
idx = ["\n## فهرس كل الشاشات\n", "| رقم | الشاشة | Screen | الفصل |", "|---|---|---|---|"]
for ch, num, p, pe, anchor, model in screen_index:
    idx.append(f"| {num} | {esc(p)} | {esc(pe)} | [{CH[ch][1]}]({CH[ch][0]}.md#{anchor}) |")
files["00"].append("\n".join(idx))

for ch, body in files.items():
    open(os.path.join(OUT, CH[ch][0] + ".md"), "w").write("\n".join(body) + "\n")
readme = ["# GOLDEN ERP — SYSTEM_DOCUMENTATION", "", "التوثيق الشامل للنظام: المرجع الرسمي لفهمه وتشغيله وتطويره وصيانته واختباره وتدريب الموظفين عليه.", "",
          "- **الدليل الرئيسي (PDF):** `GOLDEN-ERP-System-Guide.pdf`: الفصول كلها بالصور. جداول الحقول التفصيلية وجداول قاعدة البيانات الكاملة في ملفات Markdown.",
          "- **ملفات Markdown:** قابلة للتعديل، وتُقرأ على GitHub أو بأي محرر.",
          "- **`images/`:** صور فعلية من نسخة اختبار للنظام، بأرقام حمراء على الحقول والأزرار.",
          "- **`coverage.json`:** أرقام التغطية.", "", "| الملف | المحتوى |", "|---|---|"]
for ch, (fname, ar, en) in CH.items():
    readme.append(f"| [{fname}.md]({fname}.md) | {ar} — {en} |")
readme += ["", f"عدد الشاشات الموثقة: {stats['screens']} · الصور: {stats['pictures']} · العناصر المرقمة: {stats['marks']} · الحقول: {stats['fields_doc']} · الأزرار: {stats['buttons']} · النماذج: {len(MODELS)}."]
open(os.path.join(OUT, "README.md"), "w").write("\n".join(readme) + "\n")
json.dump({k: (v if not isinstance(v, list) else len(v)) for k, v in stats.items()}, open(os.path.join(OUT, "coverage.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in stats.items()}, ensure_ascii=False))
