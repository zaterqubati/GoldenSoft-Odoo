from odoo import models

from odoo.addons.gs_access.models.gs_guard import gs_check_operation


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    # approving an order commits the company's money: a permission of its own, as for invoices
    def button_confirm(self):
        gs_check_operation(self, "approve", "button_confirm")
        return super().button_confirm()

    def button_approve(self, force=False):
        gs_check_operation(self, "approve", "button_approve")
        return super().button_approve(force=force)

    def button_cancel(self):
        gs_check_operation(self, "cancel", "button_cancel")
        return super().button_cancel()
