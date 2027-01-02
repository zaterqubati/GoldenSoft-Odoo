# odoo shell, OLD modules: a restaurant with data, and a snapshot of it
import json
c = env.company
wh = env["stock.warehouse"].search([("company_id", "=", c.id)], limit=1)
p = env["product.product"].create({"name": "UPG item", "type": "consu", "is_storable": True, "list_price": 100})
env["stock.quant"]._update_available_quantity(p, wh.lot_stock_id, 50)
partner = env["res.partner"].create({"name": "UPG customer"})
inv = env["account.move"].create({"move_type": "out_invoice", "partner_id": partner.id, "invoice_date": "2027-01-02",
    "invoice_line_ids": [(0, 0, {"product_id": p.id, "quantity": 2, "price_unit": 100})]})
inv.action_post()
branch = env["res.company"].create({"name": "UPG branch", "parent_id": c.id})
env.cr.commit()
snap = {
    "moves": env["account.move"].search_count([]),
    "posted_total": round(sum(env["account.move"].search([("state", "=", "posted")]).mapped("amount_total")), 2),
    "accounts": env["account.account"].search_count([]),
    "companies": env["res.company"].search_count([]),
    "partners": env["res.partner"].search_count([]),
    "qty": p.qty_available, "product": p.id, "invoice": inv.id, "inv_state": inv.state,
    "lines": env["account.move.line"].search_count([]),
    "balance": round(sum(env["account.move.line"].search([("parent_state", "=", "posted")]).mapped("balance")), 2),
}
open("/out/before.json", "w").write(json.dumps(snap))
print("UPG_BEFORE", json.dumps(snap))
