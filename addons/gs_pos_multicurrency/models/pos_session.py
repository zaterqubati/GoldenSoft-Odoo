from odoo import _, api, fields, models
from odoo.exceptions import UserError


class PosSession(models.Model):
    _inherit = "pos.session"

    @api.model_create_multi
    def create(self, vals_list):
        # Golden Soft license: valid key (or trial) and number of registers open at the same time
        open_configs = self.search([("state", "!=", "closed")]).config_id.ids
        new_configs = {v.get("config_id") for v in vals_list}
        self.env["gs.license"]._check("فتح الكاشير", len(set(open_configs) | new_configs))
        return super().create(vals_list)

    gs_cash_count_ids = fields.One2many("gs.pos.session.cash.count", "session_id", string="Cash Count per Currency")

    def _gs_cash_payments(self):
        """Cash payments of the session that end up in the drawer (change lines included)."""
        self.ensure_one()
        cash_pm = self.config_id._get_cash_payment_method()
        orders = self._get_order_for_session_closing()
        return orders.payment_ids.filtered(lambda p: p.payment_method_id == cash_pm), cash_pm

    def gs_get_currency_cash_details(self):
        """Expected drawer content per currency: opening and cash in/out are in the company
        currency, foreign cash comes only from payments made in that currency."""
        self.ensure_one()
        payments, cash_pm = self._gs_cash_payments()
        base = self.currency_id
        totals = {}
        for p in payments:
            cur = p.foreign_currency_id or base
            if cur == base:
                totals[base] = totals.get(base, 0.0) + p.amount
            else:
                totals[cur] = totals.get(cur, 0.0) + (p.amount_currency or 0.0)
        closing = self.get_closing_control_data()["default_cash_details"] if cash_pm else {}
        # every currency the cash method accepts gets a row, even with nothing expected
        for cur in cash_pm.currency_ids if cash_pm else []:
            totals.setdefault(cur, 0.0)
        foreign_in_base = sum(
            p.amount for p in payments if (p.foreign_currency_id or base) != base)
        base_expected = (closing.get("amount", 0.0) or 0.0) - foreign_in_base
        details = [{
            "currency_id": base.id, "name": base.name, "symbol": base.symbol,
            "expected": base.round(base_expected), "rate": 1.0, "is_base": True,
        }]
        for cur, amount in sorted(totals.items(), key=lambda kv: kv[0].name):
            if cur == base:
                continue
            rate = self.env["res.currency"]._get_conversion_rate(base, cur, self.company_id, fields.Date.context_today(self))
            details.append({
                "currency_id": cur.id, "name": cur.name, "symbol": cur.symbol,
                "expected": cur.round(amount), "rate": rate, "is_base": False,
            })
        return details

    def gs_save_currency_counts(self, counts):
        """Store the counted amount per currency and return the total in the company currency,
        to be used as the counted cash of the standard closing.
        :param dict counts: {currency_id: counted_amount}"""
        self.ensure_one()
        if self.state == "closed":
            raise UserError(_("This session is already closed."))
        counts = {int(k): float(v or 0.0) for k, v in (counts or {}).items()}
        details = {d["currency_id"]: d for d in self.gs_get_currency_cash_details()}
        unknown = set(counts) - set(details)
        if unknown:
            raise UserError(_("These currencies are not expected in this cash drawer: %s",
                              ", ".join(self.env["res.currency"].browse(list(unknown)).mapped("name"))))
        self.gs_cash_count_ids.unlink()
        total_base = 0.0
        vals = []
        for cur_id, d in details.items():
            counted = counts.get(cur_id, 0.0)
            vals.append({"session_id": self.id, "currency_id": cur_id, "expected_amount": d["expected"],
                         "counted_amount": counted, "rate": d["rate"]})
            total_base += counted / d["rate"] if d["rate"] else counted
        self.env["gs.pos.session.cash.count"].create(vals)
        return self.currency_id.round(total_base)
