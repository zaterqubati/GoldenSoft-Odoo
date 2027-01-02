"""Writes COMPLETE_SCREEN_INVENTORY.md, DATABASE_RELATIONSHIPS.md and the matrix part of
PERMISSIONS_MATRIX.md from the test-copy inventory (2 Jan 2027), the ready roles in the code and
the required-screens map (required.py). Usage: gen.py <inventory.json> <repo> <out dir>"""
import json, os, re, sys, glob
from collections import defaultdict, OrderedDict
sys.path.insert(0, os.path.dirname(__file__))
from required import REQ

INV, REPO, OUT = sys.argv[1:4]
d = json.load(open(INV))
M, S = d["models"], d["screens"]
os.makedirs(OUT, exist_ok=True)

def esc(t):
    return ("" if t is None else str(t)).replace("|", "\\|").replace("\n", " ").strip()

# functional evidence: models whose operations were run and read back, by the tests of 31 Dec - 2 Jan
TESTED = {
    "pos.order": "يوم كاشير كامل، الطاولات، التدقيق المالي", "pos.session": "فتح وإغلاق ومطابقة الصندوق",
    "pos.payment": "نقدي وبطاقة ومختلط ومنع التكرار", "pos.config": "إعداد الكاشير والطابعات ونوع البيع",
    "pos.preset": "العودة حسب نوع البيع", "restaurant.floor": "نقل ودمج وتقسيم", "restaurant.table": "نقل ودمج وتقسيم",
    "pos.printer": "طباعة المطبخ والفاتورة", "gs.kitchen.station": "حالات المطبخ", "gs.receipt.design": "نموذجا Full وShort",
    "mrp.bom": "خصم المقادير", "product.template": "الأصناف والأرقام", "product.product": "المكونات", "stock.quant": "الجرد",
    "stock.picking": "استلام المشتريات وصرف الكاشير", "stock.move": "حركات المقادير", "stock.move.line": "حركات المقادير",
    "purchase.order": "دورة الشراء", "purchase.requisition": "دورة الشراء", "account.move": "قيود الورديات والفواتير",
    "account.payment": "المرجع وفصل المهام", "account.account": "دليل الحسابات", "res.currency": "الدفع بعملات",
    "gs.account.report": "تقارير الحسابات", "gs.report": "12 تقريراً", "gs.payslip": "الرواتب", "gs.payslip.run": "المسير",
    "gs.salary.advance": "السلف", "gs.hr.permission": "الأذونات", "gs.hr.custody": "العهد", "gs.hr.violation": "المخالفات",
    "gs.hr.settlement": "المخالصة", "gs.hr.training": "التدريب", "gs.hr.appraisal": "التقييم", "gs.hr.document": "الوثائق",
    "hr.employee": "الموظفون والرقم السري", "gs.role": "الأدوار", "gs.permission": "الكتالوج", "gs.user.role": "الإسناد",
    "gs.sod.policy": "فصل المهام", "gs.approval": "الاعتمادات", "gs.audit.log": "التدقيق", "gs.audit.rule": "التدقيق",
    "gs.effective.permission": "الصلاحيات الفعلية", "gs.table.reservation": "الحجوزات", "gs.waiter.device": "ربط الهاتف",
    "gs.delivery.settings": "واجهة التوصيل", "gs.dev.screen": "لوحة المطور", "gs.dev.panel": "لوحة المطور",
    "gs.license.wizard": "الترخيص", "loyalty.program": "العروض", "gs.pos.event": "سجل الكاشير", "res.partner": "العملاء والموردون",
}
# screens with a known gap (see part B)
GAPS = {
    "account.move": "الفاتورة الخلفية لا تحرك المخزون؛ لا فرع ولا سنة مالية",
    "account.payment": "لا مركز تكلفة ولا حساب مقابل حر",
    "account.account": "لا مستوى ولا طبيعة ولا «يقبل الحركة»",
    "res.company": "لا رمز ولا اسم إنجليزي ولا حالة",
    "account.analytic.account": "لا مركز أب ولا فرع",
    "res.partner": "لا رصيد افتتاحي",
    "mrp.bom": "لا نسبة فاقد",
    "restaurant.table": "لا حالة «بانتظار التنظيف»",
}
TECH = ("ir.", "base.", "res.config", "mail.", "discuss.", "utm.", "link.tracker", "spreadsheet", "calendar.", "res.lang",
        "base", "payment.provider", "res.role", "res.groups", "res.users")

def unit_of(path):
    return path.split(" / ")[0]

ABBR = {"نقطة البيع": "POS", "الحسابات": "ACC", "الفوترة": "INV", "المخزون": "STK", "المشتريات": "PUR", "الإنتاج": "MRP",
        "الموظفون": "HR", "الرواتب": "PAY", "الإجازات": "LEV", "الحضور": "ATT", "الصلاحيات": "SEC", "الإعدادات": "SYS",
        "التطبيقات": "APP", "التقويم": "CAL", "المحادثات": "MSG", "لوحات المتابعة": "DSH", "متتبع الرابط": "UTM", "الشاشة الرئيسية": "HOM"}

reports_by_model = defaultdict(list)
for r in d["reports"]:
    reports_by_model[r["model"]].append(r["name"])

# ---------------- part A: every screen that exists
rows = defaultdict(list)
counts = defaultdict(int)
seen_actions = {}
for m in sorted(d["menus"], key=lambda x: x["path"]):
    u = unit_of(m["path"])
    counts[u] += 1
    code = f"SCR-{ABBR.get(u, 'OTH')}-{counts[u]:03d}"
    model = m.get("model") or ""
    sc = S.get(str(m.get("action_id")), {}) if m["action_type"] == "ir.actions.act_window" else {}
    form = sc.get("views", {}).get("form", {}) if sc else {}
    form = form if isinstance(form, dict) else {}
    fields = [f for f in form.get("fields", []) if not f.get("nested")]
    flabels = list(OrderedDict.fromkeys(esc(f.get("label")) for f in fields if f.get("label")))
    if not flabels:
        lst = sc.get("views", {}).get("list", {}) if sc else {}
        lst = lst if isinstance(lst, dict) else {}
        flabels = list(OrderedDict.fromkeys(esc(f.get("label")) for f in lst.get("fields", []) if f.get("label") and not f.get("nested")))
    btns = list(OrderedDict.fromkeys(esc(b.get("string")) for b in form.get("buttons", []) if b.get("string")))
    mi = M.get(model, {})
    rel = sorted({f["relation"] for n, f in mi.get("fields", {}).items() if f.get("relation") and f.get("store")
                  and n in {x["name"] for x in fields}})
    acl = [a for a in mi.get("acl", []) if a.get("kind") != "restriction"]
    perms = "؛ ".join(f"{esc(a['group'])}" + "(" + "".join(x for x, k in (("ع", "read"), ("ت", "write"), ("إ", "create"), ("ح", "unlink")) if a.get(k)) + ")" for a in acl[:6])
    if m["action_type"] != "ir.actions.act_window":
        kind = {"ir.actions.client": "شاشة خاصة", "ir.actions.server": "إجراء"}.get(m["action_type"], m["action_type"])
        status, test = "تعمل (فتح فقط)", f"{kind}: فُتحت بلا خطأ"
    elif model in GAPS:
        status, test = "موجودة ولكن غير مكتملة", (f"تعمل ({TESTED[model]})؛ " if model in TESTED else "فُتحت بلا خطأ؛ ") + GAPS[model]
    elif model in TESTED:
        status, test = "مكتملة وتعمل", f"اختُبرت عملياتها: {TESTED[model]}"
    elif model.startswith(TECH):
        status, test = "إعداد تقني من Odoo", "فُتحت بلا خطأ"
    else:
        status, test = "تعمل (فتح فقط)", "فُتحت بلا خطأ، ولم تُختبر عملياتها بعد"
    dup = ""
    if m.get("action_id") in seen_actions:
        dup = f" (نفس شاشة {seen_actions[m['action_id']]})"
    else:
        seen_actions[m.get("action_id")] = code
    rows[u].append(f"| {code} | {esc(m['path'].split(' / ', 1)[-1])}{dup} | {esc((mi.get('name') or ''))} | "
                   f"{len(flabels)}: {'، '.join(flabels[:12])}{' …' if len(flabels) > 12 else ''} | "
                   f"{'، '.join(btns[:8]) or '—'} | `{esc(model) or m['action_type']}` `{esc(mi.get('table', ''))}` | "
                   f"{'، '.join(f'`{r}`' for r in rel[:8]) or '—'} | {perms or esc('، '.join(m.get('groups') or [])) or '—'} | "
                   f"{esc('، '.join(reports_by_model.get(model, [])[:3])) or '—'} | {status} | {esc(test)} |")

st = defaultdict(int)
for u, rs in rows.items():
    for r in rs:
        st[r.split(" | ")[-2]] += 1

out = ["# COMPLETE_SCREEN_INVENTORY — جرد الشاشات الكامل", "",
       "**المصدر:** نسخة اختبار من الفرع الرئيسي في 2 يناير 2027، بُنيت من الصفر وفيها بيانات مطعم. الحقول والأزرار مقروءة من تعريف الشاشات نفسه، "
       "والحالة من نتائج الفحوص الآلية (فتح كل شاشة بـ 11 دوراً، ويوم الكاشير، والطاولات، والتدقيق المالي، والمشتريات، والموارد البشرية، "
       "والصلاحيات، و249 اختباراً برمجياً). لم يُفترض أن شاشة تعمل لأنها ظهرت فقط: «تعمل (فتح فقط)» تعني أنها فُتحت بلا خطأ ولم تُختبر عملياتها.", "",
       "## الجزء أ: الشاشات الموجودة", "",
       f"عدد الشاشات في القوائم: **{sum(len(v) for v in rows.values())}**.", "",
       "| الحالة | العدد |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(st.items(), key=lambda x: -x[1])] + [""]
for u in sorted(rows, key=lambda x: ABBR.get(x, "ZZ")):
    out += [f"### {u}", "", "| الرمز | الشاشة | البيانات | الحقول | الأزرار | مصدر البيانات والجدول | الجداول المرتبطة | الصلاحيات (ع قراءة، ت تعديل، إ إنشاء، ح حذف) | التقارير المرتبطة | الحالة | نتيجة الاختبار |",
            "|---|---|---|---|---|---|---|---|---|---|---|"] + rows[u] + [""]

# ---------------- part B: the screens asked for
LBL = {"C": "مكتملة وتعمل", "P": "موجودة ولكن غير مكتملة", "E": "موجودة وبها أخطاء", "M": "غير موجودة وتحتاج إلى تطوير"}
bst = defaultdict(int)
for r in REQ:
    bst[r[3]] += 1
out += ["## الجزء ب: الشاشات المطلوبة في خطة التطوير ومقابلها اليوم", "",
        "كل بند من طلب «مشروع تطوير جولدن ERP» مقابَل بما يوجد فعلاً في النظام.", "",
        "| الحالة | العدد |", "|---|---|"] + [f"| {LBL[k]} | {bst[k]} |" for k in "CPEM"] + [""]
cur = None
for i, (unit, screen, where, s, gap) in enumerate(REQ, 1):
    if unit != cur:
        out += ["", f"### {unit}", "", "| الرمز | الشاشة المطلوبة | أين هي اليوم | الحالة | الناقص أو الخطأ |", "|---|---|---|---|---|"]
        cur = unit
    out.append(f"| REQ-{i:03d} | {esc(screen)} | {esc(where)} | {LBL[s]} | {esc(gap) or '—'} |")
open(os.path.join(OUT, "COMPLETE_SCREEN_INVENTORY.md"), "w").write("\n".join(out) + "\n")

# ---------------- database relationships
own = sorted([m for m in M.values() if m["model"].startswith("gs.")], key=lambda m: m["model"])
core = ["res.company", "res.partner", "res.currency", "account.account", "account.journal", "account.move", "account.move.line",
        "account.payment", "account.tax", "account.analytic.account", "product.template", "product.product", "product.category",
        "uom.uom", "stock.warehouse", "stock.location", "stock.picking", "stock.move", "stock.quant", "stock.lot", "mrp.bom",
        "mrp.bom.line", "purchase.order", "purchase.order.line", "pos.config", "pos.session", "pos.order", "pos.order.line",
        "pos.payment", "pos.payment.method", "pos.preset", "pos.category", "restaurant.floor", "restaurant.table", "pos.prep.order",
        "hr.employee", "hr.department", "hr.job", "hr.attendance", "hr.leave", "res.users"]
db = ["# DATABASE_RELATIONSHIPS — بنية قاعدة البيانات والعلاقات", "",
      "**قاعدة البيانات:** PostgreSQL، وكل نموذج Odoo جدول، اسمه النموذج مع شرطة سفلية بدل النقطة. المفتاح الأساسي `id` في كل جدول.",
      "**أنواع العلاقات:** حقل «اختيار سجل» (many2one) مفتاح خارجي، والجدول التابع (one2many) عموده في الجدول التابع، والاختيار المتعدد (many2many) جدول وسيط.", "",
      f"**الحجم:** {len(M)} نموذجاً تخدمها الشاشات، منها {len(own)} من وحدات GOLDEN ERP.", "",
      "## الجداول الأساسية وعلاقاتها", ""]
for mn in core + [m["model"] for m in own]:
    m = M.get(mn)
    if not m:
        continue
    fks = [(n, f) for n, f in m["fields"].items() if f.get("type") == "many2one" and f.get("store") and f.get("relation")
           and n not in ("create_uid", "write_uid")]
    o2m = [(n, f) for n, f in m["fields"].items() if f.get("type") == "one2many" and f.get("relation")]
    m2m = [(n, f) for n, f in m["fields"].items() if f.get("type") == "many2many" and f.get("store") and f.get("relation")]
    comp = [n for n, f in m["fields"].items() if f.get("compute") and f.get("store")]
    db += [f"### {esc(m['name'])} — `{mn}` (الجدول `{m['table']}`)", ""]
    if fks:
        db.append("- **مفاتيح خارجية:** " + "، ".join(f"`{n}` ← `{f['relation']}`" + (f" ({f.get('ondelete')})" if f.get("ondelete") and f.get("ondelete") != "set null" else "") for n, f in fks[:30]))
    if o2m:
        db.append("- **جداول تابعة:** " + "، ".join(f"`{n}` → `{f['relation']}`" for n, f in o2m[:15]))
    if m2m:
        db.append("- **اختيار متعدد:** " + "، ".join(f"`{n}` ↔ `{f['relation']}`" for n, f in m2m[:10]))
    if comp:
        db.append("- **حقول محسوبة مخزنة:** " + "، ".join(f"`{n}`" for n in comp[:20]))
    if m.get("constraints"):
        db.append("- **تحققات:** " + "، ".join(f"`{c['name']}`" for c in m["constraints"][:12]))
    if m.get("sql_constraints"):
        db.append("- **قواعد قاعدة البيانات:** " + "، ".join(f"`{n}`" for n, _d, _m in m["sql_constraints"][:10]))
    db.append("")
db += ["## العمليات المجدولة", "", "| العملية | النموذج | كل |", "|---|---|---|"]
db += [f"| {esc(c['name'])} | `{c['model']}` | {c['interval']} |" for c in sorted(d["crons"], key=lambda c: c["name"]) if c["active"]]
open(os.path.join(OUT, "DATABASE_RELATIONSHIPS.md"), "w").write("\n".join(db) + "\n")

# ---------------- the ready roles x screens (from the code)
perm_code = {}
for f in glob.glob(os.path.join(REPO, "addons/*/data/*perm*.xml")):
    for rid, code in re.findall(r'<record id="([^"]+)" model="gs.permission">.*?<field name="code">([^<]+)</field>', open(f).read(), re.S):
        perm_code[rid] = code
roles = []
for f in glob.glob(os.path.join(REPO, "addons/*/data/*role*.xml")):
    for block in re.findall(r'<record id="[^"]+" model="gs.role">(.*?)</record>', open(f).read(), re.S):
        name = re.search(r'<field name="name">([^<]+)</field>', block)
        refs = re.findall(r"ref\('([^']+)'\)", block)
        codes = [perm_code.get(r.split(".")[-1]) for r in refs if perm_code.get(r.split(".")[-1])]
        if name:
            roles.append((name.group(1), codes))
ops = ["view", "create", "update", "delete", "approve", "cancel", "print", "export", "close", "reopen"]
oplab = {"view": "ع", "create": "إ", "update": "ت", "delete": "ح", "approve": "ا", "cancel": "ل", "print": "ط", "export": "ص", "close": "غ", "reopen": "ف"}
screens = sorted({c.rsplit(".", 1)[0] for _, cs in roles for c in cs})
pm = ["| الشاشة | " + " | ".join(r for r, _ in roles) + " |", "|---|" + "---|" * len(roles)]
for s in screens:
    cells = []
    for _, cs in roles:
        have = "".join(oplab[o] for o in ops if f"{s}.{o}" in cs)
        cells.append(have or "—")
    pm.append(f"| {esc(M.get(s, {}).get('name') or s)} `{s}` | " + " | ".join(cells) + " |")
open(os.path.join(OUT, "_roles_matrix.md"), "w").write("\n".join(pm) + "\n")
print(json.dumps({"screens": sum(len(v) for v in rows.values()), "status": st, "required": {LBL[k]: bst[k] for k in "CPEM"},
                  "roles": len(roles), "perm_codes": len(perm_code)}, ensure_ascii=False))
