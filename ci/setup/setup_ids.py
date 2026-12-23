# odoo shell: ids of the records the guide shows, and one kitchen printer
import json
sar = env.ref("base.SAR")
emp = env["hr.employee"].search([("name", "ilike", "كاشير")], limit=1) or env["hr.employee"].search([], limit=1)
prod = env["product.template"].search([("name", "=", "نص مندي لحم")], limit=1) or env["product.template"].search([("available_in_pos", "=", True)], limit=1)
cats = env["pos.category"].search([("name", "ilike", "مشويات")], limit=1)
printer = env["pos.printer"].search([], limit=1)
if not printer:
    printer = env["pos.printer"].create({"name": "طابعة المشويات", "printer_type": "gs_escpos", "printer_ip": "192.168.1.50",
                                          "gs_port": 9100, "product_categories_ids": [(6, 0, cats.ids)]})
cfg = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
if not env["pos.printer"].search([("use_type", "=", "receipt")], limit=1):
    env["pos.printer"].create({"name": "طابعة الكاشير", "printer_type": "gs_escpos", "printer_ip": "192.168.1.51",
                               "gs_port": 9100, "use_type": "receipt", "pos_config_ids": [(6, 0, cfg.ids)]})
recipe = env["mrp.bom"].search([], limit=1)
env.cr.commit()
ids = {"sar": sar.id, "emp": emp.id, "prod": prod.id, "printer": printer.id, "recipe": recipe.id, "company": env.company.id}
print("SETUP3", ids)
open("/out/ids2.json", "w").write(json.dumps(ids))
