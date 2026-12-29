"""The main systems on the ribbon, the printers screen, the system settings screen, printing."""
import json, sys, time, urllib.request
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
bad = []


def ok(cond, what):
    print(("ok  " if cond else "BAD ") + what, flush=True)
    if not cond:
        bad.append(what)


def rpc(page, model, method, args, kw=None):
    return page.evaluate("""async ([m, f, a, k]) => {
        const r = await fetch('/web/dataset/call_kw', {method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({jsonrpc: '2.0', method: 'call', params: {model: m, method: f, args: a, kwargs: k || {}}})});
        return (await r.json());
    }""", [model, method, args, kw or {}])


def section_names(page):
    return [" ".join(t.split()) for t in page.locator(".gs-ribbon-section").all_inner_texts()]


def screens_of(page):
    out = []
    for i in range(page.locator(".gs-ribbon-section:not(.gs-ribbon-direct)").count()):
        page.locator(".gs-ribbon-section:not(.gs-ribbon-direct)").nth(i).click(); time.sleep(0.25)
        out += [" ".join(t.split()) for t in page.locator(".gs-ribbon-tools .gs-ribbon-tool").all_inner_texts()]
    return out + [" ".join(t.split()) for t in page.locator(".gs-ribbon-direct").all_inner_texts()]


with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": 1280, "height": 900}, locale="ar", accept_downloads=True)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:200]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".gs-ribbon", timeout=60000)

    # ---- the main systems
    tabs = [" ".join(t.split()) for t in page.locator(".gs-ribbon-tab").all_inner_texts()]
    print("systems:", tabs)
    for want in ["الحسابات", "المخازن", "المشتريات", "إدارة المطاعم", "الموارد البشرية", "إدارة النظام"]:
        ok(want in tabs, f"system {want}")
    ok("الفوترة" not in tabs and "الرواتب" not in tabs and "نقطة البيع" not in tabs, "no app left outside its system")
    page.locator(".gs-ribbon-tab", has_text="الموارد البشرية").first.click(); time.sleep(0.6)
    hr = screens_of(page)
    print("HR screens:", hr)
    page.screenshot(path="out/s1_hr_system.png")
    for want in ["الأذونات", "المخالفات والجزاءات"]:
        ok(any(want in n for n in hr), f"HR system has {want}")
    ok(any("قسائم" in n or "الرواتب" in n or "مسير" in n for n in hr), "HR system holds the payroll")
    page.locator(".gs-ribbon-tab", has_text="إدارة المطاعم").first.click(); time.sleep(0.6)
    rest = screens_of(page)
    print("restaurant screens:", rest)
    ok(any("إدارة الطابعات" in n for n in rest), "restaurant system has the printers screen")
    ok(any("مقادير" in n for n in rest), "restaurant system holds the recipes")
    page.locator(".gs-ribbon-tab", has_text="الحسابات").first.click(); time.sleep(0.6)
    page.screenshot(path="out/s2_accounts_system.png")
    ok(len(section_names(page)) >= 2, "accounts system tabs: " + ", ".join(section_names(page)))
    # the main screen's tree
    page.goto(base + "/odoo/action-gs_home.action_gs_home", timeout=60000); time.sleep(2.5)
    home = page.locator(".o_action_manager").inner_text()
    ok("الموارد البشرية" in home and "إدارة المطاعم" in home, "main screen tree by system")

    # ---- printers
    page.goto(base + "/odoo/action-gs_pos_printer.action_gs_printers", timeout=60000); time.sleep(2)
    ok("إدارة الطابعات" in page.locator(".o_control_panel, .gs-onyx-head").first.inner_text() or page.locator(".o_list_view, .o_view_nocontent").count() > 0, "printers screen opens")
    page.goto(base + "/odoo/action-gs_pos_printer.action_gs_printers/new", timeout=60000)
    page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(1.5)
    form = page.locator(".o_form_view").inner_text()
    ok("طابعة مثبّتة في ويندوز" in form and "طابعة شبكة" in form, "printer kinds: network and Windows")
    ok("فحص الاتصال" in form and "طباعة ورقة فحص" in form, "check and test ticket buttons")
    page.screenshot(path="out/s3_printer.png")

    # ---- system settings
    page.goto(base + "/odoo/action-gs_restaurant.action_gs_system_settings", timeout=60000)
    page.wait_for_selector(".o_form_view .o_notebook", timeout=30000); time.sleep(1.5)
    tabs = [" ".join(t.split()) for t in page.locator(".o_notebook .nav-link").all_inner_texts()]
    print("settings tabs:", tabs)
    ok(len(tabs) >= 7, f"settings tabs: {len(tabs)}")
    ok(page.locator(".gs-onyx-bar").count() == 0, "settings keep their own save button")
    page.screenshot(path="out/s4_settings.png")
    page.locator(".o_notebook .nav-link", has_text="إعدادات الموارد البشرية").click(); time.sleep(0.5)
    inp = page.locator(".o_field_widget[name=gs_month_days] input")
    inp.fill("26"); page.locator("button[name=execute]").click(); time.sleep(4)
    days = rpc(page, "res.company", "search_read", [[["id", "=", 1]], ["gs_month_days"]])
    ok(days.get("result") and days["result"][0]["gs_month_days"] == 26, f"settings saved: {days}")
    page.goto(base + "/odoo/action-gs_restaurant.action_gs_system_settings", timeout=60000)
    page.wait_for_selector(".o_notebook", timeout=30000); time.sleep(1)
    page.locator(".o_notebook .nav-link", has_text="خيارات الطباعة").click(); time.sleep(0.5)
    state = page.locator(".o_field_widget[name=gs_pdf_state]").inner_text()
    ok("جاهزة" in state or "تعمل" in state, f"report printing engine: {state}")
    page.screenshot(path="out/s5_printing.png")

    # ---- printing a document from its screen
    partner = rpc(page, "res.partner", "create", [{"name": "مورد فحص الطباعة"}])["result"]
    product = rpc(page, "product.product", "search", [[["purchase_ok", "=", True]]], {"limit": 1})["result"]
    po = rpc(page, "purchase.order", "create", [{"partner_id": partner, "order_line": [[0, 0, {"product_id": product[0], "product_qty": 2}]]}])
    ok(po.get("result"), f"purchase order for printing: {po.get('error')}")
    po = po.get("result")
    page.goto(base + f"/odoo/action-purchase.purchase_rfq/{po}", timeout=60000)
    page.wait_for_selector(".gs-onyx-bar", timeout=30000); time.sleep(1.5)
    pdf = None
    try:
        with page.expect_download(timeout=60000) as dl:
            page.locator("[data-gs=print]").click(); time.sleep(0.8)
            if page.locator(".gs-onyx-menu button").count():
                page.locator(".gs-onyx-menu button").first.click()
        path = dl.value.path()
        pdf = open(path, "rb").read()
    except Exception as e:  # noqa: BLE001
        print("print error:", e)
    page.screenshot(path="out/s6_print.png")
    ok(pdf is not None and pdf[:5] == b"%PDF-", f"the print button gives a PDF ({len(pdf) if pdf else 0} bytes)")
    if pdf:
        open("out/s6_purchase.pdf", "wb").write(pdf)
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"SYSTEMS {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
