# odoo shell: after gs_restaurant - admin in Arabic, an open register, and a waiter's phone waiting to be paired
cfg = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
admin = env.ref("base.user_admin")
admin.write({"password": "admin", "lang": "ar_001"})
cfg.with_user(admin).open_ui()
cfg.current_session_id.with_user(admin).set_opening_control(0, "")
device = env["gs.waiter.device"].create({"name": "جوال أحمد", "config_id": cfg.id})
waiter = env["hr.employee"].search([("name", "=", "نادل")], limit=1)
# two offers by hours (Aden time): one on now, one later today
import datetime as _dt, pytz as _tz
_h = _dt.datetime.now(_tz.timezone("Asia/Aden")).hour
def _offer(name, pct, start, end):
    return env["loyalty.program"].create({
        "name": name, "program_type": "promotion", "trigger": "auto", "applies_on": "current",
        "pos_ok": True, "pos_config_ids": [(6, 0, cfg.ids)], "rule_ids": [(0, 0, {"minimum_amount": 0})],
        "reward_ids": [(0, 0, {"reward_type": "discount", "discount": pct, "discount_mode": "percent",
                               "discount_applicability": "order"})],
        "gs_hours": True, "gs_hour_from": start % 24, "gs_hour_to": end % 24 or 24})
now_offer = _offer("خصم الساعة", 10, _h, _h + 2)
later_offer = _offer("خصم المساء", 50, _h + 4, _h + 5)
open("/out/offers.txt", "w").write(f"{now_offer.reward_ids.id} {later_offer.reward_ids.id}")
env.cr.commit()
print(f"SETUPW config={cfg.id} pos_hr={cfg.module_pos_hr} session={cfg.current_session_id.state} device={device.id} code={device.pair_code} waiter={waiter.id} pin={bool(waiter.pin)}")
open("/out/ids.txt", "w").write(f"{cfg.id} {device.id} {device.pair_code}")
