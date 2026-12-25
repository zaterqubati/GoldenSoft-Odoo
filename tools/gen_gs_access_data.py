"""Generates addons/gs_access/data/gs_permissions.xml and gs_roles.xml.

Edit the tables below and run:  python3 tools/gen_gs_access_data.py
Every permission = one operation on one screen (model). Modules added later
register their own permissions in their own data files (same record shape).
"""
from pathlib import Path
from xml.sax.saxutils import escape

OPS = ["view", "create", "update", "delete", "approve", "cancel", "print", "export", "close", "reopen"]
OP_AR = {"view": "عرض", "create": "إنشاء", "update": "تعديل", "delete": "حذف", "approve": "اعتماد",
         "cancel": "إلغاء", "print": "طباعة", "export": "تصدير", "close": "إغلاق", "reopen": "إعادة فتح"}
CRUD = ["view", "create", "update", "delete"]

# (odoo module, model, Arabic screen name, Golden Soft unit, operations)
SCREENS = [
    ("point_of_sale", "pos.order", "طلبات الكاشير", "المطاعم", CRUD + ["cancel", "print", "export"]),
    ("point_of_sale", "pos.session", "ورديات الكاشير", "المطاعم", ["view", "create", "update", "close"]),
    ("point_of_sale", "pos.config", "إعدادات الكاشير", "المطاعم", ["view", "create", "update"]),
    ("point_of_sale", "pos.payment", "مدفوعات الكاشير", "المطاعم", ["view", "export"]),
    ("product", "product.template", "الأصناف", "المطاعم", CRUD + ["export"]),
    ("account", "account.move", "القيود والفواتير", "الحسابات", CRUD + ["approve", "cancel", "print", "export", "reopen"]),
    ("account", "account.payment", "سندات القبض والصرف", "الحسابات", CRUD + ["approve", "cancel", "print", "export", "reopen"]),
    ("account", "account.account", "شجرة الحسابات", "الحسابات", ["view", "create", "update", "export"]),
    ("account", "account.journal", "اليوميات", "الحسابات", ["view", "create", "update"]),
    ("hr", "hr.employee", "الموظفون", "الموارد البشرية", ["view", "create", "update", "export"]),
    ("hr", "hr.department", "الأقسام", "الموارد البشرية", ["view", "create", "update"]),
    ("stock", "stock.quant", "المخزون الحالي والجرد", "المخزون", ["view", "update", "approve", "export"]),
    ("stock", "stock.picking", "الاستلام والتحويلات", "المخزون", CRUD + ["approve", "cancel", "print"]),
    ("base", "res.partner", "العملاء والموردون", "عام", CRUD + ["export"]),
]
MODELS = {m: (mod, ar) for mod, m, ar, unit, ops in SCREENS}

def pid(model, op):
    return f"perm_{model.replace('.', '_')}_{op}"

def all_of(model):
    return [op for mod, m, ar, unit, ops in SCREENS if m == model for op in ops]

def only(model, *ops):
    have = all_of(model)
    bad = [o for o in ops if o not in have]
    assert not bad, (model, bad)
    return list(ops)

# role code, Arabic name, default scope, implied standard groups, {model: ops}, description
ROLES = [
    ("system_admin", "مدير النظام", "all", ["base.group_system", "base.group_erp_manager"],
     {"res.partner": CRUD}, "المستخدمون والأدوار والإعدادات التقنية والترخيص. لا يعتمد المستندات المالية."),
    ("company_manager", "مدير الشركة", "company",
     ["point_of_sale.group_pos_manager", "account.group_account_manager", "account.group_account_user", "hr.group_hr_manager",
      "stock.group_stock_manager", "base.group_allow_export"],
     {m: all_of(m) for m in MODELS}, "كل الوحدات والاعتماد النهائي في جميع فروع شركته."),
    ("branch_manager", "مدير الفرع", "branch",
     ["point_of_sale.group_pos_manager", "stock.group_stock_user", "account.group_account_readonly", "hr.group_hr_user"],
     {"pos.order": all_of("pos.order"), "pos.session": all_of("pos.session"), "pos.config": only("pos.config", "view", "update"),
      "pos.payment": all_of("pos.payment"), "product.template": only("product.template", "view", "update"),
      "stock.quant": all_of("stock.quant"), "stock.picking": all_of("stock.picking"),
      "account.payment": only("account.payment", "view", "approve", "print"), "hr.employee": only("hr.employee", "view")},
     "الكاشير والمخزون والتقارير، واعتماد مستندات فرعه."),
    ("accountant", "المحاسب", "branch", ["account.group_account_user", "base.group_allow_export"],
     {"account.move": only("account.move", "view", "create", "update", "print", "export"),
      "account.payment": only("account.payment", "view", "create", "update", "print", "export"),
      "account.account": all_of("account.account"), "account.journal": only("account.journal", "view"),
      "res.partner": only("res.partner", "view", "create", "update", "export"), "pos.order": only("pos.order", "view")},
     "القيود والفواتير والسندات والتقارير. لا يعتمد ما أنشأه."),
    ("cashier", "أمين الصندوق", "branch", ["point_of_sale.group_pos_user"],
     {"pos.order": only("pos.order", "view", "create", "update", "print"), "pos.session": only("pos.session", "view", "create", "close"),
      "pos.payment": only("pos.payment", "view"), "res.partner": only("res.partner", "view", "create")},
     "فتح الوردية وإغلاقها والقبض والصرف النقدي."),
    ("storekeeper", "أمين المخزون", "branch", ["stock.group_stock_user"],
     {"stock.quant": only("stock.quant", "view", "update"), "stock.picking": only("stock.picking", "view", "create", "update", "print"),
      "product.template": only("product.template", "view")},
     "المكونات والاستلام والجرد والتحويلات."),
    ("hall_supervisor", "مشرف الصالة", "branch", ["point_of_sale.group_pos_user"],
     {"pos.order": only("pos.order", "view", "create", "update", "cancel", "print"), "pos.session": only("pos.session", "view"),
      "res.partner": only("res.partner", "view", "create")},
     "الكاشير والطاولات والحجوزات، واعتماد الإلغاء والخصم ضمن حده."),
    ("waiter", "النادل", "own", ["point_of_sale.group_pos_user"],
     {"pos.order": only("pos.order", "view", "create", "update")},
     "أخذ الطلبات على طاولاته وإرسالها للمطبخ."),
    ("cook", "الطباخ", "branch", ["point_of_sale.group_pos_user"],
     {"pos.order": only("pos.order", "view")},
     "شاشة المطبخ لمحطته."),
    ("hr_officer", "مسؤول الموارد البشرية", "department", ["hr.group_hr_user"],
     {"hr.employee": only("hr.employee", "view", "create", "update"), "hr.department": only("hr.department", "view")},
     "الموظفون والحضور والسلف وإعداد الرواتب."),
    ("hr_manager", "مدير الموارد البشرية", "company", ["hr.group_hr_manager", "base.group_allow_export"],
     {"hr.employee": all_of("hr.employee"), "hr.department": all_of("hr.department")},
     "كل ما سبق، واعتماد الرواتب والسلف."),
    ("auditor", "مراقب ومراجع", "company",
     ["account.group_account_readonly", "gs_access.group_access_auditor", "base.group_allow_export"],
     {m: [o for o in all_of(m) if o in ("view", "print", "export")] for m in MODELS},
     "عرض وطباعة وتصدير في كل الوحدات وسجل التدقيق، دون أي إنشاء أو تعديل أو حذف أو اعتماد."),
]

# role code: (max discount %, change price, cancel sent to kitchen, remove sent to kitchen)
POS_RIGHTS = {
    # discount ceiling, change price, cancel sent, remove sent, take payment
    "company_manager": (100, True, True, True, True),
    "branch_manager": (50, True, True, True, True),
    "hall_supervisor": (25, False, True, True, True),
    "cashier": (10, False, False, False, True),
}

def gen():
    out = Path(__file__).resolve().parent.parent / "addons" / "gs_access" / "data"
    p = ['<?xml version="1.0" encoding="utf-8"?>', "<!-- generated by tools/gen_gs_access_data.py, do not edit by hand -->", "<odoo>"]
    seq = 0
    for mod, model, ar, unit, ops in SCREENS:
        for op in ops:
            seq += 10
            sens = op in ("approve", "cancel", "delete", "reopen", "close")
            p += [f'    <record id="{pid(model, op)}" model="gs.permission">',
                  f'        <field name="code">{model}.{op}</field>',
                  f'        <field name="name">{escape(ar)}: {OP_AR[op]}</field>',
                  f'        <field name="unit">{escape(unit)}</field>',
                  f'        <field name="model_id" ref="{mod}.model_{model.replace(".", "_")}"/>',
                  f'        <field name="operation">{op}</field>',
                  f'        <field name="is_sensitive" eval="{sens}"/>',
                  f'        <field name="sequence">{seq}</field>',
                  "    </record>"]
    p.append("</odoo>")
    (out / "gs_permissions.xml").write_text("\n".join(p) + "\n", encoding="utf-8")

    r = ['<?xml version="1.0" encoding="utf-8"?>', "<!-- generated by tools/gen_gs_access_data.py, do not edit by hand -->", "<odoo>"]
    for i, (code, name, scope, groups, perms, desc) in enumerate(ROLES, 1):
        lines = ", ".join(f"Command.create({{'permission_id': ref('{pid(m, o)}')}})" for m, ops in perms.items() for o in ops)
        grp = ", ".join(f"ref('{g}')" for g in ["base.group_user"] + groups)
        r += [f'    <record id="role_{code}" model="gs.role">',
              f'        <field name="name">{escape(name)}</field>',
              f'        <field name="code">{code}</field>',
              f'        <field name="sequence">{i * 10}</field>',
              f'        <field name="description">{escape(desc)}</field>',
              f'        <field name="default_scope">{scope}</field>',
              '        <field name="is_template" eval="True"/>',
              *([f'        <field name="pos_max_discount">{POS_RIGHTS[code][0]}</field>',
                 f'        <field name="pos_can_change_price" eval="{POS_RIGHTS[code][1]}"/>',
                 f'        <field name="pos_can_cancel_sent" eval="{POS_RIGHTS[code][2]}"/>',
                 f'        <field name="pos_can_remove_sent" eval="{POS_RIGHTS[code][3]}"/>',
                 f'        <field name="pos_can_pay" eval="{POS_RIGHTS[code][4]}"/>'] if code in POS_RIGHTS else []),
              f'        <field name="implied_group_ids" eval="[Command.set([{grp}])]"/>',
              f'        <field name="permission_line_ids" eval="[Command.clear(), {lines}]"/>',
              "    </record>"]
    r += ['    <record id="user_role_admin_system" model="gs.user.role">',
          '        <field name="user_id" ref="base.user_admin"/>',
          '        <field name="role_id" ref="role_system_admin"/>',
          "    </record>",
          # until other people get accounts, admin keeps running the business as today
          '    <record id="user_role_admin_company" model="gs.user.role">',
          '        <field name="user_id" ref="base.user_admin"/>',
          '        <field name="role_id" ref="role_company_manager"/>',
          "    </record>", "</odoo>"]
    (out / "gs_roles.xml").write_text("\n".join(r) + "\n", encoding="utf-8")
    print("permissions:", seq // 10, "roles:", len(ROLES))

if __name__ == "__main__":
    gen()
