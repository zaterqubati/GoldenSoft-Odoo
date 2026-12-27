# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, models


class IrUiView(models.Model):
    _inherit = "ir.ui.view"

    @api.model
    def _get_xml_ids_to_load(self):
        return super()._get_xml_ids_to_load() + ["gs_receipt_design.receipt"]
