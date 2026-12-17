from odoo import api, models


class PosOrder(models.Model):
    _inherit = "pos.order"

    @api.model
    def _process_payment_lines(self, pos_order, order, pos_session, draft):
        """Standard Odoo books the change in the currency of the first payment. With
        gs_change_in_base_currency the change is always booked in the company currency."""
        result = super()._process_payment_lines(pos_order, order, pos_session, draft)
        if order.config_id.gs_change_in_base_currency:
            change = order.payment_ids.filtered("is_change")
            base = order.currency_id
            for line in change.filtered(lambda p: p.foreign_currency_id and p.foreign_currency_id != base):
                line.write({"foreign_currency_id": base.id, "amount_currency": line.amount})
        return result
