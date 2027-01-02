import re

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ResCompany(models.Model):
    _inherit = "res.company"

    gs_code = fields.Char("رمز الشركة / الفرع", copy=False, index=True,
                          help="رمز قصير ثابت يظهر في التقارير والمستندات، مثل C001 أو FR02.")
    gs_name_en = fields.Char("الاسم بالإنجليزية")
    gs_state = fields.Selection([("active", "نشط"), ("suspended", "موقوف")], "الحالة", default="active", required=True,
                                help="الفرع الموقوف لا تُرحَّل فيه قيود ولا فواتير جديدة، وتبقى بياناته كما هي.")
    gs_branch_manager_id = fields.Many2one("res.users", "مدير الفرع")
    gs_is_branch = fields.Boolean("فرع", compute="_compute_gs_is_branch")

    _gs_code_unique = models.Constraint("unique(gs_code)", "رمز الشركة أو الفرع مستخدم من قبل.")

    @api.depends("parent_id")
    def _compute_gs_is_branch(self):
        for company in self:
            company.gs_is_branch = bool(company.parent_id)

    @api.model
    def _gs_next_code(self):
        used = self.sudo().with_context(active_test=False).search([("gs_code", "!=", False)]).mapped("gs_code")
        top = max([int(m.group(1)) for c in used if (m := re.fullmatch(r"C(\d+)", c or ""))] or [0])
        return f"C{top + 1:03d}"

    def _gs_refuse_used_code(self, code):
        """Say so in plain words before the database refuses a code another company has."""
        if code and self.sudo().with_context(active_test=False).search_count(
                [("gs_code", "=", code), ("id", "not in", self.ids)]):
            raise ValidationError(_("الرمز «%s» مستخدم لشركة أو فرع آخر.", code))

    def write(self, vals):
        if vals.get("gs_code"):
            self._gs_refuse_used_code(vals["gs_code"])
        return super().write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("gs_code"):
                self.browse()._gs_refuse_used_code(vals["gs_code"])
        companies = super().create(vals_list)
        for company in companies.filtered(lambda c: not c.gs_code):
            company.gs_code = self._gs_next_code()
        return companies

    @api.constrains("gs_code")
    def _check_gs_code(self):
        for company in self:
            if not company.gs_code:
                continue
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,12}", company.gs_code):
                raise ValidationError(_("رمز الشركة أو الفرع: حروف إنجليزية وأرقام فقط، حتى 12 خانة."))


    @api.model
    def _gs_fill_codes(self):
        """Give a code to every company that has none (companies made before codes existed). Runs at
        every update of the module; a company that has a code keeps it."""
        for company in self.sudo().with_context(active_test=False).search([("gs_code", "=", False)], order="id"):
            company.gs_code = self._gs_next_code()
        return True
