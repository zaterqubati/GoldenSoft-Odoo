"""The entry screens' toolbar (Onyx style): buttons in Arabic, Enter goes to the next field, F10 saves,
F2 opens a new record, F8 goes back to the list. Screenshots in out/f*.png."""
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
    page.click("button[type=submit]"); page.wait_for_selector(".o_main_navbar", timeout=60000)
    page.goto(base + "/odoo/action-base.action_partner_form/new", timeout=60000)
    page.wait_for_selector(".gs-onyx-bar", timeout=30000)
    time.sleep(1.5)
    bar = page.locator(".gs-onyx-bar").inner_text()
    ok(all(w in bar for w in ["جديد", "حفظ", "بحث", "طباعة", "خروج"]), "toolbar in Arabic: " + " ".join(bar.split()))
    status = page.locator(".gs-onyx-status").inner_text()
    ok("سجل جديد" in status and "إضافة" in status, "status line: " + " ".join(status.split()))
    page.screenshot(path="out/f1_new.png")
    # Enter moves to the next field
    first = page.locator(".o_form_sheet input:visible").first
    first.click(); first.fill("عميل تجربة الشريط")
    before = page.evaluate("() => document.activeElement && document.activeElement.id")
    page.keyboard.press("Enter"); time.sleep(0.5)
    after = page.evaluate("() => document.activeElement && document.activeElement.id")
    ok(before != after, f"Enter goes to the next field ({before} -> {after})")
    # F10 saves
    page.keyboard.press("F10"); time.sleep(2)
    status = page.locator(".gs-onyx-status").inner_text()
    ok("السجل" in status and "سجل جديد" not in status, "F10 saved: " + " ".join(status.split()))
    page.screenshot(path="out/f2_saved.png")
    # F2 new record
    page.keyboard.press("F2"); time.sleep(1.5)
    ok("سجل جديد" in page.locator(".gs-onyx-status").inner_text(), "F2 opened a new record")
    # F8 back to the list
    page.keyboard.press("F8"); time.sleep(2)
    ok(page.locator(".o_list_view, .o_kanban_view").count() > 0, "F8 went back to the list")
    page.screenshot(path="out/f3_list.png")
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"FORMS {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
