from odoo import fields, models

GROUP = "gs_access_pos.group_see_cost"


class ProductTemplate(models.Model):
    _inherit = "product.template"

    gs_recipe_cost = fields.Monetary(groups=GROUP)
    gs_margin = fields.Monetary(groups=GROUP)
    gs_margin_pct = fields.Float(groups=GROUP)
