"""The cashier takes the money for the waiter's order and prints: the receipt that comes out is saved."""
import sys, time
from playwright.sync_api import sync_playwright
cfg = open("out/ids.txt").read().split()[0]
base = "http://localhost:8069"; bad = []; logs = []
def ok(c, what):
    print(("ok  " if c else "BAD ") + what, flush=True)
    if not c: bad.append(what)
def shot(page, name, wait=1.5):
    time.sleep(wait); page.screenshot(path=f"out/{name}.png"); print("shot", name, flush=True)
def login(page):
    page.goto(base + "/web/login"); page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".o_main_navbar", timeout=60000)
def run(b):
    page = b.new_context(viewport={"width": 1600, "height": 950}, locale="ar", timezone_id="Asia/Aden").new_page()
    page.on("console", lambda m: logs.append(f"{m.type}: {m.text}")); page.on("pageerror", lambda e: logs.append(f"PAGEERROR: {e}"))
    login(page)
    # ---- the design screen
    page.goto(base + "/odoo/action-gs_receipt_design.action_gs_receipt_design"); page.wait_for_selector(".o_data_row", timeout=60000)
    shot(page, "q1_designs")
    page.locator(".o_data_row .o_data_cell", has_text="فاتورة المطعم").first.click(); page.wait_for_selector(".gs-receipt-preview iframe", timeout=60000)
    frame = page.frame_locator(".gs-receipt-preview iframe")
    frame.locator(".gs-r").wait_for(timeout=30000); shot(page, "q2_design_form", 2)
    before = frame.locator(".gs-r").inner_text()
    # a saved record opens locked, as in the desktop systems: تعديل first
    edit = page.locator('.gs-onyx-btn[data-gs="edit"]')
    if edit.count() and edit.is_enabled(): edit.click(); time.sleep(1.5)
    page.locator(".o_field_widget[name=show_note] input").first.click(); time.sleep(3)
    after = frame.locator(".gs-r").inner_text()
    ok("زيادة خبز" in before and "زيادة خبز" not in after, "the preview changes with a tick, before saving")
    page.locator(".o_field_widget[name=paper] input[data-value='58'], .o_field_widget[name=paper] label:has-text('58')").first.click(); time.sleep(3)
    shot(page, "q3_design_58"); page.locator("[data-gs=undo], .o_form_button_cancel").first.click(); time.sleep(2)
    # ---- the register, as the cashier
    page.add_init_script("window.print = () => { window.__printed = 1; };")
    page.goto(f"{base}/pos/ui?config_id={cfg}", timeout=120000)
    typed = False
    for step in range(14):
        time.sleep(2)
        if page.locator(".o_fp_table").count() and page.locator(".o_fp_table").first.is_visible() and typed: break
        pin = page.locator("input[placeholder*='رقمك'], .login-overlay input, .login-screen input").first
        if pin.count() and pin.is_visible() and not typed:
            pin.fill("2222"); pin.press("Enter"); typed = True; continue
        btn = page.locator(".modal-dialog .btn-primary, .open-register-btn").first
        if btn.count() and btn.is_visible(): btn.click()
    shot(page, "q4_floor")
    page.locator(".o_fp_table").first.click(); page.wait_for_selector("article.product", timeout=60000); shot(page, "q5_order")
    page.locator(".pay-order-button, .pay-button").first.click(); page.wait_for_selector(".paymentmethods", timeout=30000); shot(page, "q6_payment")
    page.locator(".paymentmethods .paymentmethod, .paymentmethods button").first.click(); time.sleep(1.5)
    page.locator(".validation-button.next, .button.next.validation").first.click(); time.sleep(5); shot(page, "q7_done")
    html = page.evaluate("""async () => { const pos = odoo.__WOWL_DEBUG__?.root?.env?.services?.pos; return document.querySelector('#receipt-iframe-container iframe')?.srcdoc || ''; }""")
    if "gs-r" not in html:
        b1 = page.locator("button:has-text('طباعة'), .print button, button.print").first
        if b1.count() and b1.is_enabled(): b1.click(); time.sleep(2); shot(page, "q7b_print_choice", 0.2); page.locator(".modal-dialog").get_by_text("الفاتورة كاملة").first.click(); time.sleep(5)
        html = page.evaluate("() => document.querySelector('#receipt-iframe-container iframe')?.srcdoc || ''")
    ok("gs-r" in html, "the register printed the designed receipt")
    if html:
        open("out/receipt.html", "w").write(html)
        r = b.new_page(viewport={"width": 540, "height": 1200}); r.set_content(html); time.sleep(1)
        r.screenshot(path="out/q8_receipt.png", full_page=True); text = r.inner_text("body")
        print("RECEIPT\n" + text, flush=True)
        for word in ["كاشير", "نادل", "طاولة رقم", "الصافي", "المبلغ المدفوع", "نص مندي لحم"]: ok(word in text, f"on the receipt: {word}")
    dlg = page.locator(".modal-dialog:has-text('غير صالحة'), .o_error_dialog")
    ok(not (dlg.count() and dlg.first.is_visible()), "no message stopped the payment " + (dlg.first.inner_text()[:150] if dlg.count() else ""))
    # the same order from the server
    page.goto(base + "/odoo")
with sync_playwright() as pw:
    b = pw.chromium.launch()
    try: run(b)
    except Exception as e:
        bad.append(repr(e)[:300]); print("ERROR", repr(e)[:700], flush=True)
        for c in b.contexts:
            for i, pg in enumerate(c.pages): pg.screenshot(path=f"out/q9_fail_{i}.png")
    b.close()
open("out/console_sale.txt", "w").write("\n".join(logs)); print("\n".join(l for l in logs if "PAGEERROR" in l or "rror" in l)[:3000])
print("SALE", "ok" if not bad else bad); sys.exit(1 if bad else 0)
