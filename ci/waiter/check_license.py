"""Without a key: only the license screen, the register refused. Run with the key removed."""
import sys, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
bad = []


def ok(cond, what):
    print(("ok  " if cond else "BAD ") + what, flush=True)
    if not cond:
        bad.append(what)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_context(viewport={"width": 1280, "height": 800}, locale="ar").new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:300]))
    page.on("console", lambda m: errors.append("console: " + m.text[:300]) if m.type == "error" else None)
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]")
    try:
        page.wait_for_selector(".o_main_navbar, .gs-gate", timeout=60000)
    except Exception:
        print("nothing shown after sign-in; errors:", errors[:6]); print(page.content()[:1500])
        page.screenshot(path="out/l0_blank.png")
    time.sleep(3)
    r = page.request.post(base + "/web/dataset/call_kw/gs.license/gs_web_status", data={"jsonrpc": "2.0", "method": "call", "params": {
        "model": "gs.license", "method": "gs_web_status", "args": [], "kwargs": {}}})
    print("server status:", r.text()[:300])
    page.screenshot(path="out/l0_after_login.png")
    if not page.locator(".gs-gate").count():
        print("page errors:", errors[:5])
    text = page.locator(".gs-gate").inner_text()
    ok("غير مفعّل" in text and "GSREQ1." in text, "license screen with the request code")
    ok(page.locator(".gs-gate textarea").count() == 1, "the administrator can paste a key")
    ok(page.locator(".gs-ribbon:visible, .o_menu_sections:visible").count() == 0, "no menus")
    page.screenshot(path="out/l1_gate.png")
    page.goto(base + "/odoo/action-base.action_partner_form", timeout=60000); time.sleep(2)
    ok(page.locator(".gs-gate").count() == 1, "a screen's address still shows the license screen")
    page.goto(base + "/pos/ui", timeout=60000); time.sleep(3)
    ok("/pos/ui" not in page.url or page.locator(".gs-gate").count() == 1, f"the register is refused ({page.url})")
    r = page.request.post(base + "/web/dataset/call_kw/res.partner/create", data={"jsonrpc": "2.0", "method": "call", "params": {
        "model": "res.partner", "method": "create", "args": [{"name": "x"}], "kwargs": {}}})
    ok("غير مفعّل" in r.text() or "ترخيص" in r.text(), "the server refuses changes")
    r = page.request.post(base + "/web/dataset/call_kw/gs.license/gs_web_status", data={"jsonrpc": "2.0", "method": "call", "params": {
        "model": "res.partner", "method": "create", "args": [{"name": "y"}], "kwargs": {}}})
    ok("ترخيص" in r.text(), "a disguised address does not get past it")
    b.close()
print(f"LICENSE {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
