# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, fields, models


class PosConfig(models.Model):
    _inherit = "pos.config"

    gs_receipt_design_id = fields.Many2one(
        "gs.receipt.design", "تصميم الفاتورة", ondelete="set null", copy=True,
        help="شكل الفاتورة التي يطبعها هذا الكاشير. اتركه فارغاً لطباعة الشكل الأساسي.")

    @api.model
    def _load_pos_data_read(self, records, config):
        rows = super()._load_pos_data_read(records, config)
        if rows:
            design = config.sudo().gs_receipt_design_id
            rows[0]["_gs_receipt"] = design._gs_settings() if design else False
        return rows
