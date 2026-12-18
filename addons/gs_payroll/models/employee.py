# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    gs_allowance_housing = fields.Monetary("بدل سكن", currency_field="gs_currency_id", groups="hr.group_hr_user")
    gs_allowance_transport = fields.Monetary("بدل مواصلات", currency_field="gs_currency_id", groups="hr.group_hr_user")
    gs_allowance_food = fields.Monetary("بدل إعاشة", currency_field="gs_currency_id", groups="hr.group_hr_user")
    gs_allowance_other = fields.Monetary("بدلات أخرى", currency_field="gs_currency_id", groups="hr.group_hr_user")
    gs_si_enrolled = fields.Boolean("مشترك في التأمينات", default=True, groups="hr.group_hr_user")
    gs_tax_exempt = fields.Boolean("معفى من ضريبة المرتبات", groups="hr.group_hr_user")
    gs_currency_id = fields.Many2one("res.currency", related="company_id.currency_id")
    gs_advance_ids = fields.One2many("gs.salary.advance", "employee_id", string="السلف", groups="hr.group_hr_user")

    def _gs_basic(self):
        self.ensure_one()
        version = self.version_id if "version_id" in self._fields else False
        return (version.wage if version else 0.0) or 0.0

    def _gs_allowances(self):
        self.ensure_one()
        return (self.gs_allowance_housing + self.gs_allowance_transport
                + self.gs_allowance_food + self.gs_allowance_other)
