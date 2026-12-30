# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
import re

from odoo import Command, fields
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.test_pos_accounting import TestPosAccounting


class GsReceiptCase(TestPosAccounting):
    """Odoo's register fixtures: product_6 is 10 + 6% tax = 10.60."""


for _name in [n for n in dir(TestPosAccounting) if n.startswith("test")]:
    setattr(GsReceiptCase, _name, None)


@tagged("post_install", "-at_install", "gs")
class TestGsReceiptDesign(GsReceiptCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.design = cls.env["gs.receipt.design"].create({"name": "الصالة", "footer_text": "شكراً"})
        cls.pos_config.gs_receipt_design_id = cls.design

    def _order(self, discount=0.0, paid=10.6, returned=0.0, **extra):
        self.open_pos_session()
        product = self.product_6
        factor = 1 - discount / 100
        incl = round(10.6 * factor, 2)
        order = {
            "amount_total": incl, "amount_tax": round(0.6 * factor, 2), "amount_paid": paid, "amount_return": returned,
            "state": "paid", "date_order": fields.Datetime.to_string(fields.Datetime.now()),
            "company_id": self.env.company.id, "session_id": self.get_pos_session().id,
            "lines": [Command.create({
                "qty": 1, "product_id": product.id, "price_unit": product.lst_price, "discount": discount,
                "price_subtotal": 10.0 * factor, "price_subtotal_incl": incl,
                "tax_ids": [Command.set(product.taxes_id.ids)]})],
            "payment_ids": [Command.create({"payment_method_id": self.cash_pm.id, "amount": paid})],
            **extra,
        }
        data = self.env["pos.order"].sync_from_ui([order])
        return self.env["pos.order"].browse(data["pos.order"][0]["id"])

    def _number(self, text):
        return float(re.sub(r"[^\d.\-]", "", text))

    def test_amounts_add_up(self):
        order = self._order(discount=10, paid=20, returned=-10.46, general_customer_note="زيادة خبز")
        gs = order.order_receipt_generate_data()["gs"]
        gross, discount, final = (self._number(gs[k]) for k in ("gross", "discount", "final"))
        self.assertAlmostEqual(gross, 10.6)
        self.assertAlmostEqual(discount, 1.06)
        self.assertAlmostEqual(gross - discount, final)
        self.assertAlmostEqual(self._number(gs["net"]), order.amount_total)
        self.assertAlmostEqual(sum(self._number(l["amount"]) for l in gs["lines"]), gross)
        self.assertAlmostEqual(self._number(gs["paid"]) - self._number(gs["change"]), order.amount_total)
        self.assertEqual(gs["note"], "زيادة خبز")

    def test_receipt_uses_the_design(self):
        order = self._order()
        html = str(order.order_receipt_generate_html())
        self.assertIn("gs-r", html)
        self.assertIn("المبلغ المدفوع", html)
        self.assertNotIn("Powered by", html)
        self.design.write({"show_paid": False, "language": "en"})
        html = str(order.order_receipt_generate_html())
        self.assertNotIn("Paid", html)
        self.assertIn("Total due", html)

    def test_frame_and_placeholder_logo(self):
        order = self._order()
        self.assertRegex(str(order.order_receipt_generate_html()), r'class="framed"')
        self.assertRegex(str(self.design.preview), r'class="framed"')
        company = self.pos_config.company_id
        company.sudo().logo = False
        self.assertFalse(order.order_receipt_generate_data()["gs"]["logo"])

    def test_gift_receipt_has_no_prices(self):
        html = str(self._order().order_receipt_generate_html(basic_receipt=True))
        self.assertIn("gs-r", html)
        self.assertNotIn("10.60", html)

    def test_without_design_odoo_receipt(self):
        self.pos_config.gs_receipt_design_id = False
        html = str(self._order().order_receipt_generate_html())
        self.assertNotIn("gs-r", html)
        self.assertIn("ticket_reference", html)

    def test_preview_follows_the_screen(self):
        self.assertIn("512px", self.design.preview)
        self.design.write({"paper": "58", "show_note": False})
        self.assertIn("360px", self.design.preview)
        self.assertNotIn("زيادة خبز", self.design.preview)

    def test_sent_to_the_register(self):
        row = self.env["pos.config"]._load_pos_data_read(self.pos_config, self.pos_config)[0]
        self.assertEqual(row["_gs_receipt"]["show"]["table"], True)
        keys = [r["key"] for r in self.env["ir.ui.view"]._load_pos_data_read(self.env["ir.ui.view"], self.pos_config)]
        self.assertIn("gs_receipt_design.receipt", keys)

    def test_waiter_name_is_kept(self):
        waiter = self.env["hr.employee"].sudo().create({"name": "نادل الصالة"})
        cashier = self.env["hr.employee"].sudo().create({"name": "كاشير المساء"})
        order = self._order(employee_id=waiter.id)
        self.assertEqual(order.gs_waiter_name, "نادل الصالة")
        order.write({"employee_id": cashier.id, "gs_waiter_name": False})
        gs = order.order_receipt_generate_data()["gs"]
        self.assertEqual((gs["waiter"], gs["cashier"]), ("نادل الصالة", "كاشير المساء"))

    def test_full_and_short_models(self):
        full = self.env.ref("gs_receipt_design.design_full_80")
        short = self.env.ref("gs_receipt_design.design_short_80")
        self.assertEqual((full.paper, short.paper), ("80", "80"))
        self.assertTrue(full.show_taxes and full.show_customer and full.show_vat)
        self.assertFalse(short.show_taxes or short.show_customer or short.show_unit)
        self.pos_config.gs_receipt_design_id = short
        order = self._order()
        short_html = str(order.order_receipt_generate_html())
        self.pos_config.gs_receipt_design_id = full
        full_html = str(order.order_receipt_generate_html())
        self.assertLess(len(short_html), len(full_html), "the short receipt holds less")
