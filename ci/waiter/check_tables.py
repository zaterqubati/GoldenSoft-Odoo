"""Tables at the register: move an order to another table, join two tables, split the bill, pay one part,
press pay twice quickly. Each result is read back from the server (the database), not only from the screen."""
import os, sys, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
CFG = int(open("out/ids.txt").read().split()[0]) if os.path.exists("out/ids.txt") else 0
bad = []


def ok(cond, what):
    print(("ok  " if cond else "BAD ") + what, flush=True)
    if not cond:
        bad.append(what)


def shot(page, name, wait=1.0):
    time.sleep(wait)
    page.screenshot(path=f"out/t_{name}.png", animations="disabled", full_page=True)


def rpc(page, model, method, args, kw=None):
    r = page.evaluate("""async ([m, f, a, k]) => { const r = await fetch('/web/dataset/call_kw', {method: 'POST',
        headers: {'Content-Type': 'application/json'}, body: JSON.stringify({jsonrpc: '2.0', method: 'call',
        params: {model: m, method: f, args: a, kwargs: k || {}}})}); return (await r.json()); }""", [model, method, args, kw or {}])
    return r.get("result", r)


def server_order(page, uuid):
    res = rpc(page, "pos.order", "search_read", [[["uuid", "=", uuid]]],
              {"fields": ["state", "table_id", "amount_total", "lines", "payment_ids"]})
    return res[0] if isinstance(res, list) and res else None


def sign_in(page, pin="2222", who="كاشير"):
    pin_done = False
    for step in range(12):
        pin_box = page.locator("input[placeholder*='رقمك'], .login-overlay input, .login-screen input").first
        locked = (pin_box.count() and pin_box.is_visible()) or page.locator(".login-overlay, .login-screen").count()
        if not locked and not page.locator(".modal-dialog").count() and page.locator(".o_fp_table, .product-screen, article.product").count():
            return True
        if not pin_done and pin_box.count() and pin_box.is_visible():
            pin_box.fill(pin); pin_box.press("Enter"); pin_done = True; time.sleep(3); continue
        modal = page.locator(".modal-dialog").last
        if modal.count() and modal.is_visible():
            text = modal.inner_text()
            print("MODAL", step, text[:100].replace("\n", " / "), flush=True)
            if who in text and not pin_done and page.get_by_text(who, exact=True).count():
                modal.get_by_text(who, exact=True).first.click(); time.sleep(1.2); continue
            if not pin_done:
                for ch in pin:
                    btn = page.locator(".modal-dialog").last.get_by_role("button", name=ch, exact=True)
                    btn.first.click() if btn.count() else page.keyboard.type(ch)
                    time.sleep(0.2)
                confirm = page.locator(".modal-dialog").last.locator(".btn-primary")
                confirm.first.click() if confirm.count() else page.keyboard.press("Enter")
                pin_done = True; time.sleep(2.5); continue
            modal.locator(".btn-primary").first.click(); time.sleep(2); continue
        for label in ("فتح الكاشير", "إلغاء قفل الكاشير", "فتح الوردية", "فتح الجلسة", "Open Register", "Unlock Register"):
            b = page.get_by_text(label)
            if b.count() and b.first.is_visible():
                b.first.click(); time.sleep(1.5); break
        else:
            time.sleep(2)
    return page.locator(".o_fp_table, .product-screen").count() > 0



def js(page, code, arg=None):
    return page.evaluate(code, arg)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    page = b.new_context(viewport={"width": 1366, "height": 860}, locale="ar").new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:300]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.goto(base + (f"/pos/ui?config_id={CFG}" if CFG else "/pos/ui"), timeout=120000)
    time.sleep(6)
    signed = sign_in(page, "1111", "مدير المطعم")
    shot(page, "0_signin")
    ok(signed, "the manager signs in")
    page.wait_for_selector(".o_fp_table", timeout=60000)
    tables = js(page, "() => window.posmodel.models['restaurant.table'].getAll().map(t => [t.id, t.table_number])")
    print("TABLES", tables[:8], flush=True)
    A, B, C = tables[5][0], tables[6][0], tables[7][0]

    # an order on table A
    page.locator(".o_fp_table").nth(5).click()
    page.wait_for_selector("article.product", timeout=60000); time.sleep(1)
    for name in ["نص مندي لحم", "عصير مانجو", "ماء صغير"]:
        page.locator("article.product", has_text=name).first.click(); time.sleep(0.4)
    uuid_a = js(page, "async () => { const p = window.posmodel; await p.syncAllOrders(); return p.getOrder().uuid; }")
    time.sleep(1)
    s = server_order(page, uuid_a)
    ok(s and s["table_id"] and s["table_id"][0] == A and len(s["lines"]) == 3, f"the order is on table A in the database ({s and s['table_id']}, {s and len(s['lines'])} lines)")

    # move it to table B
    js(page, """async ([u, t]) => { const p = window.posmodel; const table = p.models['restaurant.table'].get(t);
        await p.transferOrder(u, table); await p.syncAllOrders(); }""", [uuid_a, B])
    time.sleep(2)
    s = server_order(page, uuid_a)
    ok(s and s["table_id"] and s["table_id"][0] == B, f"moving the order to table B is saved ({s and s['table_id']})")
    shot(page, "1_moved")

    # an order on table C, then join C into B
    js(page, "async (t) => { const p = window.posmodel; await p.setTableFromUi(p.models['restaurant.table'].get(t)); }", C)
    page.wait_for_selector("article.product", timeout=60000); time.sleep(1)
    page.locator("article.product", has_text="ماء صغير").first.click(); time.sleep(0.4)
    uuid_c = js(page, "async () => { const p = window.posmodel; await p.syncAllOrders(); return p.getOrder().uuid; }")
    js(page, """async ([u, t]) => { const p = window.posmodel; await p.mergeTableOrders(u, p.models['restaurant.table'].get(t));
        await p.syncAllOrders(); }""", [uuid_c, B])
    time.sleep(2)
    sb = server_order(page, uuid_a)
    sc = server_order(page, uuid_c)
    qty = js(page, "(u) => window.posmodel.models['pos.order'].getBy('uuid', u).lines.reduce((s, l) => s + l.qty, 0)", uuid_a)
    print("JOIN", sb, sc, qty, flush=True)
    ok(sb and qty == 4, f"joining table C into B puts all items on B ({qty} items)")
    ok(not sc or sc["state"] == "cancel" or not sc["lines"], f"table C is left empty ({sc and sc['state']})")
    shot(page, "2_joined")

    # split the bill: pay only the mandi
    js(page, "(u) => window.posmodel.navigate('SplitBillScreen', {orderUuid: u})", uuid_a)
    page.wait_for_selector(".splitbill-screen", timeout=30000); time.sleep(1)
    page.locator(".splitbill-screen .orderline", has_text="نص مندي لحم").first.click(); time.sleep(0.6)
    shot(page, "3_split")
    page.locator(".pay-split-order").first.click()
    page.wait_for_selector(".payment-screen", timeout=30000); time.sleep(1)
    part = js(page, "() => ({u: window.posmodel.getOrder().uuid, lines: window.posmodel.getOrder().lines.map(l => l.product_id.display_name)})")
    print("SPLIT PART", part, flush=True)
    ok(part["u"] != uuid_a and any("مندي" in n for n in part["lines"]) and len(part["lines"]) == 1, f"the split part has only the mandi ({part['lines']})")
    # press pay twice quickly
    v = page.locator(".validation-button").first
    v.dblclick(force=True); time.sleep(4)
    sp = server_order(page, part["u"])
    so = server_order(page, uuid_a)
    print("AFTER PAY", sp, so, flush=True)
    ok(sp and sp["state"] in ("paid", "done"), f"the split part is paid ({sp and sp['state']})")
    ok(sp and len(sp["payment_ids"]) == 1, f"pressing pay twice records one payment ({sp and len(sp['payment_ids'])})")
    ok(so and so["state"] == "draft" and len(so["lines"]) >= 2, f"the rest stays open on table B ({so and so['state']}, {so and len(so['lines'])} lines)")
    n = rpc(page, "pos.order", "search_count", [[["uuid", "=", part["u"]]]])
    ok(n == 1, f"the split part is recorded once ({n})")
    shot(page, "4_paid")
    # pay the rest so the shift can be closed
    js(page, "(u) => { const p = window.posmodel; p.setOrder(p.models['pos.order'].getBy('uuid', u)); return p.pay(); }", uuid_a)
    try:
        page.wait_for_selector(".payment-screen", timeout=20000); time.sleep(1)
        page.locator(".validation-button").first.click(force=True); time.sleep(4)
        so = server_order(page, uuid_a)
        ok(so and so["state"] in ("paid", "done"), f"the rest of table B is paid ({so and so['state']})")
    except Exception as e:
        ok(False, f"paying the rest of table B: {e}")
    ok(not errors, f"no script errors {errors[:3]}")
    b.close()

print(f"TABLES {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(0)
