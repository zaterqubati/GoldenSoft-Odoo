"""Human resources: the employee file tabs, the شؤون الموظفين screens, Yemeni time off."""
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
    page = b.new_context(viewport={"width": 1280, "height": 900}, locale="ar").new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:200]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".gs-ribbon", timeout=60000)
    page.goto(base + "/odoo/action-hr.open_view_employee_list_my/new", timeout=60000)
    page.wait_for_selector(".o_form_view .o_notebook", timeout=30000); time.sleep(1.5)
    tabs = " ".join(page.locator(".o_notebook .nav-link").all_inner_texts())
    for t in ["البيانات الوظيفية", "المؤهلات والخبرات", "الوثائق", "العهد والمخالفات"]:
        ok(t in tabs, f"employee tab {t}")
    page.locator(".o_notebook .nav-link", has_text="البيانات الوظيفية").click(); time.sleep(0.8)
    ok(page.locator(".o_field_widget[name=gs_name_first]").count() == 1, "four-part name fields")
    page.screenshot(path="out/h1_employee.png")
    for action, title in [("gs_hr.action_permission", "الأذونات"), ("gs_hr.action_custody", "العهد"),
                          ("gs_hr.action_violation", "المخالفات والجزاءات"), ("gs_hr.action_document", "وثائق الموظفين")]:
        page.goto(base + f"/odoo/action-{action}", timeout=60000); time.sleep(2)
        ok(page.locator(".o_list_view, .o_view_nocontent").count() > 0 and title in page.locator(".o_control_panel").inner_text(),
           f"screen {title}")
    page.goto(base + "/odoo/action-gs_hr.action_violation/new", timeout=60000); time.sleep(2)
    page.screenshot(path="out/h2_violation.png")
    ok(page.locator(".o_statusbar_status").count() == 1, "violation form with its approval steps")
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"HR {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
