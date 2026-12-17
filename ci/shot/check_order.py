o = env["pos.order"].search([], order="id desc", limit=1)
print("ORDER", o.name, "state", o.state, "total", o.amount_total, o.currency_id.name)
for p in o.payment_ids:
    print("  PAY", p.payment_method_id.name, "base", p.amount, "|", p.amount_currency, (p.foreign_currency_id or o.currency_id).name, "change" if p.is_change else "")
