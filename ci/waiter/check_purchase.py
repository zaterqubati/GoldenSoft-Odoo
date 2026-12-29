"""Purchases: the tab, its screens in Arabic, a purchase order screen with the desktop-style buttons."""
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
    page.on("pageerror", lambda e: errors.append(str(e)[:200]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".gs-ribbon", timeout=60000)
    tab = page.locator(".gs-ribbon-tab", has_text="المشتريات")
    ok(tab.count() == 1, "the المشتريات tab is on the ribbon")
    tab.first.click(); time.sleep(0.8)
    tools = " ".join(page.locator(".gs-ribbon-tools").inner_text().split())
    print("tools:", tools)
    # open every section tab of the system and collect the screens' names
    names = []
    for i in range(page.locator(".gs-ribbon-section").count()):
        page.locator(".gs-ribbon-section").nth(i).click() if "gs-ribbon-direct" not in (page.locator(".gs-ribbon-section").nth(i).get_attribute("class") or "") else None
        time.sleep(0.3)
        names += [" ".join(t.split()) for t in page.locator(".gs-ribbon-tools .gs-ribbon-tool").all_inner_texts()]
    names += [" ".join(t.split()) for t in page.locator(".gs-ribbon-direct").all_inner_texts()]
    print("screens:", names)
    allnames = tools + " " + " ".join(names)
    for want in ["طلبات الشراء", "أوامر الشراء", "استلام البضاعة", "الموردون", "فواتير المشتريات", "مردود المشتريات", "سندات الدفع للموردين"]:
        ok(want in allnames, f"screen {want}")
    page.screenshot(path="out/p1_tab.png")
    page.goto(base + "/odoo/action-purchase.purchase_rfq/new", timeout=60000)
    page.wait_for_selector(".gs-onyx-bar", timeout=30000); time.sleep(1.5)
    ok("إضافة" in page.locator(".gs-onyx-bar").inner_text(), "purchase order screen has the button panel")
    totals = page.locator(".gs-totals")
    ok(totals.count() == 1 and "الإجمالي النهائي" in totals.inner_text() and "المبلغ كتابةً" in totals.inner_text(),
       "coloured totals: " + (" ".join(totals.inner_text().split()) if totals.count() else "none"))
    page.screenshot(path="out/p2_order.png")
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"PURCHASE {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
