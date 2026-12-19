# odoo shell: after gs_restaurant is installed - Arabic admin; the screenshot run skips the PIN login
cfg = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
cfg.module_pos_hr = False
admin = env.ref("base.user_admin")
admin.write({"password": "admin", "lang": "ar_001"})
printer = env["pos.printer"].create({"name": "طابعة المطبخ", "printer_type": "gs_escpos", "printer_ip": "printer",
    "gs_port": 9100, "use_type": "preparation", "paper_size": "80",
    "product_categories_ids": [(6, 0, env["pos.category"].search([]).ids)]})
cfg.write({"preparation_printer_ids": [(6, 0, printer.ids)]})
from datetime import timedelta
from odoo import fields as F
t = cfg.floor_ids.sorted("sequence")[:1].table_ids.sorted("table_number")[:2]
env["gs.table.reservation"].create({"name": "أبو محمد", "phone": "771234567", "guests": 4, "table_id": t[0].id,
    "date_start": F.Datetime.now() + timedelta(minutes=45), "duration": 2})
env["gs.table.reservation"].create({"name": "عائلة سالم", "guests": 6, "table_id": t[1].id,
    "date_start": F.Datetime.now() - timedelta(minutes=10), "duration": 2, "state": "arrived"})
env.cr.commit()
cash = cfg.payment_method_ids.filtered(lambda p: p.type == "cash")
print(f"SETUP2 company_currency={env.company.currency_id.name} config={cfg.id} floors={cfg.floor_ids.mapped('name')} cash={cash.currency_ids.mapped('name')} products={env['product.template'].search_count([('available_in_pos','=',True)])}")
open("/out/ids.txt", "w").write(f"{cfg.id} 0")
