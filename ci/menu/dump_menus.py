# odoo shell: export the menu trees the admin sees (Arabic), for the tree picture
import json
admin = env.ref("base.user_admin")
admin.write({"lang": "ar_001", "tz": "Asia/Aden"})
env.company.name = "مطعم Golden Soft"
env.cr.commit()
Menu = env["ir.ui.menu"].with_user(admin).with_context(lang="ar_001")
visible = set(Menu.search([]).ids)
def node(m):
    kids = [node(c) for c in m.child_id.sorted(lambda c: (c.sequence, c.id)) if c.id in visible]
    return {"id": m.id, "name": m.name, "children": kids}
out = {}
for key, xmlid in [("pos", "point_of_sale.menu_point_root"), ("acc", "gs_accounting.menu_gs_accounting_root")]:
    root = env.ref(xmlid).with_user(admin).with_context(lang="ar_001")
    out[key] = node(root)
json.dump(out, open("/out/menus.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("MENUS", {k: len(v["children"]) for k, v in out.items()})
