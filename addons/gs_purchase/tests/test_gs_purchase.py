from odoo.tests import Form, TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsPurchase(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.vendor = cls.env["res.partner"].create({"name": "مورد الخضار"})
        cls.tomato = cls.env["product.product"].create({
            "name": "طماطم", "type": "consu", "is_storable": True, "standard_price": 0,
            "purchase_method": "receive",
        })

    def _order(self, qty, price):
        po = self.env["purchase.order"].create({
            "partner_id": self.vendor.id,
            "order_line": [(0, 0, {"product_id": self.tomato.id, "product_qty": qty, "price_unit": price})],
        })
        po.button_confirm()
        return po

    def _receive(self, po):
        picking = po.picking_ids.filtered(lambda p: p.state not in ("done", "cancel"))
        for move in picking.move_ids:
            move.quantity = move.product_uom_qty
            move.picked = True
        picking.button_validate()
        return picking

    def test_settings(self):
        if "cost_method" in self.env.company._fields:
            self.assertEqual(self.env.company.cost_method, "average", "each purchase updates the average cost")
        self.assertEqual(self.env["ir.default"]._get("product.template", "purchase_method"), "receive")

    def test_order_receive_cost(self):
        po = self._order(10, 100)
        self.assertEqual(po.state, "purchase")
        self._receive(po)
        self.assertEqual(self.tomato.qty_available, 10, "receiving puts the goods in stock")
        self.assertAlmostEqual(self.tomato.standard_price, 100)
        self._receive(self._order(10, 200))
        self.assertEqual(self.tomato.qty_available, 20)
        self.assertAlmostEqual(self.tomato.standard_price, 150, msg="the cost is the average of what was paid")

    def test_invoice_payment_return(self):
        po = self._order(5, 40)
        self._receive(po)
        po.action_create_invoice()
        bill = po.invoice_ids
        self.assertEqual(len(bill), 1)
        self.assertEqual(bill.move_type, "in_invoice")
        bill.invoice_date = bill.invoice_date or bill.date
        bill.action_post()
        self.assertEqual(bill.state, "posted", "the invoice makes its accounting entry by itself")
        self.assertAlmostEqual(bill.amount_untaxed, 200)
        payable = bill.line_ids.filtered(lambda l: l.account_id.account_type == "liability_payable")
        self.assertTrue(payable, "the vendor's account is credited")
        # pay the vendor
        wizard = self.env["account.payment.register"].with_context(
            active_model="account.move", active_ids=bill.ids).create({})
        wizard.action_create_payments()
        self.assertIn(bill.payment_state, ("paid", "in_payment"))
        # return to the vendor: a purchase return note
        refund = bill._reverse_moves([{"ref": "مردود"}])
        self.assertEqual(refund.move_type, "in_refund")

    def test_role_rights(self):
        manager = self.env.ref("gs_access.role_company_manager")
        purchaser = self.env.ref("gs_purchase.role_purchaser")
        approve = self.env.ref("gs_purchase.perm_purchase_order_approve")
        self.assertIn(approve, manager.permission_line_ids.permission_id)
        self.assertNotIn(approve, purchaser.permission_line_ids.permission_id, "the manager approves, not the purchaser")
        self.assertIn(self.env.ref("purchase.group_purchase_user"), self.env.ref("gs_access.role_storekeeper").implied_group_ids)
        # the rights come back after gs_access rewrites its roles
        self.env["gs.role"]._gs_purchase_rights()
        self.assertEqual(len(manager.permission_line_ids.filtered(lambda l: l.permission_id == approve)), 1, "no duplicates")

    def test_totals_boxes(self):
        po = self.env["purchase.order"].with_context(lang="ar_001").create({
            "partner_id": self.vendor.id,
            "order_line": [(0, 0, {"product_id": self.tomato.id, "product_qty": 4, "price_unit": 250, "discount": 10})],
        })
        self.assertEqual(po.gs_total_qty, 4)
        self.assertAlmostEqual(po.gs_total_discount, 100)
        if po.gs_amount_words:   # empty only when the words library is missing
            self.assertTrue(po.gs_amount_words.endswith("فقط لا غير"), po.gs_amount_words)
