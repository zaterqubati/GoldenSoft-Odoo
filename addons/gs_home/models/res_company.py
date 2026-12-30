# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Printing works the first time: every company has a document layout.

Without one, Odoo stops the first print of an administrator with the «قم بتهيئة مخطط مستندك»
window and prints nothing until it is filled in. The standard layout is set where none is; a
company that chose its own keeps it.
"""
from odoo import api, models


class ResCompany(models.Model):
    _inherit = "res.company"

    @api.model
    def _gs_default_layout(self):
        layout = self.env.ref("web.external_layout_standard", raise_if_not_found=False)
        if layout:
            self.sudo().search([("external_report_layout_id", "=", False)]).write(
                {"external_report_layout_id": layout.id})

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        layout = self.env.ref("web.external_layout_standard", raise_if_not_found=False)
        if layout:
            companies.filtered(lambda c: not c.external_report_layout_id).sudo().write(
                {"external_report_layout_id": layout.id})
        return companies
