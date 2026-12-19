# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, fields, models
from odoo.exceptions import UserError


class GsSalaryAdvance(models.Model):
    _name = "gs.salary.advance"
    _description = "Salary advance"
    _order = "date desc, id desc"

    name = fields.Char("المرجع", default="سلفة", required=True)
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    date = fields.Date("التاريخ", required=True, default=fields.Date.context_today)
    amount = fields.Monetary("المبلغ", required=True)
    installments = fields.Integer("عدد الأقساط", default=1, required=True)
    installment = fields.Monetary("القسط الشهري", compute="_compute_amounts", store=True)
    deducted = fields.Monetary("المخصوم", compute="_compute_amounts", store=True)
    remaining = fields.Monetary("المتبقي", compute="_compute_amounts", store=True)
    deduction_ids = fields.One2many("gs.payslip.advance", "advance_id", string="الخصومات")
    payment_journal_id = fields.Many2one("account.journal", "الصرف من", domain=[("type", "in", ("cash", "bank"))])
    move_id = fields.Many2one("account.move", "القيد", readonly=True, copy=False)
    state = fields.Selection([("draft", "مسودة"), ("paid", "مصروفة"), ("done", "مسددة")],
                             default="draft", string="الحالة")

    @api.depends("amount", "installments", "deduction_ids.amount", "deduction_ids.payslip_id.state")
    def _compute_amounts(self):
        for adv in self:
            adv.installment = adv.amount / max(adv.installments, 1)
            adv.deducted = sum(adv.deduction_ids.filtered(
                lambda d: d.payslip_id.state in ("confirmed", "posted")).mapped("amount"))
            adv.remaining = adv.amount - adv.deducted

    def action_pay(self):
        """Pays the advance in cash: Dr employee advances / Cr cash or bank."""
        for adv in self:
            company = adv.company_id
            company.gs_payroll_setup_accounts()
            if not adv.payment_journal_id or not adv.payment_journal_id.default_account_id:
                raise UserError("اختر الصندوق أو البنك الذي تُصرف منه السلفة.")
            move = self.env["account.move"].create({
                "move_type": "entry", "journal_id": company.gs_payroll_journal_id.id, "date": adv.date,
                "ref": f"{adv.name} - {adv.employee_id.name}",
                "line_ids": [
                    (0, 0, {"account_id": company.gs_advance_account_id.id, "name": adv.name,
                            "partner_id": adv.employee_id.work_contact_id.id, "debit": adv.amount, "credit": 0}),
                    (0, 0, {"account_id": adv.payment_journal_id.default_account_id.id, "name": adv.name,
                            "debit": 0, "credit": adv.amount}),
                ]})
            move.action_post()
            adv.write({"move_id": move.id, "state": "paid"})

    def _gs_due(self):
        """Installment to deduct this month, never more than what is left."""
        self.ensure_one()
        return min(self.installment, self.remaining) if self.state == "paid" else 0.0
