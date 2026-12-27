"""The waiter's phone end to end: pair, PIN, a table order to the kitchen, and the 'ready' alert."""
import json, sys, time
from playwright.sync_api import sync_playwright

cfg, device_id, code = open("out/ids.txt").read().split()
base = "http://localhost:8069"
UA = ("Mozilla/5.0 (Linux; Android 14; SM-G996B) AppleWebKit/537.36 (KHTML, like Gecko) "
      "Chrome/131.0 Mobile Safari/537.36 GoldenSoftWaiter/1")
logs, results = [], []


POS_LATIN = {}
_LATIN_JS = """() => [...document.querySelectorAll('button, span, div, label, th, td, a, h1, h2, h3, h4, p, [placeholder]')]
  .filter(el => el.offsetParent && el.children.length === 0)
  .map(el => (el.innerText || el.placeholder || '').trim()).filter(t => /[A-Za-z]{3,}/.test(t)).map(t => t.slice(0, 120))"""


def shot(page, name, wait=1.5):
    time.sleep(wait)
    page.screenshot(path=f"out/{name}.png")
    print("shot", name, flush=True)
    try:   # English left on the register's screens, for the Arabic review
        for t in page.evaluate(_LATIN_JS):
            POS_LATIN.setdefault(t, set()).add(name)
        json.dump({t: sorted(v) for t, v in POS_LATIN.items()}, open("out/english_pos.json", "w"), ensure_ascii=False, indent=1)
    except Exception:
        pass


def ok(cond, what):
    results.append((bool(cond), what))
    print(("ok  " if cond else "FAIL") + " " + what, flush=True)
    return cond


def admin_login(page):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.wait_for_selector(".o_main_navbar", timeout=60000)


def rpc(page, model, method, args, kwargs=None):
    return page.evaluate("""async ([model, method, args, kwargs]) => {
        const r = await fetch('/web/dataset/call_kw', {method: 'POST', headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({jsonrpc: '2.0', method: 'call', params: {model, method, args, kwargs}})});
        return (await r.json());
    }""", [model, method, args, kwargs or {}])


def run(pw):
    b = pw.chromium.launch()
    admin = b.new_context(viewport={"width": 1280, "height": 800}, locale="ar").new_page()
    admin_login(admin)
    admin.goto(f"{base}/odoo/action-gs_waiter.action_gs_waiter_device/{device_id}")
    admin.wait_for_selector(".o_form_view", timeout=60000)
    shot(admin, "a1_device_pairing_code", 2.5)
    admin.goto(f"{base}/odoo/action-gs_waiter.action_gs_waiter_device")
    admin.wait_for_selector(".o_list_view", timeout=60000)

    phone_ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True,
                              has_touch=True, user_agent=UA, locale="ar", timezone_id="Asia/Aden")
    phone = phone_ctx.new_page()
    phone.on("console", lambda m: logs.append(f"{m.type}: {m.text}"))
    phone.on("pageerror", lambda e: logs.append(f"PAGEERROR: {e}\n{getattr(e, 'stack', '')}"))
    # what the app does: pair with the code, then post the secret to /gs/waiter/start
    r = phone.request.post(base + "/gs/waiter/pair", data=json.dumps({"code": code}), headers={"Content-Type": "application/json"})
    ok(r.status == 200, f"pairing with the manager's code (status {r.status})")
    paired = r.json()
    r2 = phone.request.post(base + "/gs/waiter/pair", data=json.dumps({"code": code}), headers={"Content-Type": "application/json"})
    ok(r2.status == 403, "the same code does not work twice")
    phone.goto(base + "/web/login")       # any page of the server, then the form post like WebView.postUrl
    phone.evaluate("""([login, token]) => { const f = document.createElement('form'); f.method = 'POST'; f.action = '/gs/waiter/start';
        for (const [k, v] of [['login', login], ['token', token]]) { const i = document.createElement('input'); i.name = k; i.value = v; f.appendChild(i); }
        document.body.appendChild(f); f.submit(); }""", [paired["login"], paired["token"]])
    phone.wait_for_url("**/pos/**", timeout=120000)
    ok("/pos/" in phone.url, "the phone opens the register without a password")
    try:
        phone.wait_for_selector(".login-overlay, .login-screen, .o_fp_table, .modal-dialog, .open-register-btn, .selection-item", timeout=90000)
    except Exception:
        shot(phone, "w0_stuck", 0.5)
        me = phone.evaluate("""async () => { const r = await fetch('/web/session/get_session_info', {method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({jsonrpc:'2.0', method:'call', params:{}})}); const j = await r.json(); return [j.result && j.result.uid, j.result && j.result.name]; }""")
        print("PHONE USER", me)
        for model in ("hr.employee", "pos.session", "pos.config", "product.product", "restaurant.floor", "restaurant.table", "pos.category", "res.company"):
            res = rpc(phone, model, "search_count", [[]])
            print("PHONE READS", model, res.get("result"), (res.get("error") or {}).get("data", {}).get("message", "")[:200])
        sid = phone.evaluate("(window.odoo && odoo.pos_session_id) || 0")
        res = rpc(phone, "pos.session", "load_data", [sid, {"records": {}, "search_params": {}}])
        err = res.get("error") or {}
        print("LOAD_DATA", sid, "ok" if "result" in res else "ERROR", (err.get("data") or {}).get("name"), ((err.get("data") or {}).get("message") or "")[:600].replace("\n", " | "))
        print("LOAD_DEBUG", ((err.get("data") or {}).get("debug") or "")[-2500:].replace("\n", " | "))
        raise
    shot(phone, "w1_after_start", 3)

    # unlock, pick the waiter and type his PIN
    pin_done = False
    for step in range(10):
        if phone.locator(".o_fp_table").count() and phone.locator(".o_fp_table").first.is_visible():
            break
        pin_box = phone.locator("input[placeholder*='رقمك'], .login-overlay input, .login-screen input").first
        if not pin_done and pin_box.count() and pin_box.is_visible():
            shot(phone, "w2_pin_screen", 0.5)
            pin_box.fill("3333"); time.sleep(0.4)
            shot(phone, "w3_pin_typed", 0.3)
            pin_box.press("Enter"); pin_done = True; time.sleep(3); continue
        modal = phone.locator(".modal-dialog").last
        if modal.count() and modal.is_visible():
            text = modal.inner_text()
            print("MODAL", step, text[:120].replace("\n", " / "), flush=True)
            if "نادل" in text and not pin_done:
                shot(phone, "w2_pick_waiter", 0.5)
                modal.get_by_text("نادل", exact=True).first.click(); time.sleep(1.5)
                continue
            if not pin_done:
                shot(phone, "w3_pin", 0.5)
                for ch in "3333":
                    btn = phone.locator(".modal-dialog").last.get_by_role("button", name=ch, exact=True)
                    if btn.count():
                        btn.first.click()
                    else:
                        phone.keyboard.type(ch)
                    time.sleep(0.25)
                shot(phone, "w3b_pin_typed", 0.3)
                confirm = phone.locator(".modal-dialog").last.locator(".btn-primary, button:has-text('تأكيد'), button:has-text('Ok')")
                if confirm.count():
                    confirm.first.click()
                else:
                    phone.keyboard.press("Enter")
                pin_done = True; time.sleep(2.5); continue
            modal.locator(".btn-primary").first.click(); time.sleep(2); continue
        unlock = phone.get_by_text("إلغاء قفل الكاشير")
        if unlock.count() and unlock.first.is_visible():
            unlock.first.click(); time.sleep(1.5); continue
        time.sleep(2)
    ok(phone.locator(".o_fp_table").count(), "the waiter is in, the floor plan shows")
    shot(phone, "w4_floor")
    phone.locator(".o_fp_table").first.click()
    phone.wait_for_selector("article.product", timeout=60000)
    shot(phone, "w5_menu")
    for name in ["نص مندي لحم", "سلطة خضراء", "عصير مانجو"]:
        phone.locator("article.product", has_text=name).first.click(); time.sleep(0.5)
    shot(phone, "w6_items")
    # on a phone the products and the order are two panes: open the order, then send it
    review = phone.locator(".review-button")
    if review.count() and review.first.is_visible():
        review.first.click(); time.sleep(1.5)
    shot(phone, "w6b_review")
    send = phone.locator(".submit-order").first
    send.wait_for(state="visible", timeout=30000)
    send.click(); time.sleep(5)
    shot(phone, "w7_sent")

    # the kitchen: start, then ready
    preps = rpc(admin, "pos.prep.order", "search_read", [[]], {"fields": ["id", "gs_state", "pos_order_id"], "order": "id desc", "limit": 5})
    ids = [p["id"] for p in preps.get("result", [])]
    ok(ids, f"the order reached the kitchen screen ({len(ids)} ticket)")
    admin.goto(base + "/odoo/action-gs_pos_kds.action_gs_kds")
    admin.wait_for_selector(".gs-kds-ticket", timeout=60000)
    shot(admin, "k1_kitchen_received", 2)
    for _ in range(2):
        admin.locator(".gs-kds-next").first.click(); time.sleep(2)
    shot(admin, "k2_kitchen_ready", 1)
    try:
        phone.wait_for_selector(".o_notification:has-text('جاهز')", timeout=30000)
        ok(True, "the waiter's phone shows 'ready for serving'")
    except Exception:
        ok(False, "the waiter's phone shows 'ready for serving'")
    shot(phone, "w8_ready_alert", 0.5)
    order = rpc(admin, "pos.order", "search_read", [[]], {"fields": ["id", "name", "employee_id", "table_id", "amount_total"], "order": "id desc", "limit": 1})
    print("ORDER", order.get("result"))
    rec = (order.get("result") or [{}])[0]
    ok(rec.get("employee_id") and "نادل" in rec["employee_id"][1], "the order is in the waiter's name")
    on_r, later_r = map(int, open("out/offers.txt").read().split())
    rl = rpc(admin, "pos.order.line", "search_read", [[["order_id", "=", rec["id"]], ["is_reward_line", "=", True]]],
             {"fields": ["reward_id", "price_subtotal_incl"]})
    rl = rl.get("result") if isinstance(rl, dict) and isinstance(rl.get("result"), list) else []
    shot(phone, "w8_offer")
    got = {l["reward_id"][0] for l in rl if l.get("reward_id")}
    ok(on_r in got, f"the offer of this hour applied ({rl})")
    ok(later_r not in got, "the evening offer did not apply now")
    # the main screen: opens after signing in, its tree opens real screens
    try:
        admin.goto(base + "/odoo"); admin.wait_for_selector(".gs-home-tree", timeout=40000); time.sleep(2)
        shot(admin, "h1_home")
        admin.locator(".gs-home-root > .gs-home-node > .gs-home-row", has_text="نقطة البيع").first.click(); time.sleep(1)
        shot(admin, "h2_home_open")
        leaf = admin.locator(".gs-home-root > .gs-home-open > .gs-home-children > .gs-home-node:not(:has(ul)) > .gs-home-row").first
        leaf.locator(".gs-home-star").click(force=True); time.sleep(1)
        shot(admin, "h3_home_fav")
        name = leaf.locator(".gs-home-name").inner_text()
        leaf.click(); admin.wait_for_selector(".o_action_manager .o_control_panel, .o_action_manager .o_view_controller", timeout=40000); time.sleep(2)
        shot(admin, "h4_opened")
        ok(admin.locator(".gs-home").count() == 0, f"a branch of the tree opened its real screen ({name})")
        admin.goto(base + "/odoo"); admin.wait_for_selector(".gs-home-tree", timeout=40000); time.sleep(2)
        ok(admin.locator(".gs-home-side .gs-home-box li").count() >= 2, "favourite and recent are listed")
        admin.locator(".gs-home-search input").fill("فاتورة"); time.sleep(1)
        shot(admin, "h5_search")
        ok(admin.locator(".gs-home-found li").count() > 0, "the search finds screens")
    except Exception as e:
        shot(admin, "h9_fail"); print("FAIL main screen:", e)
    # screens for the guide: the offers list and the offer form with its days and hours
    for name, url in [("g1_offers", "/odoo/action-loyalty.loyalty_program_discount_loyalty_action"),
                      ("g2_offer_form", "/odoo/action-loyalty.loyalty_program_discount_loyalty_action/%s" % (
                          (rpc(admin, "loyalty.reward", "read", [[on_r]], {"fields": ["program_id"]}).get("result") or [{}])[0].get("program_id", [0])[0]))]:
        try:
            admin.goto(base + url); time.sleep(4); shot(admin, name)
        except Exception as e:  # screenshots only, never fail the run for them
            print("SHOT FAIL", name, e)
    b.close()


with sync_playwright() as pw:
    try:
        run(pw)
    except Exception as e:
        results.append((False, "run: " + repr(e)[:300])); print("ERROR", repr(e)[:600])
open("out/console.txt", "w").write("\n".join(logs))
print("\n".join(l for l in logs if "error" in l.lower())[:2000])
bad = [w for c, w in results if not c]
print("DONE", len(results) - len(bad), "ok,", len(bad), "failed:", bad)
sys.exit(1 if bad else 0)
