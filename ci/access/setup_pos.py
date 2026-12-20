# odoo shell: after gs_restaurant (with the access modules) - Arabic admin, sample users and a refusal
from odoo import Command
cfg = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
cfg.module_pos_hr = False          # the screenshot run skips the PIN login screen
admin = env.ref("base.user_admin")
admin.write({"password": "admin", "lang": "ar_001"})
Users = env["res.users"].with_context(no_reset_password=True)
cashier = Users.create({"name": "سالم الكاشير", "login": "salem", "password": "Salem-2026", "lang": "ar_001"})
acc = Users.create({"name": "منى المحاسبة", "login": "mona", "password": "Mona-2026", "lang": "ar_001"})
env["gs.user.role"].create({"user_id": cashier.id, "role_id": env.ref("gs_access.role_cashier").id})
env["gs.user.role"].create({"user_id": acc.id, "role_id": env.ref("gs_access.role_accountant").id})
copy = env["gs.role"].browse(env.ref("gs_access.role_cashier").action_copy_role()["res_id"])
copy.name = "أمين صندوق فرع المعلا"
try:
    env["res.users"].with_user(acc)._gs_require("account.move", "approve")
except Exception as e:
    print("refusal:", str(e).splitlines()[0])
env.cr.commit()
print(f"SETUP2 config={cfg.id} copy={copy.id} roles={env['gs.role'].search_count([])} perms={env['gs.permission'].search_count([])}")
open("/out/ids.txt", "w").write(f"{cfg.id} {copy.id} {acc.id}")
