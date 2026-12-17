# odoo shell: SAR rate, a POS with cash in YER+SAR, one product, Arabic admin
yer = env.ref("base.YER"); yer.active = True
env.company.currency_id = yer  # the chart of accounts install set it back to USD
sar = env.ref("base.SAR"); sar.active = True
env["res.currency.rate"].create({"currency_id": sar.id, "company_id": env.company.id, "rate": 1 / 425.0})
res = env["pos.config"].load_onboarding_bakery_scenario(with_demo_data=False)
cfg = env["pos.config"].browse(res["config_id"])
cfg.write({"limit_categories": False, "iface_available_categ_ids": [(5,)]})
cash = cfg.payment_method_ids.filtered(lambda p: p.type == "cash")
cash.currency_ids = [(6, 0, [yer.id, sar.id])]
p = env["product.product"].create({"name": "مندي لحم", "list_price": 3000, "available_in_pos": True, "taxes_id": [(5,)]})
admin = env.ref("base.user_admin")
admin.write({"password": "admin", "lang": "ar_001"})
env.cr.commit()
print(f"SETUP2 company_currency={env.company.currency_id.name} config={cfg.id} product={p.id} cash={cash.name} currencies={cash.currency_ids.mapped('name')} mixed={cfg.gs_mixed_currency}")
open("/out/ids.txt", "w").write(f"{cfg.id} {p.product_tmpl_id.id}")
