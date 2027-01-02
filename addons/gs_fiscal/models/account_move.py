from odoo import _, fields, models
from odoo.exceptions import UserError


class AccountMove(models.Model):
    _inherit = "account.move"

    gs_fiscal_period_id = fields.Many2one("gs.fiscal.period", "الفترة المالية", compute="_compute_gs_fiscal")
    gs_fiscal_year_id = fields.Many2one("gs.fiscal.year", "السنة المالية", compute="_compute_gs_fiscal")

    def _compute_gs_fiscal(self):
        Year = self.env["gs.fiscal.year"]
        for move in self:
            period = Year._gs_period_for(move.company_id, move.date)
            move.gs_fiscal_period_id = period
            move.gs_fiscal_year_id = period.year_id

    def _gs_check_period(self, what):
        """No entry goes into, or comes out of, a closed period. A company with no fiscal years defined
        works as before."""
        Year = self.env["gs.fiscal.year"]
        for move in self:
            period = Year._gs_period_for(move.company_id, move.date)
            if period and (period.state == "closed" or period.year_id.state == "closed"):
                raise UserError(_("الفترة المالية «%(p)s» مغلقة، فلا يمكن %(w)s «%(m)s» بتاريخ %(d)s. "
                                  "غيّر التاريخ أو اطلب من مدير الحسابات إعادة فتح الفترة.",
                                  p=period.name, w=what, m=move.name or move.ref or _("القيد"), d=move.date))

    def _post(self, soft=True):
        self._gs_check_period(_("ترحيل"))
        return super()._post(soft=soft)

    def button_draft(self):
        self.filtered(lambda m: m.state == "posted")._gs_check_period(_("إرجاع إلى مسودة"))
        return super().button_draft()
