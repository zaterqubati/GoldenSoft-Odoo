# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, fields, models


class PosOrder(models.Model):
    _inherit = "pos.order"

    # the employee on an order becomes the cashier who takes the money; the receipt also names
    # the waiter who took the order, so his name is kept when the order is first saved
    gs_waiter_name = fields.Char("النادل", readonly=True, copy=False)

    @api.model_create_multi
    def create(self, vals_list):
        orders = super().create(vals_list)
        for order in orders.filtered(lambda o: not o.gs_waiter_name and o.employee_id):
            order.gs_waiter_name = order.employee_id.sudo().name
        return orders

    def write(self, vals):
        # a register that has not read the name yet sends it empty: keep the saved one
        if "gs_waiter_name" in vals and not vals["gs_waiter_name"]:
            vals = {k: v for k, v in vals.items() if k != "gs_waiter_name"}
        return super().write(vals)
