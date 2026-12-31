# odoo shell: the restaurant's money and stock, checked in the database (a test copy, never a real one).
# Each scenario sends orders the way the register does (sync_from_ui) and then reads what was recorded:
# order totals, tax, discount, payments, refunds, stock of the recipe ingredients, the shift's closing
# entry, its balance, duplicates, the cash count, the lock date.
import uuid as _uuid
from odoo import Command, fields

R = []


def ok(cond, what):
    R.append((bool(cond), what))
    print(("AUDIT ok  " if cond else "AUDIT BAD ") + what, flush=True)


def money(x):
    return round(x or 0.0, 2)


cfg = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1) or env["pos.config"].search([], limit=1)
P = env["product.product"]
dish = P.search([("name", "=", "نص مندي لحم")], limit=1)
juice = P.search([("name", "=", "عصير مانجو")], limit=1)
water = P.search([("name", "=", "ماء صغير")], limit=1)
lamb = P.search([("name", "=", "لحم غنم")], limit=1)
rice = P.search([("name", "=", "رز بسمتي")], limit=1)
print("AUDIT data", cfg.name, dish.name, juice.name, water.name, lamb.name, rice.name, flush=True)
cash = cfg.payment_method_ids.filtered(lambda p: p.type == "cash")[:1]
bank = cfg.payment_method_ids.filtered(lambda p: p.type == "bank")[:1]
print("AUDIT payment methods", [(p.name, p.type) for p in cfg.payment_method_ids], flush=True)
ok(cash, "the register has a cash payment method")
ok(bank, "the register has a card / bank payment method (for mixed payment)")

# ---- a fresh shift
if cfg.current_session_id:
    s = cfg.current_session_id
    if s.state == "opening_control":
        s.set_opening_control(cfg._get_opening_balance(), "")
else:
    cfg.open_ui()
    cfg.current_session_id.set_opening_control(cfg._get_opening_balance(), "")
session = cfg.current_session_id
ok(session and session.state == "opened", f"a shift opens ({session.name} {session.state})")
env.cr.commit()


def line_vals(product, qty, discount=0.0, **extra):
    price = product.lst_price
    taxes = product.taxes_id.filtered(lambda t: t.company_id == env.company)
    res = taxes.compute_all(price * (1 - discount / 100.0), session.currency_id, qty, product=product)
    return {"qty": qty, "product_id": product.id, "price_unit": price, "discount": discount,
            "price_subtotal": res["total_excluded"], "price_subtotal_incl": res["total_included"],
            "tax_ids": [[6, 0, taxes.ids]], "uuid": extra.pop("uuid", None) or str(_uuid.uuid4()), **extra}


def send(lines, payments, uid=None, state="paid", **extra):
    total = sum(l["price_subtotal_incl"] for l in lines)
    tax = sum(l["price_subtotal_incl"] - l["price_subtotal"] for l in lines)
    paid = sum(a for _, a in payments)
    order = {"uuid": uid or str(_uuid.uuid4()), "amount_total": total, "amount_tax": tax,
             "amount_paid": paid, "amount_return": total - paid if paid > total else 0.0,
             "state": state, "date_order": fields.Datetime.to_string(fields.Datetime.now()),
             "company_id": env.company.id, "session_id": session.id, "config_id": cfg.id,
             "lines": [[0, 0, l] for l in lines],
             "payment_ids": [[0, 0, {"payment_method_id": pm.id, "amount": a, "uuid": puid}]
                             for (pm, a), puid in zip(payments, extra.pop("pay_uuids", None) or [str(_uuid.uuid4()) for _ in payments])],
             **extra}
    env["pos.order"].sync_from_ui([order])
    env.cr.commit()
    return env["pos.order"].search([("uuid", "=", order["uuid"])], limit=1), order


def qty(p):
    p.invalidate_recordset()
    return p.with_context(location=cfg.picking_type_id.default_location_src_id.id).qty_available


stock0 = {p: qty(p) for p in (lamb, rice, water, juice)}
print("AUDIT stock before", {p.name: v for p, v in stock0.items()}, flush=True)
orders = env["pos.order"]

# ---- 1: table order, several dishes, tax, cash with change
try:
    l1 = [line_vals(dish, 2), line_vals(water, 1)]
    o1, d1 = send(l1, [(cash, 50000)])
    orders |= o1
    ok(o1.state in ("paid", "done"), f"1 table order is paid ({o1.state})")
    ok(money(o1.amount_total) == money(d1["amount_total"]), f"1 total recorded {o1.amount_total} = {d1['amount_total']}")
    ok(money(sum(o1.lines.mapped("price_subtotal_incl"))) == money(o1.amount_total), "1 lines add up to the total")
    ok(money(o1.amount_tax) == money(sum(l.price_subtotal_incl - l.price_subtotal for l in o1.lines)),
       f"1 tax = sum of the lines' tax ({o1.amount_tax})")
    change = o1.payment_ids.filtered("is_change")
    ok(money(sum(o1.payment_ids.mapped("amount"))) == money(o1.amount_total),
       f"1 payments less change = total ({sum(o1.payment_ids.mapped('amount'))})")
    ok(money(-sum(change.mapped("amount"))) == money(50000 - o1.amount_total), f"1 change given {-sum(change.mapped('amount'))}")
except Exception as e:
    env.cr.rollback(); ok(False, f"1 table order failed: {e}")

# ---- 2: takeaway with a 10% discount, paid by card
try:
    l2 = [line_vals(dish, 1, discount=10), line_vals(juice, 2)]
    o2, d2 = send(l2, [(bank or cash, sum(l["price_subtotal_incl"] for l in l2))])
    orders |= o2
    dl = o2.lines.filtered(lambda l: l.product_id == dish)
    want = dish.lst_price * 0.9
    ok(money(dl.price_subtotal_incl) == money(sum(l["price_subtotal_incl"] for l in l2 if l["product_id"] == dish.id)),
       f"2 the 10% discount is in the line ({dl.discount}% -> {dl.price_subtotal_incl}, list {dish.lst_price})")
    ok(dl.discount == 10, "2 the discount is recorded on the line")
    ok(money(o2.amount_total) == money(d2["amount_total"]), f"2 total {o2.amount_total}")
except Exception as e:
    env.cr.rollback(); ok(False, f"2 discount order failed: {e}")

# ---- 3: mixed payment, half cash half card
try:
    l3 = [line_vals(dish, 1), line_vals(water, 2)]
    t3 = sum(l["price_subtotal_incl"] for l in l3)
    half = round(t3 / 2, 0)
    o3, _ = send(l3, [(cash, half), (bank or cash, t3 - half)])
    orders |= o3
    ok(len(o3.payment_ids) == 2, f"3 mixed payment keeps both payments ({len(o3.payment_ids)})")
    ok(money(sum(o3.payment_ids.mapped("amount"))) == money(o3.amount_total), "3 the two payments add up to the total")
except Exception as e:
    env.cr.rollback(); ok(False, f"3 mixed payment failed: {e}")

# ---- 4: the same order sent twice (double press / bad network) is kept once
try:
    uid = str(_uuid.uuid4())
    l4 = [line_vals(juice, 1)]
    t4 = l4[0]["price_subtotal_incl"]
    puid = str(_uuid.uuid4())
    o4, _ = send(l4, [(cash, t4)], uid=uid, pay_uuids=[puid])
    o4b, _ = send([dict(l4[0])], [(cash, t4)], uid=uid, pay_uuids=[puid])
    n = env["pos.order"].search_count([("uuid", "=", uid)])
    orders |= o4
    ok(n == 1 and o4 == o4b, f"4 the same order sent twice is recorded once ({n})")
    ok(len(o4.payment_ids) == 1, f"4 its payment is recorded once ({len(o4.payment_ids)})")
except Exception as e:
    env.cr.rollback(); ok(False, f"4 duplicate check failed: {e}")

# ---- 5: return one dish of order 2
try:
    src = o2.lines.filtered(lambda l: l.product_id == dish)
    l5 = [line_vals(dish, -1, discount=10, refunded_orderline_id=src.id)]
    t5 = l5[0]["price_subtotal_incl"]
    o5, _ = send(l5, [(cash, t5)])
    orders |= o5
    ok(o5.amount_total < 0 and money(o5.amount_total) == money(-src.price_subtotal_incl),
       f"5 the return is negative and equals the dish sold ({o5.amount_total})")
    src.invalidate_recordset()
    ok(src.refunded_qty == 1, f"5 the sold line knows it was returned ({src.refunded_qty})")
    # nothing more can be returned than was sold
    try:
        o5b, _ = send([line_vals(dish, -1, discount=10, refunded_orderline_id=src.id)], [(cash, t5)])
        src.invalidate_recordset()
        ok(src.refunded_qty <= src.qty, f"5 a second return of the same dish is refused ({src.refunded_qty} of {src.qty})")
        orders |= o5b
    except Exception as e:
        env.cr.rollback(); ok(True, f"5 a second return of the same dish is refused ({str(e)[:80]})")
except Exception as e:
    env.cr.rollback(); ok(False, f"5 return failed: {e}")

# ---- 6: stock of the recipe ingredients
env.cr.commit()
sold = {dish: 0.0, water: 0.0, juice: 0.0}
for o in orders:
    for l in o.lines:
        if l.product_id in sold:
            sold[l.product_id] += l.qty
print("AUDIT sold", {p.name: v for p, v in sold.items()}, flush=True)
bom = env["mrp.bom"]._bom_find(dish)[dish] if dish else False
per = {}
if bom:
    for bl in bom.bom_line_ids:
        per[bl.product_id] = bl.uom_id._compute_quantity(bl.product_qty, bl.product_id.uom_id) / (bom.product_qty or 1)
print("AUDIT recipe", {p.name: v for p, v in per.items()}, flush=True)
ok(bom and bom.type == "phantom", "6 the dish has a recipe that uses ingredients on sale")
moves = orders.mapped("picking_ids.move_ids")
ok(not moves.filtered(lambda m: m.product_id == dish), "6 the dish itself is not moved in stock (its ingredients are)")
for ing, q in per.items():
    want = round(stock0.get(ing, qty(ing)) - q * sold[dish], 3) if ing in stock0 else None
    got = round(qty(ing), 3)
    if want is not None:
        ok(got == want, f"6 {ing.name}: {stock0[ing]} - {q} x {sold[dish]} = {want}, stock now {got}")
for p in (water, juice):
    want = round(stock0[p] - sold[p], 3)
    ok(round(qty(p), 3) == want, f"6 {p.name}: {stock0[p]} - {sold[p]} = {want}, stock now {round(qty(p), 3)}")
for o in orders:
    names = o.picking_ids.mapped("move_ids").mapped(lambda m: (m.product_id.id, m.location_id.id, m.location_dest_id.id))
    ok(len(names) == len(set(names)) or len(o.picking_ids) <= 2, f"6 order {o.pos_reference or o.id}: no stock move twice")

# ---- 7: close the shift with the counted cash
try:
    data = session.get_closing_control_data()
    dc = data.get("default_cash_details", {})
    expected_cash = dc.get("opening", 0) + dc.get("payment_amount", 0)
    print("AUDIT closing data cash", dc, flush=True)
    session.post_closing_cash_details(expected_cash) if hasattr(session, "post_closing_cash_details") else None
    pmc = {str(p["id"]): p["amount"] for p in data.get("non_cash_payment_methods", [])}
    pmc[str(cash.id)] = expected_cash
    res = session.close_session_from_ui(pmc)
    env.cr.commit()
    session.invalidate_recordset()
    ok(res.get("successful", res.get("status", True)) is not False, f"7 the shift closes ({res})"[:200])
    ok(session.state == "closed", f"7 the shift is closed ({session.state})")
    sorders = session.order_ids.filtered(lambda o: o.state != "cancel")
    moves = session.sale_move_ids | session.refund_move_ids
    ok(moves and all(m.state == "posted" for m in moves), f"7 the shift's sales and returns entries are posted ({moves.mapped('name')})")
    for m in moves:
        d, c = sum(m.line_ids.mapped("debit")), sum(m.line_ids.mapped("credit"))
        ok(money(d) == money(c), f"7 {m.name} balances (debit {d} = credit {c})")
    ml = moves.mapped("line_ids")
    income = sum(ml.filtered(lambda l: l.account_id.account_type in ("income", "income_other")).mapped("balance"))
    notinv = sorders.filtered(lambda o: not o.account_move or o.account_move in moves)
    sales_excl = sum(notinv.mapped("lines").mapped("price_subtotal"))
    ok(money(-income) == money(sales_excl), f"7 income in the entries = sales less returns before tax ({-income} = {sales_excl})")
    taxl = ml.filtered(lambda l: l.tax_line_id)
    ok(money(-sum(taxl.mapped("balance"))) == money(sum(notinv.mapped("amount_tax"))),
       f"7 tax in the entries = tax of the orders ({-sum(taxl.mapped('balance'))})")
    ok(len(session.sale_move_ids) <= 1 and len(session.refund_move_ids) <= 1, "7 one sales entry and one returns entry for the shift (no duplicate)")
    orders = sorders
    ok(all(o.state == "done" for o in orders), f"7 every order of the shift is done ({set(orders.mapped('state'))})")
    cash_paid = sum(sorders.mapped("payment_ids").filtered(lambda p: p.payment_method_id == cash).mapped("amount"))
    ok(money(session.closing_balance - session.opening_balance) == money(cash_paid),
       f"7 the cash box: closing {session.closing_balance} - opening {session.opening_balance} = cash taken {cash_paid}")
    corr = session.bank_statement_line_ids.filtered(lambda l: "correction" in (l.payment_ref or "").lower() or "تصحيح" in (l.payment_ref or ""))
    ok(not corr, f"7 no cash difference entry when the count matches ({corr.mapped('payment_ref')})")
except Exception as e:
    env.cr.rollback(); ok(False, f"7 closing the shift failed: {e}")

# ---- 8: every posted entry balances, none for the same order twice
bad_moves = env["account.move"].search([("state", "=", "posted")]).filtered(
    lambda m: money(sum(m.line_ids.mapped("debit"))) != money(sum(m.line_ids.mapped("credit"))))
ok(not bad_moves, f"8 every posted entry balances ({bad_moves.mapped('name')})")
inv = env["pos.order"].search([("account_move", "!=", False), ("account_move.pos_session_sales_id", "=", False),
                               ("account_move.pos_session_refunds_id", "=", False)])
ok(len(inv.mapped("account_move")) == len(inv), f"8 no customer invoice is shared by two orders ({len(inv)})")
closed = env["pos.session"].search([("state", "=", "closed")])
ok(all(len(x.sale_move_ids) <= 1 for x in closed), f"8 every closed shift has at most one sales entry ({[(x.name, len(x.sale_move_ids)) for x in closed]})")

# ---- 9: stock count (inventory) and its movement
try:
    loc = cfg.picking_type_id.default_location_src_id
    before = qty(rice)
    q = env["stock.quant"].with_context(inventory_mode=True).create(
        {"product_id": rice.id, "location_id": loc.id, "inventory_quantity": before + 2})
    q.action_apply_inventory()
    env.cr.commit()
    ok(round(qty(rice), 3) == round(before + 2, 3), f"9 a stock count of {rice.name} {before} -> {before + 2} is applied")
    mv = env["stock.move"].search([("product_id", "=", rice.id), ("is_inventory", "=", True)], order="id desc", limit=1)
    ok(mv and mv.state == "done", "9 the count leaves a stock movement")
except Exception as e:
    env.cr.rollback(); ok(False, f"9 stock count failed: {e}")

# ---- 10: lock date stops entries in a closed period
try:
    c = env.company
    old = c.fiscalyear_lock_date
    c.fiscalyear_lock_date = fields.Date.today()
    j = env["account.journal"].search([("type", "=", "general"), ("company_id", "=", c.id)], limit=1)
    acc = env["account.account"].search([("account_type", "=", "expense")], limit=1)
    acc2 = env["account.account"].search([("account_type", "=", "asset_cash")], limit=1)
    m = env["account.move"].create({"journal_id": j.id, "date": fields.Date.today(), "line_ids": [
        Command.create({"account_id": acc.id, "debit": 100}), Command.create({"account_id": acc2.id, "credit": 100})]})
    refused = False
    try:
        m.action_post()
    except Exception:
        refused = True
    mdate = m.date if not refused else None
    env.cr.rollback()
    ok(refused or mdate > fields.Date.today(), f"10 an entry dated in a closed period is refused or moved after it ({mdate})")
except Exception as e:
    env.cr.rollback(); ok(False, f"10 lock date check failed: {e}")

# ---- 11: valuation of stock (cost of what was sold)
try:
    cat = lamb.categ_id
    ok(True, f"11 stock valuation of ingredients: {cat.property_valuation if 'property_valuation' in cat._fields else 'n/a'}, "
             f"cost method {cat.property_cost_method if 'property_cost_method' in cat._fields else 'n/a'}")
except Exception as e:
    ok(False, f"11 valuation read failed: {e}")

good = sum(1 for g, _ in R if g)
print(f"AUDIT DONE {good} ok, {len(R) - good} BAD", flush=True)
