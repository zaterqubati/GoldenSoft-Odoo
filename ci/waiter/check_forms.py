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
    ok(all(w in bar for w in ["إضافة", "تعديل", "حذف", "حفظ", "تراجع", "بحث", "طباعة", "عرض", "الأول", "السابق", "التالي", "الأخير"]) or all(w in bar for w in ["إضافة", "تعديل", "حفظ", "تراجع", "بحث", "طباعة", "الأول", "الأخير"]),
       "toolbar in Arabic: " + " ".join(bar.split()))
    ok(page.locator(".gs-onyx-head .gs-onyx-title").inner_text().strip() != "", "screen title strip: " + page.locator(".gs-onyx-head").inner_text().strip())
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
    # a saved record is locked until تعديل
    ok("عرض" in status, "locked after saving (mode عرض)")
    editable = page.locator(".o_form_sheet input:not([readonly]):not([disabled]):visible").count()
    ok(editable == 0, f"no field can be typed in while locked ({editable})")
    page.screenshot(path="out/f2_saved.png")
    page.keyboard.press("F4"); time.sleep(1)
    status = page.locator(".gs-onyx-status").inner_text()
    ok("تعديل" in status, "F4 opens the record for editing: " + " ".join(status.split()))
    editable = page.locator(".o_form_sheet input:not([readonly]):not([disabled]):visible").count()
    ok(editable > 0, f"fields can be typed in after تعديل ({editable})")
    page.locator('.gs-onyx-btn[data-gs="undo"]').click(); time.sleep(1)
    ok("عرض" in page.locator(".gs-onyx-status").inner_text(), "تراجع locks it again")
    # the records list beside the form: the saved record is in it and highlighted
    side = page.locator(".gs-side")
    ok(side.count() == 1, "records list beside the form")
    if side.count():
        ok(page.locator(".gs-side-row.active", has_text="عميل تجربة الشريط").count() == 1, "the open record is highlighted in the list")
        page.fill(".gs-side-search", "عميل"); time.sleep(1.5)
        ok(page.locator(".gs-side-row").count() >= 1, f"search in the list: {page.locator('.gs-side-row').count()} found")
        page.screenshot(path="out/f5_side.png")
    # F2 new record
    page.keyboard.press("F2"); time.sleep(1.5)
    ok("سجل جديد" in page.locator(".gs-onyx-status").inner_text(), "F2 opened a new record")
    # F8 back to the list
    page.keyboard.press("F8"); time.sleep(2)
    ok(page.locator(".o_list_view, .o_kanban_view").count() > 0, "F8 went back to the list")
    page.screenshot(path="out/f3_list.png")
    # the systems across the top: a tab per system, its screens under it, the opened screens in a row
    tabs = page.locator(".gs-ribbon-tab").count()
    ok(tabs >= 4, f"ribbon tabs: {tabs}")
    page.locator(".gs-ribbon-tab", has_text="المبيعات").first.click() if page.locator(".gs-ribbon-tab", has_text="المبيعات").count() else page.locator(".gs-ribbon-tab").nth(2).click()
    time.sleep(0.5)
    tool = page.locator(".gs-ribbon-tools > .gs-ribbon-tool").first
    if tool.count():
        name = tool.inner_text().strip()
        tool.click(); time.sleep(2.5)
    else:
        page.locator(".gs-ribbon-drop > .gs-ribbon-tool").first.click(); time.sleep(0.5)
        item = page.locator(".gs-ribbon-menu button").first
        name = item.inner_text().strip(); item.click(); time.sleep(2.5)
    ok(page.locator(".gs-ribbon-screen", has_text=name).count() == 1, f"opened screen in the row: {name}")
    page.screenshot(path="out/f4_ribbon.png")
    ok(page.locator(".o_main_navbar .o_menu_sections:visible").count() == 0, "old top-bar menus hidden")
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"FORMS {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
