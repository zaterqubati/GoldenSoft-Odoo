"""Screens of the setup guide, in a real browser, as the restaurant's admin sees them."""
import json, time
from playwright.sync_api import sync_playwright

ids = json.load(open("out/ids2.json"))
cfg = open("out/ids.txt").read().split()[0]
base = "http://localhost:8069"
done, failed = [], []


def shot(page, name, wait=2.5, clip_top=0):
    time.sleep(wait)
    page.screenshot(path=f"out/{name}.png", full_page=False)
    done.append(name); print("shot", name, flush=True)


def go(page, path, sel=".o_form_view, .o_list_view, .o_kanban_view, .o_action", name=None, wait=2.5):
    try:
        page.goto(base + path, timeout=120000)
        page.wait_for_selector(sel, timeout=60000)
        if name:
            shot(page, name, wait)
        return True
    except Exception as e:
        failed.append(f"{name or path}: {str(e).splitlines()[0]}"); print("FAIL", name, e, flush=True)
        return False


def tab(page, text, name):
    try:
        page.locator(".o_notebook .nav-link", has_text=text).first.click(timeout=15000)
        shot(page, name)
    except Exception as e:
        failed.append(f"{name}: {str(e).splitlines()[0]}"); print("FAIL", name, e, flush=True)


def run(page):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.wait_for_selector(".o_main_navbar", timeout=60000); time.sleep(2)
    shot(page, "g00_home")

    go(page, f"/odoo/action-base.action_res_company_form/{ids['company']}", ".o_form_view", "g01_company")
    if go(page, f"/odoo/action-base.action_currency_form/{ids['sar']}", ".o_form_view", "g02_currency"):
        tab(page, "الأسعار", "g02b_currency_rates")
    if go(page, f"/odoo/action-hr.open_view_employee_list_my/{ids['emp']}", ".o_form_view", "g03_employee"):
        tab(page, "الإعدادات", "g03b_employee_pin")
        tab(page, "صلاحيات الكاشير", "g03c_employee_pos_rights")
    go(page, "/odoo/action-base.action_res_users/new", ".o_form_view", "g04_new_user")
    go(page, "/odoo/action-gs_access.action_gs_user_role/new", ".o_form_view", "g05_role_assignment")
    go(page, "/odoo/action-point_of_sale.product_template_action_pos_product", ".o_kanban_view, .o_list_view", "g06_products")
    go(page, f"/odoo/action-point_of_sale.product_template_action_pos_product/{ids['prod']}", ".o_form_view", "g06b_product_form")
    go(page, "/odoo/action-gs_pos_recipes.action_gs_ingredients", ".o_list_view, .o_kanban_view", "g07_ingredients")
    go(page, "/odoo/action-gs_pos_recipes.action_gs_recipes", ".o_list_view, .o_kanban_view", "g07b_recipes")
    if ids.get("recipe"):
        go(page, f"/odoo/action-gs_pos_recipes.action_gs_recipes/{ids['recipe']}", ".o_form_view", "g07c_recipe_form")
    go(page, "/odoo/action-gs_pos_recipes.action_gs_dish_cost", ".o_list_view, .o_pivot_view", "g07d_dish_cost")
    go(page, "/odoo/action-point_of_sale.action_pos_printer_form", ".o_list_view", "g08_printers")
    go(page, f"/odoo/action-point_of_sale.action_pos_printer_form/{ids['printer']}", ".o_form_view", "g08b_printer_form")
    go(page, "/odoo/action-gs_pos_kds.action_gs_kitchen_station", ".o_list_view", "g09_kitchen_stations")
    go(page, "/odoo/action-point_of_sale.action_pos_config_tree", ".o_list_view, .o_kanban_view", "g10_pos_list")
    go(page, "/odoo/action-point_of_sale.action_pos_payment_method_form", ".o_list_view", "g11_payment_methods")
    if go(page, "/odoo/action-point_of_sale.action_pos_configuration", ".o_setting_container, .settings", "g12_pos_settings"):
        for text, name in (("الموظفين", "g12b_pos_settings_employees"), ("طابع", "g12c_pos_settings_printers"), ("الفاتورة", "g12d_pos_settings_receipt")):
            try:
                el = page.locator(".o_setting_box, .o_setting_container .row, .app_settings_block h2, .o_settings_container", has_text=text).first
                el.scroll_into_view_if_needed(timeout=10000); shot(page, name, 1.5)
            except Exception as e:
                failed.append(f"{name}: {str(e).splitlines()[0]}")
    try:
        page.evaluate("() => odoo.__WOWL_DEBUG__.root.env.services.action.doAction('gs_license.action_gs_license')")
        page.wait_for_selector(".modal-dialog .o_form_view, .o_form_view", timeout=60000)
        shot(page, "g13_license")
    except Exception as e:
        failed.append(f"g13_license: {str(e).splitlines()[0]}")

    # ---- the register: floor plan and its edit mode
    try:
        page.goto(f"{base}/pos/ui?config_id={cfg}", timeout=120000)
        sel = ".o_fp_table, .modal-dialog .btn-primary, .open-register-btn"
        for _ in range(4):
            page.wait_for_selector(sel, timeout=120000); time.sleep(2)
            if page.locator(".open-register-btn").count():
                page.locator(".open-register-btn").first.click(); time.sleep(2); continue
            if page.locator(".modal-dialog .btn-primary").count():
                page.locator(".modal-dialog .btn-primary").first.click(); time.sleep(2); continue
            break
        shot(page, "g14_floor")
        page.locator("header .fa-bars, .navbar-menu, button.dropdown-toggle .fa-bars, .pos-topheader .fa-bars").first.click(timeout=15000)
        shot(page, "g14b_menu", 1.5)
        page.get_by_text("تعديل", exact=False).first.click(timeout=10000)
        shot(page, "g14c_floor_edit")
        page.locator(".o_fp_table").first.click(timeout=10000)
        shot(page, "g14d_floor_edit_table", 1.5)
    except Exception as e:
        failed.append(f"g14 floor: {str(e).splitlines()[0]}"); print("FAIL floor", e, flush=True)
        try: shot(page, "g14x_floor_state", 0.5)
        except Exception: pass


with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 1280, "height": 800}, locale="ar")
    try:
        run(page)
    finally:
        print("DONE", len(done), "FAILED", len(failed)); [print("  ", f) for f in failed]
        b.close()
