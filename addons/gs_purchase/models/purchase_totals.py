from odoo import api, fields, models

from odoo.addons.gs_accounting.models.account_move import amount_in_words


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    gs_total_qty = fields.Float("إجمالي الكميات", compute="_compute_gs_totals")
    gs_total_discount = fields.Monetary("إجمالي الخصم", compute="_compute_gs_totals", currency_field="currency_id")
    gs_amount_words = fields.Char("المبلغ كتابةً", compute="_compute_gs_totals")

    @api.depends("order_line.product_qty", "order_line.price_unit", "order_line.discount", "amount_total", "currency_id")
    def _compute_gs_totals(self):
        lang = self.env.context.get("lang") or self.env.user.lang
        for order in self:
            lines = order.order_line.filtered(lambda l: not l.display_type)
            order.gs_total_qty = sum(lines.mapped("product_qty"))
            order.gs_total_discount = sum(l.price_unit * l.product_qty * (l.discount or 0) / 100 for l in lines)
            order.gs_amount_words = amount_in_words(order.currency_id, order.amount_total, lang)
