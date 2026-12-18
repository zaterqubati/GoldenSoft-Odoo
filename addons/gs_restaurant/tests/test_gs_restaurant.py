# Copyright Golden Soft. Proprietary module.
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsRestaurant(TransactionCase):
    """Checks the restaurant the install hook created."""

    def setUp(self):
        super().setUp()
        self.config = self.env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)

    def test_config(self):
        self.assertTrue(self.config, "the restaurant POS exists")
        self.assertTrue(self.config.module_pos_restaurant)
        self.assertTrue(self.config.module_pos_hr)
        self.assertTrue(self.config.gs_mixed_currency)

    def test_currencies(self):
        cash = self.config.payment_method_ids.filtered(lambda p: p.type == "cash")
        self.assertEqual(set(cash.currency_ids.mapped("name")), {"YER", "SAR", "USD"})
        self.assertEqual(self.env.company.currency_id.name, "YER")
        sar = self.env.ref("base.SAR")
        self.assertAlmostEqual(sar.with_company(self.env.company).inverse_rate, 425.0, places=2)

    def test_floors_and_menu(self):
        names = self.config.floor_ids.mapped("name")
        for n in ("الصالة الرئيسية", "قسم العائلات"):
            self.assertIn(n, names)
        self.assertGreaterEqual(len(self.config.floor_ids.table_ids), 10)
        products = self.env["product.template"].search([("pos_categ_ids.name", "=", "مشويات")])
        self.assertGreaterEqual(len(products), 4)
        self.assertFalse(products.taxes_id)

    def test_staff(self):
        self.assertEqual(self.config.cashier_employee_ids.mapped("name"), ["كاشير"])
        self.assertIn("مدير المطعم", self.config.manager_employee_ids.mapped("name"))

    def test_arabic_account_names(self):
        sales = self.env["account.account"].search(
            [*self.env["account.account"]._check_company_domain(self.env.company), ("account_type", "=", "income")])
        self.assertIn("إيرادات المبيعات", sales.with_context(lang="en_US").mapped("name"))
        cash = self.config.payment_method_ids.filtered(lambda p: p.type == "cash").journal_id
        self.assertEqual(cash.with_context(lang="en_US").name, "صندوق المطعم")
        for lang in [code for code, _n in self.env["res.lang"].get_installed()]:
            self.assertEqual(cash.default_account_id.with_context(lang=lang).name, "صندوق المطعم")
