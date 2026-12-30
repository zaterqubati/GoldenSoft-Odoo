# odoo shell: a kitchen printer and a receipt printer (80 mm) for the cashier register, on the runner
import os
gw = os.environ.get("GW", "172.17.0.1")
cfg = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
P = env["pos.printer"]
kitchen = P.create({"name": "طابعة المطبخ", "printer_type": "gs_escpos", "printer_ip": gw, "gs_port": 9100,
                    "use_type": "preparation", "paper_size": "80",
                    "product_categories_ids": [(6, 0, env["pos.category"].search([]).ids)],
                    "gs_config_ids": [(6, 0, cfg.ids)]})
receipt = P.create({"name": "طابعة الكاشير", "printer_type": "gs_escpos", "printer_ip": gw, "gs_port": 9101,
                    "use_type": "receipt", "paper_size": "80", "pos_config_ids": [(6, 0, cfg.ids)]})
env.cr.commit()
print(f"SETUPP kitchen={kitchen.id} receipt={receipt.id} order_printer={cfg.use_order_printer} auto_print={cfg.iface_print_auto} "
      f"receipt_printers={cfg.receipt_printer_ids.ids} prep={cfg.preparation_printer_ids.ids} config={cfg.id}")
