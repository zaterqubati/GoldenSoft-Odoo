"""The cashier's day in the restaurant register, as a cashier works it.

Sign in with the PIN, a table, dishes, send to the kitchen (the kitchen printer gets a ticket),
pay cash with an amount given and change, the paid screen shows the change then goes back by itself, the receipt printer (80 mm)
gets the receipt; then a second order paid in full with one press; the orders list; cash in/out;
close the register.
"""
import os, sys, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
bad = []
CFG = int(open("out/ids.txt").read().split()[0]) if os.path.exists("out/ids.txt") else 0


def ok(cond, what):
    print(("ok  " if cond else "BAD ") + what, flush=True)
    if not cond:
        bad.append(what)


def printed(port):
    path = f"out/printer_{port}.log"
    return open(path).read().strip().splitlines() if os.path.exists(path) else []


def leave_paid(page):
    """The paid screen goes back by itself; press «استمرار» only if it is still there."""
    if page.locator(".feedback-screen .validation").count():
        try:
            page.locator(".feedback-screen .validation").first.click(timeout=3000)
        except Exception:
            pass


def shot(page, name, wait=1.0):
    time.sleep(wait)
    page.screenshot(path=f"out/c_{name}.png", animations="disabled", full_page=True)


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
        for label in ("إلغاء قفل الكاشير", "فتح الوردية", "فتح الجلسة", "Open Register", "Unlock Register"):
            b = page.get_by_text(label)
            if b.count() and b.first.is_visible():
                b.first.click(); time.sleep(1.5); break
        else:
            time.sleep(2)
    return page.locator(".o_fp_table, .product-screen").count() > 0


def numpad(page, digits):
    for ch in digits:
        b = page.locator(".numpad-button", has_text=ch)
        exact = [i for i in range(b.count()) if b.nth(i).inner_text().strip() == ch]
        b.nth(exact[0]).click() if exact else page.keyboard.type(ch)
        time.sleep(0.15)


def order_dishes(page, table_index, dishes):
    tables = page.locator(".o_fp_table")
    if tables.count():
        tables.nth(table_index).click()
    page.wait_for_selector("article.product", timeout=60000); time.sleep(1)
    for name in dishes:
        page.locator("article.product", has_text=name).first.click(); time.sleep(0.5)


with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": 1366, "height": 860}, locale="ar")
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)[:300]))
    page.on("console", lambda m: m.type == "error" and errors.append("console: " + m.text[:300]))
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.goto(base + f"/pos/ui?config_id={CFG}" if CFG else base + "/pos/ui", timeout=120000)
    time.sleep(6)
    shot(page, "1_open")
    ok(sign_in(page), "the cashier signs in with the PIN")
    shot(page, "2_floor")

    # ---- order 1: table, dishes, kitchen, cash with change
    order_dishes(page, 4, ["نص مندي لحم", "عصير مانجو"])
    shot(page, "3_dishes")
    # ---- function keys: F4 one more of the chosen item, F3 removes it, F9 pays
    state = """() => { const o = window.posmodel.getOrder(); const l = o.getSelectedOrderline();
        return {lines: o.lines.length, qty: l ? l.getQuantity() : null, name: l ? l.product_id.display_name : ''}; }"""
    s0 = page.evaluate(state)
    ok(page.locator(".gs-fkeys").count() > 0, "the key list (F2 ... F9) shows on the register")
    page.keyboard.press("F4"); time.sleep(1)
    s1 = page.evaluate(state)
    ok(s1["qty"] == (s0["qty"] or 0) + 1, f"F4 adds one more {s0['name']}: {s0['qty']} -> {s1['qty']}")
    page.keyboard.press("F3"); time.sleep(1)
    s2 = page.evaluate(state)
    print("KEYS:", s0, s1, s2, flush=True)
    ok(s2["lines"] == s1["lines"] - 1, f"F3 removes the chosen item only: {s1['lines']} -> {s2['lines']} lines")
    shot(page, "3b_keys")
    order_dishes(page, 4, ["عصير مانجو"]) if s2["lines"] < s1["lines"] else None
    k0 = len(printed(9100))
    send = page.locator(".submit-order")
    if send.count() and send.first.is_enabled():
        send.first.click(); time.sleep(5)
    ok(len(printed(9100)) > k0, f"the kitchen printer got the order ({printed(9100)[-1:] or 'nothing'})")
    shot(page, "4_sent", 3)
    body = " ".join(page.locator("body").inner_text().split())[:300]
    print("AFTER SEND:", body, flush=True)
    print("ERRORS SO FAR:", errors[:6], flush=True)
    ok(bool(body.strip()), "the register still shows after sending to the kitchen")
    if not page.locator(".pay-order-button").count():
        tables = page.locator(".o_fp_table")
        if tables.count():
            tables.nth(4).click(); time.sleep(2)
    page.keyboard.press("F9")
    try:
        page.wait_for_selector(".payment-screen", timeout=15000)
        ok(True, "F9 opens the payment screen")
    except Exception:
        ok(False, "F9 opens the payment screen")
        page.locator(".pay-order-button").first.click()
        page.wait_for_selector(".payment-screen", timeout=30000)
    time.sleep(1.5)
    shot(page, "5_payment")
    vb = page.locator(".validation-button").first.inner_text()
    ok("دفع كامل المبلغ" in vb, f"the big button says it pays the whole amount: {' '.join(vb.split())}")
    page.locator(".paymentmethod", has_text="نقدي").first.click(); time.sleep(1)
    # replace the proposed amount with 50000 given by the customer, on the screen's keypad
    dbg = """() => {
        const pos = window.posmodel;
        const o = pos.getOrder();
        const sel = o.getSelectedPaymentline && o.getSelectedPaymentline();
        const nb = pos.env.services.number_buffer || pos.numberBuffer;
        return JSON.stringify({lines: o.payment_ids.map(l => [l.payment_method_id.name, l.amount, l.currency_id && l.currency_id.name]),
                               selected: sel ? sel.amount : null, buffer: nb ? nb.get() : 'n/a',
                               keys: [...document.querySelectorAll('.payment-screen .numpad-button')].map(b => b.getAttribute('value')).join(' ')});
    }"""
    try:
        print("PAY STATE 1:", page.evaluate(dbg), flush=True)
    except Exception as e:  # noqa: BLE001
        print("PAY STATE err", str(e)[:200], flush=True)
    keypad = page.locator(".payment-screen .numpad-button")
    def key(v):
        k = page.locator(f".payment-screen .numpad-button[value='{v}']")
        if k.count():
            k.first.click(); time.sleep(0.2)
            return True
        print("NO KEY", v, flush=True)
        return False
    for _ in range(7):
        key("⌫")
    print("PAY STATE 2:", page.evaluate(dbg), flush=True)
    for ch in "50000":
        key(ch)
    print("PAY STATE 3:", page.evaluate(dbg), flush=True)
    box = page.locator(".validation-button").first.bounding_box()
    if box:
        print("ON TOP OF VALIDATE:", page.evaluate("([x, y]) => (document.elementFromPoint(x, y) || {}).outerHTML?.slice(0, 300)",
                                                   [box["x"] + box["width"] / 2, box["y"] + box["height"] / 2]), flush=True)
    time.sleep(1)
    st = page.locator(".payment-status-container, .payment-screen-status, .paymentlines-container")
    status = " | ".join(" ".join(t.split()) for t in st.all_inner_texts())
    lines = " | ".join(" ".join(t.split()) for t in page.locator(".paymentline, .payment-summary").all_inner_texts())
    shot(page, "6_amount")
    print("PAYMENT LINES:", lines, "STATUS:", status, flush=True)
    ok("50,000" in lines + status, f"the amount given shows: {lines[:120]}")
    ok("36,300" in status and "-36,300" not in status, f"the change shows without a minus: {status[:160]}")
    r0 = len(printed(9101))
    page.locator(".validation-button").first.click(force=True)
    page.wait_for_selector(".feedback-screen", timeout=60000)
    time.sleep(0.8)
    paid = " ".join(page.locator(".feedback-screen").inner_text().split())
    print("PAID SCREEN:", paid[:300], flush=True)
    ok("الباقي للعميل" in paid and "36,300" in paid, "the paid screen shows the change to give back")
    shot(page, "7_paid", 0.2)
    time.sleep(4)
    ok(page.locator(".feedback-screen").count() == 0 and page.locator(".o_fp_table, .product-screen").count() > 0,
       "after the payment the register goes back by itself to the sale screen")
    for _ in range(10):
        if len(printed(9101)) > r0:
            break
        time.sleep(1)
    ok(len(printed(9101)) > r0, f"the receipt printer (80 mm) got the receipt ({printed(9101)[-1:] or 'nothing'})")
    errs = page.locator(".modal-dialog").all_inner_texts()
    ok(not any("فشل" in e or "failed" in e.lower() for e in errs), f"no printing error ({errs[:1]})")
    shot(page, "8_next")

    # ---- order 2: one press pays in full, the receipt again
    order_dishes(page, 5, ["سلطة خضراء"])
    page.locator(".pay-order-button").first.click()
    page.wait_for_selector(".payment-screen", timeout=30000); time.sleep(1.5)
    r1 = len(printed(9101))
    page.locator(".validation-button").first.click(force=True)
    page.wait_for_selector(".feedback-screen", timeout=60000)
    page.locator(".feedback-screen").first.click(position={"x": 30, "y": 30})  # a tap keeps the paid screen
    time.sleep(4)
    ok(page.locator(".feedback-screen").count() == 1, "a tap on the paid screen keeps it (to print a copy)")
    for _ in range(10):
        if len(printed(9101)) > r1:
            break
        time.sleep(1)
    ok(len(printed(9101)) > r1, "pay in full with one press, the receipt prints")
    # a second copy from the paid screen
    r2 = len(printed(9101))
    pb = page.locator(".feedback-screen .print-ticket-button").first
    if pb.count():
        pb.click(); time.sleep(1.5)
        shot(page, "9_print_popup")
        choice = page.locator(".modal-dialog .btn-primary, .modal-dialog button:has-text('الفاتورة'), .modal-dialog button:has-text('طباعة')")
        if choice.count():
            choice.first.click(); time.sleep(4)
    ok(len(printed(9101)) > r2, "a second copy prints from the paid screen")
    page.locator(".modal-dialog .btn-close, .modal-dialog .o_dialog_close").first.click() if page.locator(".modal-dialog .btn-close").count() else None
    leave_paid(page)
    time.sleep(2)

    # ---- the waiter's table (first table): the cashier collects it, so the shift can close
    tables = page.locator(".o_fp_table")
    if tables.count():
        tables.nth(0).click()
        page.wait_for_selector("article.product", timeout=60000); time.sleep(1.5)
        if not page.locator(".order-container .orderline, .orderline").count():
            page.locator("article.product", has_text="عصير مانجو").first.click(); time.sleep(0.6)
        page.locator(".pay-order-button").first.click()
        page.wait_for_selector(".payment-screen", timeout=30000); time.sleep(1.2)
        page.locator(".validation-button").first.click(force=True)
        page.wait_for_selector(".feedback-screen", timeout=60000); time.sleep(3)
        ok(True, "the waiter's table is paid at the cashier")
        leave_paid(page); time.sleep(2.5)
    # ---- the orders list, cash in/out, close
    for label, what in (("الطلبات", "orders list"),):
        btn = page.locator(".pos-topheader button, .navbar button", has_text=label)
        if btn.count():
            btn.first.click(); time.sleep(2.5)
            shot(page, "10_orders")
            ok(page.locator(".ticket-screen, .orders").count() > 0, f"the {what} opens")
            page.keyboard.press("Escape"); time.sleep(1)
    def burger():
        page.locator(".pos-rightheader button:has(i[data-icon='menu'])").first.click(); time.sleep(1.2)
        return [" ".join(t.split()) for t in page.locator(".o_pos_burger_menu_buttons button").all_inner_texts()]
    items = burger()
    print("MENU:", " | ".join(items), flush=True)
    shot(page, "11_menu")
    ok(len(items) >= 4, f"the register menu opens ({len(items)} items)")
    # cash in / out
    cash = [i for i in items if "سحب" in i or "إيداع" in i or "Cash" in i]
    if cash:
        page.locator(".o_pos_burger_menu_buttons button", has_text=cash[0]).first.click(); time.sleep(1.5)
        dlg = " ".join(page.locator(".modal-dialog").last.inner_text().split()) if page.locator(".modal-dialog").count() else ""
        print("CASH IN/OUT:", dlg[:200], flush=True)
        ok(bool(dlg), "cash in / out opens")
        page.keyboard.press("Escape"); time.sleep(1)
        items = burger()
    for _ in range(3):
        if page.locator(".modal-dialog .btn-close").count():
            page.locator(".modal-dialog .btn-close").first.click(); time.sleep(0.8)
    # the manager takes over (Odoo lets only the manager close the register and print the day's report)
    page.locator(".lock-screen").first.click(); time.sleep(2.5)
    shot(page, "11b_locked")
    ok(sign_in(page, "1111", "مدير المطعم"), "the manager signs in with his PIN")
    # the manager's own sale type is takeaway: after his payment the register opens a new takeaway order
    try:
        order_dishes(page, 6, ["عصير مانجو"])
        page.locator(".pay-order-button").first.click()
        page.wait_for_selector(".payment-screen", timeout=30000); time.sleep(1.2)
        page.locator(".validation-button").first.click(force=True)
        page.wait_for_selector(".feedback-screen", timeout=60000); time.sleep(2)
        leave_paid(page); time.sleep(3)
        shot(page, "11c_after_takeaway")
        ok(page.locator(".modal-dialog").count() == 0,
           "after the takeaway payment no «نوع الطلب» question opens (the new order already has its type)")
        print("CASHIER STATE:", page.evaluate("""() => { const pos = window.posmodel;
            const c = pos.accessRight.loggedCashier; const o = pos.getOrder();
            return JSON.stringify({cashier: c && c.name, own: c ? String(c.gs_pos_preset_id?.name ?? c.gs_pos_preset_id) : 'none',
                                   use_presets: pos.config.use_presets, def: pos.config.default_preset_id?.name,
                                   def_kind: pos.config.default_preset_id?.gs_kind, patched: typeof pos.gsDefaultPreset,
                                   gs: pos.gsDefaultPreset ? (pos.gsDefaultPreset()?.name || null) : 'none',
                                   order_preset: o && o.preset_id && o.preset_id.name}); }"""), flush=True)
        head = " ".join(page.locator(".pos-topheader, .pos").first.inner_text().split())[:300]
        print("AFTER MANAGER PAYMENT:", head, flush=True)
        ok(page.locator(".product-screen").count() > 0 and not page.locator(".floor-screen, .o_fp_table:visible").count(),
           "after paying, the manager (takeaway) gets a new order, not the tables")
        ok("سفري" in head, "the new order is a takeaway order")
    except Exception as e:  # noqa: BLE001
        ok(False, f"manager takeaway flow: {str(e)[:200]}")
    for _ in range(3):
        if page.locator(".modal-dialog .btn-close").count():
            page.locator(".modal-dialog .btn-close").first.click(); time.sleep(0.8)
    tb = page.get_by_text("الطاولات", exact=True)
    if tb.count():
        tb.first.click(); time.sleep(2)
    items = burger()
    print("MANAGER MENU:", " | ".join(items), flush=True)
    rep = [i for i in items if "تقرير" in i or "المبيعات" in i or "Sales" in i]
    ok(bool(rep), "the manager has the day's sales report")
    if rep:
        r3 = len(printed(9101))
        page.locator(".o_pos_burger_menu_buttons button", has_text=rep[0]).first.click(); time.sleep(6)
        ok(len(printed(9101)) > r3, "the day's sales report prints on the receipt printer")
        items = burger()
    # close the register: count the cash and close
    close = [i for i in items if "إغلاق" in i or "Close" in i]
    ok(bool(close), "close register in the menu")
    if close:
        page.locator(".o_pos_burger_menu_buttons button", has_text=close[0]).first.click(); time.sleep(3)
        dlg = page.locator(".modal-dialog").last
        text = " ".join(dlg.inner_text().split()) if dlg.count() else ""
        print("CLOSING:", text[:400], flush=True)
        shot(page, "12_closing")
        ok("نقدي" in text or "النقد" in text, "the closing count opens")
        exp = page.locator(".modal-dialog .gs-count-input, .modal-dialog input.form-control").all()
        # count exactly the expected cash: use Odoo's own «expected» button when there is one
        same = page.locator(".modal-dialog button:has(i.fa-clone), .modal-dialog .button-copy, .modal-dialog button[title*='نسخ'], .modal-dialog button[title*='Copy']")
        if same.count():
            same.first.click(); time.sleep(0.8)
        confirm = page.locator(".modal-dialog .modal-footer .btn-primary").first
        confirm.click(); time.sleep(4)
        for _ in range(3):
            more = page.locator(".modal-dialog .modal-footer .btn-primary")
            if more.count() and more.first.is_visible():
                print("AFTER CLOSE DIALOG:", " ".join(page.locator(".modal-dialog").last.inner_text().split())[:300], flush=True)
                more.first.click(); time.sleep(4)
        time.sleep(4)
        print("AFTER CLOSE URL:", page.url, flush=True)
        st = page.evaluate("""async (cfg) => { const r = await fetch('/web/dataset/call_kw', {method: 'POST', headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({jsonrpc: '2.0', method: 'call', params: {model: 'pos.session', method: 'search_read',
            args: [[['config_id', '=', cfg]]], kwargs: {fields: ['name', 'state'], order: 'id asc', limit: 1}}})});
            return JSON.stringify((await r.json()).result); }""", CFG)
        print("SESSION:", st, flush=True)
        ok('"closed"' in st, "the cashier's shift is closed and posted (a new one waits for tomorrow)")
    print("PRINTER 9100:", printed(9100), flush=True)
    print("PRINTER 9101:", printed(9101), flush=True)
    real = [e for e in errors if "favicon" not in e and "ResizeObserver" not in e]
    ok(not real, "no script errors " + "; ".join(real[:5]))
    b.close()
print(f"CASHIER {'ok' if not bad else 'BAD ' + str(len(bad))}", flush=True)
sys.exit(1 if bad else 0)
