import logging

from odoo import _, api, fields, models
from odoo.exceptions import UserError

_logger = logging.getLogger(__name__)


class AccountMove(models.Model):
    _inherit = "account.move"

    gs_warehouse_id = fields.Many2one(
        "stock.warehouse", "المستودع", compute="_compute_gs_warehouse_id", store=True, readonly=False,
        precompute=True, check_company=True, copy=False,
        help="المستودع الذي تخرج منه أصناف الفاتورة أو تعود إليه.")
    gs_picking_ids = fields.One2many("stock.picking", "gs_invoice_id", "حركات المخزون", readonly=True)
    gs_picking_count = fields.Integer("عدد حركات المخزون", compute="_compute_gs_picking_count")

    @api.depends("company_id", "move_type")
    def _compute_gs_warehouse_id(self):
        cache = {}
        for move in self:
            if move.move_type not in ("out_invoice", "out_refund"):
                move.gs_warehouse_id = False
                continue
            if move.gs_warehouse_id and move.gs_warehouse_id.company_id == move.company_id:
                continue
            company = move.company_id
            if company.id not in cache:
                cache[company.id] = company.gs_warehouse_id or self.env["stock.warehouse"].sudo().search(
                    [("company_id", "=", company.id)], limit=1)
            move.gs_warehouse_id = cache[company.id]

    def _compute_gs_picking_count(self):
        for move in self:
            move.gs_picking_count = len(move.gs_picking_ids)

    # ------------------------------------------------------------------ which invoices move stock
    def _gs_moves_stock(self):
        """True for a customer invoice or credit note entered in accounting. Invoices of cashier orders,
        debit notes (price corrections) and invoices of sales orders already moved their goods."""
        self.ensure_one()
        if self.move_type not in ("out_invoice", "out_refund") or not self.company_id.gs_invoice_stock:
            return False
        if "pos_order_ids" in self._fields and self.sudo().pos_order_ids:
            return False
        if "debit_origin_id" in self._fields and self.debit_origin_id:
            return False
        if self.move_type == "out_refund" and "pos_order_ids" in self._fields and self.reversed_entry_id \
                and self.reversed_entry_id.sudo().pos_order_ids:
            return False
        lines = self.invoice_line_ids
        if "sale_line_ids" in lines._fields and lines.sudo().sale_line_ids:
            return False
        return True

    def _gs_stock_lines(self):
        """Invoice lines whose product is kept in stock, or a dish whose ingredients are (kit)."""
        lines = self.invoice_line_ids.filtered(
            lambda l: l.display_type == "product" and l.product_id and l.quantity > 0)
        kits = self.env["product.product"]
        if "mrp.bom" in self.env:
            found = self.env["mrp.bom"].sudo()._bom_find(lines.product_id, company_id=self.company_id.id, bom_type="phantom")
            kits = self.env["product.product"].browse([p.id for p, bom in found.items() if bom])
        return lines.filtered(lambda l: l.product_id.is_storable or l.product_id in kits)

    def _gs_stock_balance(self):
        """+1 when the invoice's goods are out (or, for a credit note, back in), 0 when not moved or undone."""
        self.ensure_one()
        done = self.sudo().gs_picking_ids.filtered(lambda p: p.state != "cancel")
        return len(done.filtered(lambda p: p.gs_invoice_kind == "out")) - len(done.filtered(lambda p: p.gs_invoice_kind == "back"))

    def _gs_make_picking(self, reverse=False):
        """A stock transfer for the invoice lines, validated at once. An invoice takes the goods out to the
        customer; a credit note brings them back. ``reverse`` undoes one of these (invoice reset to draft)."""
        self.ensure_one()
        lines = self._gs_stock_lines()
        if not lines:
            return self.env["stock.picking"]
        warehouse = self.gs_warehouse_id or self.company_id.gs_warehouse_id or self.env["stock.warehouse"].sudo().search(
            [("company_id", "=", self.company_id.id)], limit=1)
        if not warehouse:
            raise UserError(_("لا يوجد مستودع لهذا الفرع، فلا يمكن صرف أصناف الفاتورة %s. أنشئ مستودعاً أو أوقف "
                              "«فواتير المبيعات تحرك المخزون» في إعداد الفرع.", self.name))
        outgoing = (self.move_type == "out_invoice") != reverse
        ptype = warehouse.out_type_id if outgoing else (warehouse.in_type_id)
        customers = self.env.ref("stock.stock_location_customers")
        stock = warehouse.lot_stock_id
        src, dest = (stock, customers) if outgoing else (customers, stock)
        Picking = self.env["stock.picking"].sudo().with_company(self.company_id)
        picking = Picking.create({
            "picking_type_id": ptype.id,
            "partner_id": self.partner_id.id,
            "location_id": src.id,
            "location_dest_id": dest.id,
            "origin": self.name,
            "company_id": self.company_id.id,
            "gs_invoice_id": self.id,
            "gs_invoice_kind": "back" if reverse else "out",
            "move_ids": [(0, 0, {
                "product_id": line.product_id.id,
                "product_uom_qty": line.quantity,
                "uom_id": (line.product_uom_id or line.product_id.uom_id).id,
                "location_id": src.id,
                "location_dest_id": dest.id,
                "company_id": self.company_id.id,
            }) for line in lines],
        })
        picking.action_confirm()          # a dish (kit) becomes the moves of its ingredients here
        if picking.move_ids.filtered(lambda m: m.product_id.tracking in ("lot", "serial")):
            self.message_post(body=_("حركة المخزون %s تنتظر أرقام الدفعات أو الأرقام التسلسلية من أمين المخزون.",
                                     picking.name))
            return picking
        for move in picking.move_ids:
            move.quantity = move.product_uom_qty
            move.picked = True
        res = picking.with_context(skip_backorder=True, picking_ids_not_to_backorder=picking.ids,
                                   skip_sms=True, skip_expired=True).button_validate()
        if picking.state != "done":
            _logger.warning("GOLDEN ERP: transfer %s of %s left in state %s (%s)", picking.name, self.name, picking.state, res)
            self.message_post(body=_("لم تُكمَل حركة المخزون %s تلقائياً، أكملها من المخزون.", picking.name))
        return picking

    def _post(self, soft=True):
        posted = super()._post(soft=soft)
        for move in posted:
            if move._gs_moves_stock() and move._gs_stock_balance() == 0:
                move._gs_make_picking()
        return posted

    def button_draft(self):
        for move in self:
            if move.state == "posted" and move._gs_stock_balance() > 0:
                move._gs_make_picking(reverse=True)
        return super().button_draft()

    def action_gs_open_pickings(self):
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id("stock.action_picking_tree_all")
        action["domain"] = [("gs_invoice_id", "=", self.id)]
        action["context"] = {"create": False}
        if len(self.gs_picking_ids) == 1:
            action.update({"views": [(False, "form")], "res_id": self.gs_picking_ids.id})
        return action
