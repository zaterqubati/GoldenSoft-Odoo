# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, fields, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    gs_recipe_id = fields.Many2one("mrp.bom", string="الوصفة", compute="_compute_gs_recipe")
    gs_recipe_cost = fields.Monetary(string="تكلفة الوصفة", compute="_compute_gs_recipe",
                                     currency_field="currency_id")
    gs_margin = fields.Monetary(string="الربح", compute="_compute_gs_recipe", currency_field="currency_id")
    gs_margin_pct = fields.Float(string="نسبة الربح %", compute="_compute_gs_recipe", digits=(16, 1))

    @api.depends("bom_ids", "bom_ids.type", "bom_ids.bom_line_ids", "bom_ids.bom_line_ids.product_qty",
                 "list_price")
    @api.depends_context("company")
    def _compute_gs_recipe(self):
        for tmpl in self:
            bom = tmpl.bom_ids.filtered(lambda b: b.type == "phantom" and b.active)[:1]
            tmpl.gs_recipe_id = bom
            cost = tmpl._gs_bom_cost(bom) if bom else 0.0
            tmpl.gs_recipe_cost = cost
            tmpl.gs_margin = tmpl.list_price - cost if bom else 0.0
            tmpl.gs_margin_pct = (tmpl.gs_margin / tmpl.list_price * 100.0) if bom and tmpl.list_price else 0.0

    def _gs_bom_cost(self, bom):
        """Cost of one unit of the dish: each ingredient's cost converted to the recipe's unit."""
        total = 0.0
        for line in bom.bom_line_ids:
            comp = line.product_id
            unit_cost = comp.uom_id._compute_price(comp.standard_price, line.product_uom_id) \
                if line.product_uom_id and line.product_uom_id != comp.uom_id else comp.standard_price
            total += unit_cost * line.product_qty
        return total / (bom.product_qty or 1.0)
