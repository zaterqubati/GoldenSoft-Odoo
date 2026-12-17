from odoo import fields, models


class PosConfig(models.Model):
    _inherit = "pos.config"

    gs_mixed_currency = fields.Boolean(
        string="Mixed Currencies per Order",
        default=True,
        help="Allow one order to be paid with several currencies, "
             "for example part in SAR and the rest in YER.",
    )
    gs_change_in_base_currency = fields.Boolean(
        string="Change in Base Currency",
        default=True,
        help="Always give the change in the company currency, whatever currency the customer paid with.",
    )
