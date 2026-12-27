# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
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

# ingredients: (name, unit, cost in YER per unit, opening stock)
INGREDIENTS = [
    ("لحم غنم", "kg", 9000, 60), ("دجاج كامل", "unit", 3500, 80), ("صدور دجاج", "kg", 3000, 30),
    ("كبدة", "kg", 5000, 10), ("رز بسمتي", "kg", 1600, 100), ("زيت طبخ", "l", 1800, 40),
    ("بهارات مندي", "kg", 6000, 5), ("بصل", "kg", 600, 30), ("طماطم", "kg", 700, 30),
    ("ثوم", "kg", 2000, 5), ("خبز", "unit", 100, 300), ("حمص حب", "kg", 1500, 15),
    ("طحينة", "kg", 3000, 8), ("خضار سلطة", "kg", 800, 25), ("ليمون", "kg", 1000, 20),
    ("حليب", "l", 900, 40), ("شاي", "kg", 5000, 3), ("سكر", "kg", 900, 50), ("بن قشر", "kg", 4000, 5),
    ("مانجو", "kg", 1200, 30), ("نعناع (حزمة)", "unit", 100, 50), ("دقيق", "kg", 700, 50),
    ("سمن", "kg", 4500, 10), ("عسل", "kg", 8000, 5), ("جبن كنافة", "kg", 4000, 8), ("فحم", "kg", 500, 100),
]

# recipe of one portion: dish -> [(ingredient, quantity in the ingredient's unit)]
RECIPES = {
    "نص حبة مندي دجاج": [("دجاج كامل", 0.5), ("رز بسمتي", 0.25), ("بهارات مندي", 0.01), ("زيت طبخ", 0.03), ("بصل", 0.05)],
    "حبة مندي دجاج": [("دجاج كامل", 1), ("رز بسمتي", 0.5), ("بهارات مندي", 0.02), ("زيت طبخ", 0.05), ("بصل", 0.1)],
    "ربع مندي لحم": [("لحم غنم", 0.3), ("رز بسمتي", 0.25), ("بهارات مندي", 0.01), ("زيت طبخ", 0.02)],
    "نص مندي لحم": [("لحم غنم", 0.6), ("رز بسمتي", 0.5), ("بهارات مندي", 0.02), ("زيت طبخ", 0.04)],
    "مظبي لحم": [("لحم غنم", 0.35), ("رز بسمتي", 0.25), ("فحم", 0.2)],
    "مشكل مشويات": [("لحم غنم", 0.3), ("صدور دجاج", 0.2), ("كبدة", 0.1), ("فحم", 0.3), ("خبز", 2)],
    "كباب لحم": [("لحم غنم", 0.25), ("بصل", 0.05), ("فحم", 0.2), ("خبز", 1)],
    "شيش طاووق": [("صدور دجاج", 0.25), ("ثوم", 0.01), ("زيت طبخ", 0.02), ("فحم", 0.2), ("خبز", 1)],
    "كبدة مشوية": [("كبدة", 0.25), ("فحم", 0.15), ("خبز", 1)],
    "سلتة": [("لحم غنم", 0.1), ("طماطم", 0.1), ("بصل", 0.05), ("خبز", 1)],
    "فحسة لحم": [("لحم غنم", 0.25), ("طماطم", 0.05), ("خبز", 1)],
    "عصيد": [("دقيق", 0.2), ("سمن", 0.03), ("عسل", 0.03)],
    "شفوت": [("خبز", 2), ("حليب", 0.2)],
    "بنت الصحن": [("دقيق", 0.15), ("سمن", 0.05), ("عسل", 0.05)],
    "حمص": [("حمص حب", 0.1), ("طحينة", 0.03), ("ليمون", 0.02), ("زيت طبخ", 0.01)],
    "سلطة خضراء": [("خضار سلطة", 0.2), ("ليمون", 0.02)],
    "شوربة": [("لحم غنم", 0.05), ("رز بسمتي", 0.03)],
    "خبز ملوح": [("دقيق", 0.1), ("سمن", 0.01)],
    "رز إضافي": [("رز بسمتي", 0.15), ("زيت طبخ", 0.01)],
    "شاي حليب": [("شاي", 0.005), ("حليب", 0.1), ("سكر", 0.02)],
    "قهوة قشر": [("بن قشر", 0.015), ("سكر", 0.02)],
    "عصير مانجو": [("مانجو", 0.3), ("سكر", 0.03)],
    "عصير ليمون بالنعناع": [("ليمون", 0.15), ("نعناع (حزمة)", 0.2), ("سكر", 0.04)],
    "كنافة": [("دقيق", 0.1), ("جبن كنافة", 0.1), ("سمن", 0.03), ("سكر", 0.05)],
    "بسبوسة": [("دقيق", 0.08), ("سكر", 0.05), ("سمن", 0.02)],
    "مهلبية": [("حليب", 0.2), ("سكر", 0.03)],
}
# items bought and resold as they are: stocked themselves (cost, opening stock)
RESALE = {"ماء صغير": (80, 200), "مشروب غازي": (250, 150)}

STAFF = [
    # (name, pin, level, basic wage, housing, transport, food)
    ("مدير المطعم", "1111", "manager", 250000, 50000, 20000, 15000),
    ("كاشير", "2222", "cashier", 150000, 30000, 15000, 15000),
    ("نادل", "3333", "supervised", 120000, 20000, 15000, 15000),
]


def _set_currencies(env):
    company = env.company
    yer = env.ref("base.YER")
    yer.active = True
    if company.currency_id != yer and not env["account.move.line"].search_count(
            [("company_id", "=", company.id)], limit=1):
        company.currency_id = yer
    if company.currency_id != yer:
        _logger.warning("GOLDEN ERP: company currency is %s, not YER (entries exist)", company.currency_id.name)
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
    _logger.info("GOLDEN ERP: chart %s, bank journals %s", company.chart_template,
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


def _create_recipes(env):
    """Ingredients with cost and opening stock, one kit recipe per dish."""
    units = {"kg": env.ref("uom.product_uom_kgm"), "l": env.ref("uom.product_uom_litre"),
             "unit": env.ref("uom.product_uom_unit")}
    categ = env["product.category"].create({"name": "مكونات المطبخ"})
    warehouse = env["stock.warehouse"].search([("company_id", "=", env.company.id)], limit=1)
    stock = {}
    ingredients = {}
    for name, unit, cost, qty in INGREDIENTS:
        prod = env["product.product"].create({
            "name": name, "type": "consu", "is_storable": True, "available_in_pos": False,
            "sale_ok": False, "purchase_ok": True, "categ_id": categ.id,
            "uom_id": units[unit].id, "standard_price": cost})
        ingredients[name] = prod
        stock[prod] = qty
    dishes = env["product.template"].search([("available_in_pos", "=", True)])
    by_name = {d.name: d for d in dishes}
    for dish_name, lines in RECIPES.items():
        dish = by_name.get(dish_name)
        if not dish:
            continue
        env["mrp.bom"].create({
            "product_tmpl_id": dish.id, "type": "phantom", "product_qty": 1,
            "bom_line_ids": [Command.create({"product_id": ingredients[i].id, "product_qty": q,
                                             "uom_id": ingredients[i].uom_id.id}) for i, q in lines],
        })
    for dish_name, (cost, qty) in RESALE.items():
        dish = by_name.get(dish_name)
        if dish:
            dish.write({"is_storable": True, "standard_price": cost})
            stock[dish.product_variant_id] = qty
    if warehouse:
        for prod, qty in stock.items():
            env["stock.quant"].with_context(inventory_mode=True).create({
                "product_id": prod.id, "location_id": warehouse.lot_stock_id.id,
                "inventory_quantity": qty}).action_apply_inventory()


def _create_stations(env, config):
    categ = {c.name: c for c in env["pos.category"].search([])}
    kitchen = [categ[n].id for n in ("مندي ومظبي", "مشويات", "أطباق يمنية", "مقبلات وسلطات") if n in categ]
    drinks = [categ[n].id for n in ("مشروبات", "حلويات") if n in categ]
    env["gs.kitchen.station"].create([
        {"name": "المطبخ الرئيسي", "sequence": 1, "pos_category_ids": [Command.set(kitchen)]},
        {"name": "المشروبات والحلويات", "sequence": 2, "pos_category_ids": [Command.set(drinks)]},
    ])


def _create_staff(env, config):
    levels = {"manager": "manager_employee_ids", "cashier": "cashier_employee_ids",
              "supervised": "supervised_employee_ids"}
    # register rights from the ready roles (gs_access): ceilings, approvals, what the kitchen received
    roles = {"manager": "gs_access.role_branch_manager", "cashier": "gs_access.role_cashier",
             "supervised": "gs_access.role_waiter"}
    vals = {}
    for name, pin, level, wage, housing, transport, food in STAFF:
        emp = env["hr.employee"].create({"name": name, "pin": pin, "company_id": env.company.id,
                                         "gs_allowance_housing": housing, "gs_allowance_transport": transport,
                                         "gs_allowance_food": food,
                                         "gs_pos_role_id": env.ref(roles[level]).id})
        if "version_id" in emp._fields and emp.version_id:
            emp.version_id.wage = wage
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
        env.company.name = "مطعم GOLDEN ERP"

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
        "gs_receipt_design_id": env.ref("gs_receipt_design.design_restaurant").id,
    })
    _rename_floors(env)
    _add_family_floor(env, config)

    cash = config.payment_method_ids.filtered(lambda p: p.type == "cash")[:1]
    if cash:
        cash.write({"name": "نقدي", "currency_ids": [Command.set((base | foreign).ids)]})
    for pm in config.payment_method_ids.filtered(lambda p: p.type == "bank"):
        pm.name = "بطاقة / تحويل"

    menu = _create_menu(env)
    env["product.template"].gs_number_pos_products(menu)
    _create_recipes(env)
    _create_stations(env, config)
    _create_staff(env, config)
    env.company.gs_payroll_setup_accounts()
    from odoo.addons.gs_accounting import apply_arabic_names
    apply_arabic_names(env)
    env["ir.module.module"]._gs_name_records([c for c, _n in env["res.lang"].get_installed() if c.startswith("ar")])
    if cash and cash.journal_id.default_account_id:
        for lang in ["en_US"] + [code for code, _n in env["res.lang"].get_installed() if code != "en_US"]:
            cash.journal_id.default_account_id.with_context(lang=lang).name = "صندوق المطعم"
    _logger.info("GOLDEN ERP: company currency %s", env.company.currency_id.name)
    _logger.info("GOLDEN ERP restaurant ready: config %s, base %s, cash in %s",
                 config.id, base.name, ", ".join((base | foreign).mapped("name")))
