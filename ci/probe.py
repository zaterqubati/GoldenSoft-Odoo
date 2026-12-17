# Golden Soft - automatic check of what Odoo 20 Community provides (run inside `odoo shell`).
# Prints lines "PROBE <key> = <value>" that are read back from the CI log.
import os, odoo
def out(k, v):
    print(f"PROBE {k} = {v}", flush=True)

out("odoo_version", odoo.release.version)
Mod = env["ir.module.module"]
out("enterprise_present", bool(Mod.search([("name", "=", "web_enterprise")])))
for name in ["point_of_sale", "pos_restaurant", "pos_self_order", "pos_preparation_display",
             "pos_order_tracking_display", "pos_loyalty", "mrp", "hr", "hr_attendance",
             "hr_holidays", "account_accountant", "hr_payroll", "pos_restaurant_appointment"]:
    m = Mod.search([("name", "=", name)])
    out(f"module.{name}", m.state if m else "NOT_IN_COMMUNITY")

PM, PP = env["pos.payment.method"], env["pos.payment"]
out("payment_method.currency_ids", "currency_ids" in PM._fields)
for f in ["foreign_currency_id", "amount_currency", "currency_rate"]:
    out(f"pos_payment.{f}", f in PP._fields)

# employee access levels (looking for the Odoo 20 "supervised" level)
found = []
for model in ["pos.config", "res.config.settings", "hr.employee"]:
    if model not in env:
        continue
    for fname, fld in env[model]._fields.items():
        if "employee" in fname or "supervis" in fname or "access" in fname:
            sel = fld.selection if fld.type == "selection" and isinstance(fld.selection, list) else ""
            found.append(f"{model}.{fname}:{fld.type}{':' + str(sel) if sel else ''}")
out("employee_fields", " | ".join(found) or "none")

base = os.path.dirname(odoo.addons.point_of_sale.__file__)
xml = os.path.join(base, "static/src/app/screens/payment_screen/payment_screen.xml")
js = os.path.join(base, "static/src/app/screens/payment_screen/payment_screen.js")
out("ui.currency_buttons", "availableCurrencies" in open(xml).read() if os.path.exists(xml) else "file missing")
out("ui.one_currency_per_order", "Only one currency by order is allowed" in open(js).read() if os.path.exists(js) else "file missing")
# pos_hr employee levels: list every employee-related many2many/selection on pos.config with its label
lv = []
for fname, fld in env["pos.config"]._fields.items():
    if "employee" in fname:
        lv.append(f"{fname}({fld.type}, '{fld.string}')")
out("pos_hr.employee_levels", " | ".join(lv) or "none")
txt = ""
pos_hr = os.path.join(os.path.dirname(base), "pos_hr")
for root, _, files in os.walk(pos_hr):
    for fn in files:
        if fn.endswith((".py", ".js", ".xml")):
            try:
                txt += open(os.path.join(root, fn), encoding="utf-8").read().lower()
            except Exception:
                pass
out("pos_hr.mentions_supervised", "supervis" in txt)
out("lang.ar_installed", bool(env["res.lang"].search([("code", "=", "ar_001"), ("active", "=", True)])))
out("done", True)
