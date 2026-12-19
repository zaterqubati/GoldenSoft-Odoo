import sys, time
from playwright.sync_api import sync_playwright
cfg, _ = open("out/ids.txt").read().split()
base = "http://localhost:8069"
logs = []
def shot(page, name):
    time.sleep(1.5); page.screenshot(path=f"out/{name}.png"); print("shot", name)
DUMP = """() => { try { const o = odoo.__WOWL_DEBUG__.root.env.services.pos.getOrder();
  return JSON.stringify({total: o.priceIncl, lines: o.payment_ids.map(l => [l.currency?.name, l.amount, l.amount_currency])}); }
  catch (e) { return "dump error " + e; } }"""
def run(page):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.goto(f"{base}/pos/ui?config_id={cfg}", timeout=120000)
    sel = ".o_fp_table, .modal-dialog .btn-primary, .open-register-btn"
    for _ in range(4):
        page.wait_for_selector(sel, timeout=120000); time.sleep(2)
        if page.locator(".open-register-btn").count():
            page.locator(".open-register-btn").first.click(); time.sleep(2); continue
        if page.locator(".modal-dialog .btn-primary").count():
            page.locator(".modal-dialog .btn-primary").first.click(); time.sleep(2); continue
        break
    shot(page, "r1_floor_main")
    page.wait_for_selector(".gs-res-badge", timeout=90000)
    shot(page, "v1_reserved_tables")
    page.get_by_text("قسم العائلات").first.click(); time.sleep(1)
    shot(page, "r2_floor_family")
    page.locator(".o_fp_table").first.click()
    page.wait_for_selector("article.product", timeout=60000)
    shot(page, "r3_menu")
    for name in ["نص مندي لحم", "مشكل مشويات", "سلطة خضراء", "عصير مانجو", "عصير مانجو"]:
        page.locator("article.product", has_text=name).first.click(); time.sleep(0.4)
    shot(page, "r4_order")
    page.locator(".submit-order").first.click(); time.sleep(6)
    shot(page, "p1_sent_to_kitchen")
    # a second table, drinks and grills
    page.locator(".o_fp_table").nth(3).click()
    page.wait_for_selector("article.product", timeout=60000)
    for name in ["مشكل مشويات", "كباب لحم", "شاي حليب", "شاي حليب", "كنافة"]:
        page.locator("article.product", has_text=name).first.click(); time.sleep(0.4)
    page.locator(".submit-order").first.click(); time.sleep(5)
    # kitchen screen in another tab
    kds = page
    kds.goto(base + "/odoo/action-gs_pos_kds.action_gs_kds", timeout=120000)
    kds.wait_for_selector(".gs-kds-ticket", timeout=60000); time.sleep(2)
    kds.screenshot(path="out/k1_kitchen_screen.png"); print("shot k1_kitchen_screen")
    kds.locator(".gs-kds-next").first.click(); time.sleep(2)
    kds.locator(".gs-kds-lines li").first.click(); time.sleep(1.5)
    kds.screenshot(path="out/k2_preparing.png"); print("shot k2_preparing")
    kds.select_option(".gs-kds-station", label="المشروبات والحلويات"); time.sleep(3)
    kds.screenshot(path="out/k3_drinks_station.png"); print("shot k3_drinks_station")
    for action, name in (("gs_pos_reservation.action_gs_reservation", "v2_reservations_calendar"),
                         ("gs_payroll.action_gs_payslip_run", "w1_payroll_runs"),
                         ("gs_pos_recipes.action_gs_dish_cost", "x1_dish_cost")):
        kds.goto(base + "/odoo/action-" + action, timeout=120000)
        kds.wait_for_selector(".o_action_manager .o_view_controller, .o_calendar_view, .o_list_view", timeout=60000); time.sleep(3)
        kds.screenshot(path=f"out/{name}.png"); print("shot", name)
    return
    page.locator(".pay-order-button, .pay-button").first.click()
    page.wait_for_selector(".paymentmethods", timeout=30000)
    shot(page, "r5_payment")
    def key(t):
        page.get_by_role("button", name=t, exact=True).first.click(); time.sleep(0.2)
    page.locator("button.currency-wise-method", has_text="SAR").first.click(); time.sleep(1)
    for ch in "50": key(ch)
    print("AFTER SAR", page.evaluate(DUMP))
    page.locator("button.currency-wise-method", has_text="YER").first.click(); time.sleep(1)
    print("AFTER YER", page.evaluate(DUMP))
    shot(page, "r6_paid_sar_yer")
    page.locator(".validation-button.next").first.click(); time.sleep(4)
    shot(page, "r7_done")
    # ---- close the register: this posts the sales journal entries ----
    return
    page.evaluate("() => odoo.__WOWL_DEBUG__.root.env.services.pos.closeSession()")
    page.wait_for_selector(".modal-dialog", timeout=60000); time.sleep(2)
    page.locator(".modal-footer .btn-primary").first.click(); time.sleep(3)
    if page.locator(".modal-dialog .btn-primary").count():
        page.locator(".modal-dialog .btn-primary").last.click()
    time.sleep(8)
    # ---- accounting screens ----
    page.goto(base + "/odoo"); page.wait_for_selector(".o_main_navbar", timeout=60000); time.sleep(3)
    try:
        page.locator(".o_navbar_apps_menu .dropdown-toggle, .o_navbar_apps_menu button").first.click(); time.sleep(1.5)
        shot(page, "a0_apps")
        page.keyboard.press("Escape")
    except Exception as e:
        print("apps menu:", repr(e)[:200])
    def report(action, name):
        page.evaluate(f"() => odoo.__WOWL_DEBUG__.root.env.services.action.doAction('{action}')")
        page.wait_for_selector("button[name=action_compute]", timeout=60000); time.sleep(1)
        shot(page, f"{name}_options")
        page.locator("button[name=action_compute]").click()
        page.wait_for_selector(".o_list_view", timeout=60000)
        shot(page, name)
    report("gs_accounting.action_gs_profit_loss", "a1_profit_loss")
    report("gs_accounting.action_gs_trial_balance", "a2_trial_balance")
    report("gs_accounting.action_gs_balance_sheet", "a3_balance_sheet")
    page.evaluate("() => odoo.__WOWL_DEBUG__.root.env.services.action.doAction('gs_accounting.action_gs_general_ledger')")
    page.wait_for_selector(".o_list_view", timeout=60000); time.sleep(1)
    page.locator(".o_group_header").first.click(); time.sleep(1)
    shot(page, "a4_general_ledger")
    page.evaluate("() => odoo.__WOWL_DEBUG__.root.env.services.action.doAction('account.action_move_journal_line')")
    page.wait_for_selector(".o_list_view", timeout=60000)
    shot(page, "a5_entries")

ok = True
with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_page(viewport={"width": 1280, "height": 800}, locale="ar")
    page.on("console", lambda m: logs.append(f"{m.type}: {m.text}"))
    page.on("pageerror", lambda e: logs.append(f"PAGEERROR: {e}"))
    try:
        run(page)
    except Exception as e:
        ok = False
        print("FAILED:", repr(e)[:500]); print("URL:", page.url)
        page.screenshot(path="out/error.png")
    b.close()
open("out/console.txt", "w").write("\n".join(logs))
print("\n".join(l for l in logs if "error" in l.lower())[:3000])
sys.exit(0 if ok else 1)
