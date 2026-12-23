# odoo shell: before installing accounting, make the company Yemeni with YER as base currency
yer = env.ref("base.YER"); yer.active = True
c = env.company
c.write({"currency_id": yer.id, "country_id": env.ref("base.ye").id, "name": "مطعم الريف اليمني"})
env.cr.commit()
print("SETUP1 ok", c.currency_id.name)
