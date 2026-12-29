"""The reports: each one opens its filters, shows its rows, and one prints a PDF."""
import sys, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
bad = []
REPORTS = ["ledger", "aging", "stock_balance", "product_card", "sales_product", "sales_daily", "sales_cashier",
           "sales_payment", "purchase_product", "purchase_supplier", "payroll", "hr_summary"]
NEEDS = {"ledger": "account_id", "product_card": "product_id"}


def ok(cond, what):
    print(("ok  " if cond else "BAD ") + what, flush=True)
    if not cond:
        bad.append(what)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_context(viewport={"width": 1280, "height": 900}, locale="ar", accept_downloads=True).new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:200]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".gs-ribbon", timeout=60000)
    for key in REPORTS:
        try:
            page.goto(base + f"/odoo/action-gs_reports.action_gs_report_{key}", timeout=60000)
            page.wait_for_selector(".modal .o_form_view, .o_form_view", timeout=30000); time.sleep(1.2)
            if key in NEEDS:
                inp = page.locator(f".o_field_widget[name={NEEDS[key]}] input")
                inp.click(); time.sleep(1.2)
                page.locator(".o-autocomplete--dropdown-item").first.click(); time.sleep(0.6)
            page.locator("button[name=action_compute]").click()
            page.wait_for_selector(".o_list_view", timeout=60000); time.sleep(1.5)
            rows = page.locator(".o_list_view .o_data_row").count()
            heads = " | ".join(" ".join(t.split()) for t in page.locator(".o_list_view thead th").all_inner_texts() if t.strip())
            ok(rows >= 1, f"{key}: {rows} rows; columns: {heads}")
            page.screenshot(path=f"out/r_{key}.png")
        except Exception as e:  # noqa: BLE001
            ok(False, f"{key}: {str(e)[:200]}")
    # print: from the filter screen, and from the list of rows
    for where in ("filters", "list"):
        page.goto(base + "/odoo/action-gs_reports.action_gs_report_sales_daily", timeout=60000)
        page.wait_for_selector(".o_form_view", timeout=30000); time.sleep(1)
        if where == "list":
            page.locator("button[name=action_compute]").click()
            page.wait_for_selector(".o_list_view", timeout=60000); time.sleep(1.5)
        pdf = None
        try:
            with page.expect_download(timeout=90000) as dl:
                page.locator("button[name=action_print]" if where == "filters" else "button[name=action_gs_print]").first.click()
            pdf = open(dl.value.path(), "rb").read()
        except Exception as e:  # noqa: BLE001
            print("print error:", str(e)[:120])
            page.screenshot(path=f"out/r_print_{where}.png")
            print("on screen:", " ".join(page.locator(".o_notification, .modal").all_inner_texts())[:400])
        ok(pdf is not None and pdf[:5] == b"%PDF-", f"report prints a PDF from the {where} ({len(pdf) if pdf else 0} bytes)")
        if pdf:
            open(f"out/r_sales_daily_{where}.pdf", "wb").write(pdf)
    ok(not errors, "no script errors " + "; ".join(errors))
    b.close()
print(f"REPORTS {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
