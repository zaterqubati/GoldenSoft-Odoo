from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    gs_invoice_id = fields.Many2one("account.move", "الفاتورة", index="btree_not_null", readonly=True, copy=False)
    gs_invoice_kind = fields.Selection([("out", "صرف بالفاتورة"), ("back", "إلغاء أثر الفاتورة")],
                                       "نوع الحركة", readonly=True, copy=False)
