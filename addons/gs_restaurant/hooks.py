# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Sets up a ready-to-use Yemeni restaurant on a fresh database."""
import logging

from odoo import Command, fields

_logger = logging.getLogger(__name__)

# exchange rates as 1 foreign unit = X YER; edit them later in Accounting > Currencies
DEFAULT_RATES = {"SAR": 425.0, "USD": 1617.0}

MENU = [
    # (category, colour, [(product, price YER)])
    ("مندي ومظبي", 1, [("نص حبة مندي دجاج", 4500), ("حبة مندي دجاج", 8500),
                         ("ربع مندي لحم", 6500), ("نص مندي لحم", 12500), ("مظبي لحم", 7000)]),
    ("مشويات", 2, [("مشكل مشويات", 9000), ("كباب لحم", 5000), ("شيش طاووق", 4500),
                    ("كبدة مشوية", 3500)]),
    ("أطباق يمنية", 3, [("سلتة", 3000), ("فحسة لحم", 5500), ("عصيد", 2500),
                          ("شفوت", 2000), ("بنت الصحن", 3500)]),
    ("مقبلات وسلطات", 4, [("حمص", 1200), ("سلطة خضراء", 1000), ("شوربة", 800),
                            ("خبز ملوح", 300), ("رز إضافي", 800)]),
    ("مشروبات", 5, [("شاي حليب", 300), ("قهوة قشر", 400), ("عصير مانجو", 1200),
                     ("عصير ليمون بالنعناع", 1000), ("ماء صغير", 200), ("مشروب غازي", 500)]),
    ("حلويات", 6, [("كنافة", 2500), ("بسبوسة", 1500), ("مهلبية", 1200)]),
]

STAFF = [
    # (name, pin, level)
    ("مدير المطعم", "1111", "manager"),
    ("كاشير", "2222", "cashier"),
    ("نادل", "3333", "supervised"),
]


def _set_currencies(env):
    company = env.company
    yer = env.ref("base.YER")
    yer.active = True
    if company.currency_id != yer and not env["account.move.line"].search_count(
            [("company_id", "=", company.id)], limit=1):
        company.currency_id = yer
    if company.currency_id != yer:
        _logger.warning("Golden Soft: company currency is %s, not YER (entries exist)", company.currency_id.name)
    foreign = env["res.currency"]
    today = fields.Date.context_today(env.user)
    for code, yer_per_unit in DEFAULT_RATES.items():
        cur = env.ref(f"base.{code}")
        cur.active = True
        foreign |= cur
        if company.currency_id == yer and not env["res.currency.rate"].search_count(
                [("currency_id", "=", cur.id), ("company_id", "=", company.id)]):
            env["res.currency.rate"].create({
                "currency_id": cur.id, "company_id": company.id, "name": today,
                "rate": 1.0 / yer_per_unit})
    return company.currency_id, foreign


def _ensure_accounting(env):
    """The POS needs a chart of accounts and a bank journal in the company currency."""
    company = env.company
    Journal = env["account.journal"]
    domain = [*Journal._check_company_domain(company), ("type", "=", "bank")]
    banks = Journal.search(domain)
    _logger.info("Golden Soft: chart %s, bank journals %s", company.chart_template,
                 [(j.name, j.currency_id.name) for j in banks])
    if banks.filtered(lambda j: j.currency_id in (company.currency_id, env["res.currency"])):
        return
    for journal in banks:
        if not env["account.move"].search_count([("journal_id", "=", journal.id)], limit=1):
            journal.currency_id = False
            return
    Journal.create({"name": "البنك", "type": "bank", "code": "GSBK", "company_id": company.id})


def _rename_floors(env):
    for xmlid, name, seq in (("pos_restaurant.floor_main", "الصالة الرئيسية", 1),
                             ("pos_restaurant.floor_patio", "الجلسات الخارجية", 2)):
        floor = env.ref(xmlid, raise_if_not_found=False)
        if floor:
            floor.write({"name": name, "sequence": seq})


def _add_family_floor(env, config):
    floor = env["restaurant.floor"].create({
        "name": "قسم العائلات", "sequence": 3,
        "floor_plan_layout": {"bgColor": "texture-wood-v"},
        "pos_config_ids": [Command.link(config.id)],
    })
    for i in range(6):
        env["restaurant.table"].create({
            "floor_id": floor.id, "table_number": 101 + i, "seats": 6,
            "floor_plan_layout": {
                "uuid": f"gsfam{i:011d}", "color": "purple", "shape": "square",
                "width": 120, "height": 90,
                "left": 120 + (i % 3) * 200, "top": 90 + (i // 3) * 190},
        })


def _create_menu(env):
    templates = env["product.template"]
    for seq, (categ_name, color, items) in enumerate(MENU, start=1):
        categ = env["pos.category"].create({"name": categ_name, "sequence": seq, "color": color})
        for name, price in items:
            templates |= env["product.template"].create({
                "name": name, "list_price": price, "type": "consu",
                "available_in_pos": True, "sale_ok": True,
                "pos_categ_ids": [Command.set(categ.ids)],
                "taxes_id": [Command.clear()],
            })
    return templates


def _create_staff(env, config):
    levels = {"manager": "manager_employee_ids", "cashier": "cashier_employee_ids",
              "supervised": "supervised_employee_ids"}
    vals = {}
    for name, pin, level in STAFF:
        emp = env["hr.employee"].create({"name": name, "pin": pin, "company_id": env.company.id})
        vals.setdefault(levels[level], []).append(Command.link(emp.id))
    # the administrator's own employee stays a manager
    admin_emp = env.ref("base.user_admin").employee_ids[:1]
    if admin_emp:
        vals.setdefault("manager_employee_ids", []).append(Command.link(admin_emp.id))
    config.write({"module_pos_hr": True, **vals})


def post_init_hook(env):
    # The chart of accounts sets its own currency. Odoo normally loads it after every module is
    # installed (account's _register_hook); load it now, the same way, so YER is set after it.
    registry = env.registry
    if hasattr(registry, "_auto_install_template"):
        registry._auto_install_template(env)
        del registry._auto_install_template
    elif not env.company.chart_template:
        env["account.chart.template"].try_loading("generic_coa", company=env.company, install_demo=False)
    base, foreign = _set_currencies(env)
    if env.company.name in ("My Company", "YourCompany", "شركتي"):
        env.company.name = "مطعم Golden Soft"

    _ensure_accounting(env)
    res = env["pos.config"].load_onboarding_restaurant_scenario(with_demo_data=False)
    config = env["pos.config"].browse(res["config_id"])
    config.write({
        "name": "كاشير المطعم",
        "limit_categories": False,
        "iface_available_categ_ids": [Command.clear()],
        "show_product_images": False,
        "gs_mixed_currency": True,
        "gs_change_in_base_currency": True,
    })
    _rename_floors(env)
    _add_family_floor(env, config)

    cash = config.payment_method_ids.filtered(lambda p: p.type == "cash")[:1]
    if cash:
        cash.write({"name": "نقدي", "currency_ids": [Command.set((base | foreign).ids)]})
    for pm in config.payment_method_ids.filtered(lambda p: p.type == "bank"):
        pm.name = "بطاقة / تحويل"

    _create_menu(env)
    _create_staff(env, config)
    from odoo.addons.gs_accounting import apply_arabic_names
    apply_arabic_names(env)
    if cash and cash.journal_id.default_account_id:
        for lang in ["en_US"] + [code for code, _n in env["res.lang"].get_installed() if code != "en_US"]:
            cash.journal_id.default_account_id.with_context(lang=lang).name = "صندوق المطعم"
    _logger.info("Golden Soft: company currency %s", env.company.currency_id.name)
    _logger.info("Golden Soft restaurant ready: config %s, base %s, cash in %s",
                 config.id, base.name, ", ".join((base | foreign).mapped("name")))
