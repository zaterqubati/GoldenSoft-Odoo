from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsInvoiceStock(TransactionCase):
    """A customer invoice entered in accounting takes its goods out of the warehouse, a credit note brings
    them back, resetting the invoice to draft undoes it; services, debit notes and the switch left off move nothing."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.warehouse = cls.env["stock.warehouse"].search([("company_id", "=", cls.company.id)], limit=1)
        cls.partner = cls.env["res.partner"].create({"name": "عميل الفواتير"})
        cls.item = cls.env["product.product"].create({
            "name": "عصير معلب", "type": "consu", "is_storable": True, "list_price": 500})
        cls.service = cls.env["product.product"].create({"name": "خدمة تجهيز", "type": "service", "list_price": 900})
        cls.env["stock.quant"]._update_available_quantity(cls.item, cls.warehouse.lot_stock_id, 20)

    def _qty(self, product=None):
        product = product or self.item
        return product.with_context(warehouse_id=self.warehouse.id).qty_available

    def _invoice(self, move_type="out_invoice", product=None, qty=3, post=True):
        move = self.env["account.move"].create({
            "move_type": move_type, "partner_id": self.partner.id, "invoice_date": "2027-01-02",
            "invoice_line_ids": [(0, 0, {"product_id": (product or self.item).id, "quantity": qty, "price_unit": 500})],
        })
        if post:
            move.action_post()
        return move

    def test_invoice_takes_goods_out(self):
        self.assertEqual(self._qty(), 20)
        inv = self._invoice()
        self.assertEqual(inv.gs_warehouse_id, self.warehouse)
        self.assertEqual(len(inv.gs_picking_ids), 1)
        picking = inv.gs_picking_ids
        self.assertEqual(picking.state, "done")
        self.assertEqual(picking.origin, inv.name)
        self.assertEqual(picking.location_dest_id, self.env.ref("stock.stock_location_customers"))
        self.assertEqual(self._qty(), 17)
        self.assertEqual(inv.gs_picking_count, 1)
        action = inv.action_gs_open_pickings()
        self.assertEqual(action.get("res_id"), picking.id)

    def test_credit_note_brings_goods_back(self):
        self._invoice(qty=5)
        self.assertEqual(self._qty(), 15)
        refund = self._invoice("out_refund", qty=2)
        self.assertEqual(refund.gs_picking_ids.state, "done")
        self.assertEqual(refund.gs_picking_ids.location_id, self.env.ref("stock.stock_location_customers"))
        self.assertEqual(self._qty(), 17)

    def test_reversal_from_invoice(self):
        inv = self._invoice(qty=4)
        wizard = self.env["account.move.reversal"].with_context(active_model="account.move", active_ids=inv.ids).create(
            {"journal_id": inv.journal_id.id, "reason": "مرتجع"})
        wizard.refund_moves()
        refund = inv.reversal_move_ids
        self.assertTrue(refund)
        if refund.state == "draft":
            refund.action_post()
        self.assertEqual(self._qty(), 20)

    def test_reset_to_draft_undoes_and_repost_moves_again(self):
        inv = self._invoice(qty=6)
        self.assertEqual(self._qty(), 14)
        inv.button_draft()
        self.assertEqual(self._qty(), 20)
        self.assertEqual(inv._gs_stock_balance(), 0)
        inv.action_post()
        self.assertEqual(self._qty(), 14)
        self.assertEqual(inv._gs_stock_balance(), 1)
        inv.button_cancel()
        self.assertEqual(self._qty(), 20)
        self.assertEqual(len(inv.gs_picking_ids), 4, "out, back, out, back")

    def test_sale_without_stock_goes_negative_not_blocked(self):
        inv = self._invoice(qty=25)
        self.assertEqual(inv.state, "posted")
        self.assertEqual(self._qty(), -5)

    def test_services_move_nothing(self):
        inv = self._invoice(product=self.service)
        self.assertFalse(inv.gs_picking_ids)

    def test_switch_off(self):
        self.company.gs_invoice_stock = False
        inv = self._invoice()
        self.assertFalse(inv.gs_picking_ids)
        self.assertEqual(self._qty(), 20)

    def test_debit_note_moves_nothing(self):
        inv = self._invoice(qty=1)
        wizard = self.env["account.debit.note"].with_context(active_model="account.move", active_ids=inv.ids).create(
            {"reason": "فرق سعر", "copy_lines": True})
        action = wizard.create_debit()
        debit = self.env["account.move"].browse(action["res_id"])
        self.assertEqual(debit.debit_origin_id, inv)
        debit.action_post()
        self.assertFalse(debit.gs_picking_ids)
        self.assertEqual(self._qty(), 19)

    def test_vendor_bill_untouched(self):
        bill = self._invoice("in_invoice")
        self.assertFalse(bill.gs_picking_ids)
        self.assertFalse(bill.gs_warehouse_id)

    def test_kit_takes_ingredients(self):
        if "mrp.bom" not in self.env:
            self.skipTest("no recipes module")
        sugar = self.env["product.product"].create({"name": "سكر", "type": "consu", "is_storable": True})
        self.env["stock.quant"]._update_available_quantity(sugar, self.warehouse.lot_stock_id, 10)
        tea = self.env["product.product"].create({"name": "شاي", "type": "consu", "list_price": 200})
        self.env["mrp.bom"].create({
            "product_tmpl_id": tea.product_tmpl_id.id, "type": "phantom", "product_qty": 1,
            "bom_line_ids": [(0, 0, {"product_id": sugar.id, "product_qty": 0.5})]})
        inv = self._invoice(product=tea, qty=4)
        self.assertEqual(inv.gs_picking_ids.state, "done")
        self.assertEqual(self._qty(sugar), 8)

    def test_form_shows_warehouse(self):
        arch = self.env["account.move"].get_views([(False, "form")])["views"]["form"]["arch"]
        self.assertIn('name="gs_warehouse_id"', arch)
        self.assertIn("action_gs_open_pickings", arch)
