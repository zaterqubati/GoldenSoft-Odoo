from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    pos_gs_mixed_currency = fields.Boolean(related="pos_config_id.gs_mixed_currency", readonly=False)
    pos_gs_change_in_base_currency = fields.Boolean(related="pos_config_id.gs_change_in_base_currency", readonly=False)
