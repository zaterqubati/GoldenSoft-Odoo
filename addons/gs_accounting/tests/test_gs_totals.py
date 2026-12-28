from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsInvoiceTotals(TransactionCase):

    def test_totals_and_words(self):
        partner = self.env["res.partner"].create({"name": "عميل"})
        move = self.env["account.move"].with_context(lang="ar_001").create({
            "move_type": "out_invoice",
            "partner_id": partner.id,
            "invoice_line_ids": [(0, 0, {"name": "وجبة", "quantity": 3, "price_unit": 100, "discount": 10, "tax_ids": [(6, 0, [])]})],
        })
        self.assertEqual(move.gs_total_qty, 3)
        self.assertAlmostEqual(move.gs_total_discount, 30)
        self.assertAlmostEqual(move.amount_total, 270)
        if move.gs_amount_words:
            self.assertTrue(move.gs_amount_words.endswith("فقط لا غير"), move.gs_amount_words)
        entry = self.env["account.move"].create({"move_type": "entry"})
        self.assertEqual(entry.gs_amount_words, "", "journal entries have no amount in words")
