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
    page.get_by_text("قسم العائلات").first.click(); time.sleep(1)
    shot(page, "r2_floor_family")
    page.locator(".o_fp_table").first.click()
    page.wait_for_selector("article.product", timeout=60000)
    shot(page, "r3_menu")
    for name in ["نص مندي لحم", "مشكل مشويات", "سلطة خضراء", "عصير مانجو", "عصير مانجو"]:
        page.locator("article.product", has_text=name).first.click(); time.sleep(0.4)
    shot(page, "r4_order")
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
