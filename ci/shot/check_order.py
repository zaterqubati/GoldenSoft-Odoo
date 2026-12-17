o = env["pos.order"].search([], order="id desc", limit=1)
print("ORDER", o.name, "state", o.state, "total", o.amount_total, o.currency_id.name)
for p in o.payment_ids:
    print("  PAY", p.payment_method_id.name, "base", p.amount, "|", p.amount_currency, (p.foreign_currency_id or o.currency_id).name, "change" if p.is_change else "")
s = o.session_id
print("SESSION", s.name, "state", s.state)
for c in s.gs_cash_count_ids:
    print("  COUNT", c.currency_id.name, "expected", c.expected_amount, "counted", c.counted_amount, "diff", c.difference, "in base", c.counted_in_company_currency)
