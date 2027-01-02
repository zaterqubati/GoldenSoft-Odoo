# odoo shell, NEW modules after -u: nothing changed, the new parts are there and work
import json
b = json.load(open("/out/before.json"))
bad = []
def chk(cond, msg):
    print(("ok  " if cond else "BAD ") + msg)
    if not cond:
        bad.append(msg)
mods = {m.name: m.state for m in env["ir.module.module"].search([("name", "in", ["gs_sales", "gs_fiscal", "account_debit_note", "gs_accounting"])])}
chk(mods.get("gs_sales") == "installed", f"gs_sales installed by the update ({mods.get('gs_sales')})")
chk(mods.get("gs_fiscal") == "installed", f"gs_fiscal installed by the update ({mods.get('gs_fiscal')})")
chk(mods.get("account_debit_note") == "installed", "debit notes installed")
chk(env["account.move"].search_count([]) == b["moves"], "same number of entries")
chk(env["account.move.line"].search_count([]) == b["lines"], "same number of entry lines")
chk(round(sum(env["account.move"].search([("state", "=", "posted")]).mapped("amount_total")), 2) == b["posted_total"], "same posted totals")
chk(round(sum(env["account.move.line"].search([("parent_state", "=", "posted")]).mapped("balance")), 2) == b["balance"], "entries still balance to the same sum")
chk(env["account.account"].search_count([]) == b["accounts"], "same accounts")
chk(env["res.company"].search_count([]) == b["companies"], "same companies")
chk(env["res.partner"].search_count([]) == b["partners"], "same partners")
p = env["product.product"].browse(b["product"])
chk(p.qty_available == b["qty"], f"stock unchanged ({p.qty_available})")
inv = env["account.move"].browse(b["invoice"])
chk(inv.state == b["inv_state"] and not inv.gs_picking_ids, "old invoice untouched, no stock moved for it")
codes = env["res.company"].search([]).mapped("gs_code")
chk(all(codes) and len(set(codes)) == len(codes), f"every company has its own code {codes}")
chk(all(env["account.account"].search([]).mapped("gs_allow_posting")), "existing accounts still take entries")
chk(all(env["account.account"].search([]).mapped("gs_nature")), "every account has a nature")
new = env["account.move"].create({"move_type": "out_invoice", "partner_id": inv.partner_id.id, "invoice_date": "2027-01-02",
    "invoice_line_ids": [(0, 0, {"product_id": p.id, "quantity": 3, "price_unit": 100})]})
new.action_post()
chk(new.gs_picking_ids.state == "done" and p.qty_available == b["qty"] - 3, f"a new invoice takes stock out ({p.qty_available})")
env.cr.rollback()
print("UPG_RESULT", "OK" if not bad else "FAILED " + "; ".join(bad))
