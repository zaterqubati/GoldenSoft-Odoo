from odoo import api, models


class ResCompany(models.Model):
    _inherit = "res.company"

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        self.env["gs.sod.policy"]._gs_create_defaults(companies)
        # a new branch opens at once for users whose roles cover the whole company or all companies
        users = self.env["gs.user.role"].sudo().search([("role_id.default_scope", "in", ("company", "all"))]).user_id
        users._gs_sync_roles()
        return companies
