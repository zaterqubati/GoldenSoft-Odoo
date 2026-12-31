"""The developer panel: change a screen, see it changed, undo; receipt models; developer mode."""
import sys, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
bad = []


def ok(cond, what):
    print(("ok  " if cond else "BAD ") + what, flush=True)
    if not cond:
        bad.append(what)


def rpc(page, model, method, args, kw=None):
    return page.evaluate("""async ([m, f, a, k]) => { const r = await fetch('/web/dataset/call_kw', {method: 'POST',
        headers: {'Content-Type': 'application/json'}, body: JSON.stringify({jsonrpc: '2.0', method: 'call',
        params: {model: m, method: f, args: a, kwargs: k || {}}})}); return (await r.json()); }""", [model, method, args, kw or {}])


with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_context(viewport={"width": 1366, "height": 900}, locale="ar").new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:200]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".gs-ribbon", timeout=60000)
    page.goto(base + "/odoo/action-gs_devpanel.action_gs_dev_panel", timeout=60000)
    page.wait_for_selector(".o_notebook", timeout=30000); time.sleep(1.5)
    tabs = [" ".join(t.split()) for t in page.locator(".o_notebook .nav-link").all_inner_texts()]
    ok(tabs[:3] == ["الشاشات", "الفواتير والتقارير", "وضع المطور الكامل"], f"panel tabs {tabs}")
    page.screenshot(path="out/d1_panel.png")
    # change the supplier (partner) screen: hide the phone, rename the e-mail
    model = rpc(page, "ir.model", "search_read", [[["model", "=", "res.partner"]], ["id"]])["result"][0]["id"]
    sid = rpc(page, "gs.dev.screen", "create", [{"model_id": model, "view_type": "form"}])["result"]
    rpc(page, "gs.dev.screen", "action_load_fields", [[sid]])
    lines = rpc(page, "gs.dev.screen.line", "search_read", [[["screen_id", "=", sid]], ["field_name"]])["result"]
    ok(len(lines) > 10, f"screen fields read: {len(lines)}")
    byname = {l["field_name"]: l["id"] for l in lines}
    # the purchase order: a field with a plain label gets a new name
    pmodel = rpc(page, "ir.model", "search_read", [[["model", "=", "purchase.order"]], ["id"]])["result"][0]["id"]
    pid = rpc(page, "gs.dev.screen", "create", [{"model_id": pmodel, "view_type": "form"}])["result"]
    rpc(page, "gs.dev.screen", "action_load_fields", [[pid]])
    plines = {l["field_name"]: l["id"] for l in rpc(page, "gs.dev.screen.line", "search_read", [[["screen_id", "=", pid]], ["field_name"]])["result"]}
    rpc(page, "gs.dev.screen.line", "write", [[plines["partner_ref"]], {"label": "رقم فاتورة المورد عندنا"}])
    page.goto(base + f"/odoo/action-gs_devpanel.action_gs_dev_screen/{pid}", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(1.5)
    page.locator("button[name=action_apply]").click(); time.sleep(3)
    rpc(page, "gs.dev.screen.line", "write", [[byname["phone"]], {"hidden": True}])
    page.goto(base + f"/odoo/action-gs_devpanel.action_gs_dev_screen/{sid}", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(1.5)
    page.screenshot(path="out/d2_screen.png")
    page.locator("button[name=action_apply]").click(); time.sleep(3)
    page.goto(base + "/odoo/action-base.action_partner_form/new", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(2)
    ok(page.locator(".o_field_widget[name=phone]").count() == 0, "the hidden field is gone")
    page.goto(base + "/odoo/action-purchase.purchase_rfq/new", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(2)
    ok("رقم فاتورة المورد عندنا" in page.locator(".o_form_view").inner_text(), "the renamed field shows with its new name")
    page.screenshot(path="out/d3_changed.png")
    for screen in (sid, pid):
        page.goto(base + f"/odoo/action-gs_devpanel.action_gs_dev_screen/{screen}", timeout=60000)
        page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(1.5)
        page.locator("button[name=action_reset]").click(); time.sleep(1)
        page.locator(".modal-dialog .btn-primary").first.click(); time.sleep(3)
    page.goto(base + "/odoo/action-base.action_partner_form/new", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(2)
    ok(page.locator(".o_field_widget[name=phone]").count() >= 1, "«استعادة الشكل الأصلي» brings the hidden field back")
    page.goto(base + "/odoo/action-purchase.purchase_rfq/new", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(2)
    ok("رقم فاتورة المورد عندنا" not in page.locator(".o_form_view").inner_text(), "and the original name")
    # receipts: the two 80 mm models
    names = [d["name"] for d in rpc(page, "gs.receipt.design", "search_read", [[], ["name"]])["result"]]
    ok(any("Full" in n for n in names) and any("Short" in n for n in names), f"receipt models: {names}")
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"DEVPANEL {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
