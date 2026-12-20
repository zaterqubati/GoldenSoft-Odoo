"""Screens of the permission system, and the register's supervisor approval in a real browser."""
import sys, time
from playwright.sync_api import sync_playwright

cfg, copy_id, acc_id = open("out/ids.txt").read().split()
base = "http://localhost:8069"
logs = []


def shot(page, name, wait=2.0):
    time.sleep(wait)
    page.screenshot(path=f"out/{name}.png", full_page=False)
    print("shot", name, flush=True)


def act(page, action, extra=""):
    page.evaluate(f"() => odoo.__WOWL_DEBUG__.root.env.services.action.doAction('{action}'{extra})")


def run(page):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.wait_for_selector(".o_main_navbar", timeout=60000); time.sleep(2)

    # ---- permission matrix: a ready role, then an editable copy
    act(page, "gs_access.action_gs_permission_matrix")
    page.wait_for_selector(".gs-matrix-table", timeout=60000)
    page.select_option(".gs-matrix-role", label="أمين الصندوق (جاهز)")
    page.wait_for_selector(".gs-matrix-locked", timeout=30000)
    shot(page, "m1_matrix_ready_role")
    page.select_option(".gs-matrix-role", value=copy_id)
    page.wait_for_selector("button.btn-primary:has-text('حفظ')", timeout=30000)
    row = page.locator("tr", has=page.locator("td.gs-matrix-screen", has_text="طلبات الكاشير")).first
    row.locator("td").nth(6).locator(".gs-matrix-cell").click()      # cancel (column 6: view,create,update,delete,approve,cancel)
    row.locator("select").select_option("own")
    shot(page, "m2_matrix_editing_copy")
    page.click("button.btn-primary:has-text('حفظ')")
    page.wait_for_selector(".o_notification", timeout=30000)
    shot(page, "m3_matrix_saved", 1)

    # ---- the other screens
    for action, name, sel in (
        ("gs_access.action_gs_role", "s1_roles", ".o_list_view"),
        ("gs_access.action_gs_effective_permission", "s2_effective_permissions", ".o_list_view"),
        ("gs_access.action_gs_denials", "s3_refusals", ".o_list_view"),
        ("gs_access.action_gs_audit_log", "s4_audit_log", ".o_list_view"),
        ("gs_access.action_gs_sod_policy", "s5_approval_policies", ".o_list_view"),
        ("gs_access.action_gs_user_role", "s6_role_assignments", ".o_list_view"),
    ):
        act(page, action)
        page.wait_for_selector(sel, timeout=60000)
        shot(page, name)
    page.goto(f"{base}/odoo/action-base.action_res_users/{acc_id}")
    page.wait_for_selector(".o_form_view", timeout=60000)
    shot(page, "s7_user_form_buttons")
    act(page, "gs_access.action_gs_audit_verify")
    page.wait_for_selector(".o_notification", timeout=30000)
    shot(page, "s8_chain_verified", 1)

    # ---- register: supervisor approval button
    page.goto(f"{base}/pos/ui?config_id={cfg}", timeout=120000)
    sel = ".o_fp_table, .modal-dialog .btn-primary, .open-register-btn"
    for _ in range(4):
        page.wait_for_selector(sel, timeout=120000); time.sleep(2)
        if page.locator(".open-register-btn").count():
            page.locator(".open-register-btn").first.click(); time.sleep(2); continue
        if page.locator(".modal-dialog .btn-primary").count():
            page.locator(".modal-dialog .btn-primary").first.click(); time.sleep(2); continue
        break
    page.locator(".o_fp_table").first.click()
    page.wait_for_selector("article.product", timeout=60000)
    page.locator("article.product", has_text="نص مندي لحم").first.click(); time.sleep(1)
    button = page.get_by_text("اعتماد مشرف")
    if not button.count() or not button.first.is_visible():
        page.locator(".more-btn, button:has-text('المزيد'), button:has-text('More')").first.click(); time.sleep(1.5)
        shot(page, "p0_more_buttons")
    page.get_by_text("اعتماد مشرف").first.click()
    page.wait_for_selector(".modal-dialog", timeout=30000)
    shot(page, "p1_choose_operation", 1)
    page.get_by_text("خصم أعلى من حدّي").first.click(); time.sleep(1.5)
    page.keyboard.type("20"); time.sleep(0.5)
    shot(page, "p2_discount_value", 0.5)
    page.locator(".modal-footer .btn-primary").first.click(); time.sleep(1.5)
    page.keyboard.type("1111"); time.sleep(0.5)
    shot(page, "p3_supervisor_pin", 0.5)
    page.locator(".modal-footer .btn-primary").first.click()
    page.wait_for_selector(".o_notification", timeout=30000)
    shot(page, "p4_approved", 1)


ok = True
with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_page(viewport={"width": 1366, "height": 860}, locale="ar")
    page.on("console", lambda m: logs.append(f"{m.type}: {m.text}"))
    page.on("pageerror", lambda e: logs.append(f"PAGEERROR: {e}"))
    try:
        run(page)
    except Exception as e:
        ok = False
        print("FAILED:", repr(e)[:600]); print("URL:", page.url)
        page.screenshot(path="out/error.png")
    b.close()
open("out/console.txt", "w").write("\n".join(logs))
errors = [l for l in logs if l.startswith(("error", "PAGEERROR"))]
print("JS errors:", len(errors)); print("\n".join(errors)[:3000])
sys.exit(0 if ok and not any(l.startswith("PAGEERROR") for l in logs) else 1)
