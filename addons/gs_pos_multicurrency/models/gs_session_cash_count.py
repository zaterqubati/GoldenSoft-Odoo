from odoo import api, fields, models


class GsPosSessionCashCount(models.Model):
    """Counted cash per currency at the closing of a POS session."""
    _name = "gs.pos.session.cash.count"
    _description = "POS Session Cash Count per Currency"
    _order = "session_id, currency_id"

    session_id = fields.Many2one("pos.session", required=True, ondelete="cascade", index=True)
    company_id = fields.Many2one(related="session_id.company_id", store=True)
    currency_id = fields.Many2one("res.currency", required=True)
    company_currency_id = fields.Many2one(related="session_id.currency_id", string="Company Currency")
    expected_amount = fields.Monetary(currency_field="currency_id", readonly=True)
    counted_amount = fields.Monetary(currency_field="currency_id")
    difference = fields.Monetary(currency_field="currency_id", compute="_compute_difference", store=True)
    rate = fields.Float(digits=0, readonly=True, help="Units of this currency per 1 unit of the company currency.")
    counted_in_company_currency = fields.Monetary(
        currency_field="company_currency_id", compute="_compute_difference", store=True)

    _session_currency_unique = models.Constraint(
        "unique(session_id, currency_id)", "One count per currency and session.")

    @api.depends("expected_amount", "counted_amount", "rate")
    def _compute_difference(self):
        for rec in self:
            rec.difference = rec.counted_amount - rec.expected_amount
            rec.counted_in_company_currency = rec.counted_amount / rec.rate if rec.rate else rec.counted_amount
