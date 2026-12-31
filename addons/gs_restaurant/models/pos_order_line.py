# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, models
from odoo.exceptions import ValidationError
from odoo.tools import float_compare


class PosOrderLine(models.Model):
    _inherit = "pos.order.line"

    @api.constrains("qty", "refunded_orderline_id")
    def _gs_check_refund_not_more_than_sold(self):
        """Odoo checks this only on the screen: a second register, an old copy of the screen or a
        repeated sending could return the same dish twice. The server refuses it too."""
        for line in self.filtered("refunded_orderline_id"):
            sold = line.refunded_orderline_id
            returned = -sum(sold.refund_orderline_ids.filtered(lambda l: l.order_id.state != "cancel").mapped("qty"))
            rounding = sold.product_id.uom_id.rounding or 0.01
            if float_compare(returned, abs(sold.qty), precision_rounding=rounding) > 0:
                raise ValidationError(
                    "لا يمكن إرجاع أكثر من الكمية المباعة من «%s»: بيع %s وأُرجع %s."
                    % (sold.product_id.display_name, abs(sold.qty), returned))
