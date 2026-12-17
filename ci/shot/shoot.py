import sys, time
from playwright.sync_api import sync_playwright
cfg, pid = open("out/ids.txt").read().split()
base = "http://localhost:8069"
logs = []
def shot(page, name):
    time.sleep(1.5); page.screenshot(path=f"out/{name}.png"); print("shot", name)
def run(page):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.goto(f"{base}/pos/ui?config_id={cfg}", timeout=120000)
    sel = f"article.product[data-product-id='{pid}'], .modal-dialog .btn-primary, .open-register-btn"
    for _ in range(3):
        page.wait_for_selector(sel, timeout=120000); time.sleep(2)
        if page.locator(".open-register-btn").count():
            page.locator(".open-register-btn").first.click(); time.sleep(2); continue
        if page.locator(".modal-dialog .btn-primary").count():
            shot(page, "0_opening")
            page.locator(".modal-dialog .btn-primary").first.click(); time.sleep(2); continue
        break
    card = page.locator(f"article.product[data-product-id='{pid}']")
    card.wait_for(timeout=60000)
    card.click(); time.sleep(0.5); card.click()
    shot(page, "1_order")
    page.locator(".pay-order-button, .pay-button").first.click()
    page.wait_for_selector(".paymentmethods", timeout=30000)
    shot(page, "2_payment_methods")
    DUMP = """() => { try { const pos = odoo.__WOWL_DEBUG__.root.env.services.pos;
        const o = pos.getOrder(); return JSON.stringify({buf: pos.env.services.number_buffer?.get?.() ,
        lines: o.payment_ids.map(l => [l.currency?.name, l.amount, l.amount_currency, l.isSelected?.()])}); }
        catch (e) { return "dump error " + e; } }"""
    def key(t):
        page.get_by_role("button", name=t, exact=True).first.click(); time.sleep(0.3)
        print("KEY", t, page.evaluate(DUMP))
    def set_amount(v, n):
        for _ in range(n): key("⌫")
        for ch in v: key(ch)
    page.locator("button.currency-wise-method", has_text="SAR").first.click(); time.sleep(1)
    print("AFTER SAR CLICK", page.evaluate(DUMP))
    set_amount("10", 0)  # fresh line: first digit replaces
    shot(page, "3_paid_10_sar")
    page.locator("button.currency-wise-method", has_text="YER").first.click(); time.sleep(1)
    shot(page, "4_added_yer_line")
    set_amount("2000", 4)  # buffer holds "1750"
    shot(page, "5_change_in_yer")
    page.locator(".validation-button.next").first.click()
    time.sleep(4)
    shot(page, "6_after_validate")
    # ---- close the register with a count per currency ----
    page.evaluate("() => odoo.__WOWL_DEBUG__.root.env.services.pos.closeSession()")
    page.wait_for_selector(".gs-currency-count", timeout=60000)
    shot(page, "7_closing_expected")
    page.fill(".gs-count-input[data-currency='SAR']", "9")
    page.locator(".gs-count-input[data-currency='SAR']").dispatch_event("input")
    shot(page, "8_closing_counted")
    page.locator(".modal-footer .btn-primary, footer .btn-primary").first.click()
    time.sleep(3)
    shot(page, "9_after_close_click")
    if page.locator(".modal-dialog .btn-primary").count():
        page.locator(".modal-dialog .btn-primary").last.click()   # accept the difference (manager)
        time.sleep(5)
    shot(page, "10_closed")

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
        print("TEXT:", page.inner_text("body")[:1500])
    b.close()
open("out/console.txt", "w").write("\n".join(logs))
print("\n".join(l for l in logs if "error" in l.lower())[:3000])

sys.exit(0 if ok else 1)
