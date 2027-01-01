from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsPaymentReference(TransactionCase):

    def test_reference_on_voucher(self):
        form = self.env["account.payment"].get_views([(False, "form")])["views"]["form"]["arch"]
        self.assertIn('name="payment_reference"', form)
        self.assertIn("المرجع", form)
        lst = self.env["account.payment"].get_views([(False, "list")])["views"]["list"]["arch"]
        self.assertIn('name="payment_reference"', lst)
        journal = self.env["account.journal"].search([("type", "=", "cash"), ("company_id", "=", self.env.company.id)], limit=1) \
            or self.env["account.journal"].create({"name": "صندوق", "code": "GSCSH", "type": "cash"})
        partner = self.env["res.partner"].create({"name": "مورد"})
        pay = self.env["account.payment"].create({
            "payment_type": "outbound", "partner_type": "supplier", "partner_id": partner.id,
            "amount": 1000, "journal_id": journal.id, "payment_reference": "شيك 4471", "memo": "إيجار يناير"})
        pay.action_post()
        self.assertEqual(pay.payment_reference, "شيك 4471")
        found = self.env["account.payment"].search([("payment_reference", "ilike", "4471")])
        self.assertIn(pay, found)
        html = self.env["ir.actions.report"]._render_qweb_html("account.action_report_payment_receipt", pay.ids)[0]
        self.assertIn("شيك 4471", html.decode() if isinstance(html, bytes) else html)
