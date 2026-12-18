# Copyright Golden Soft. Proprietary module.
from odoo import Command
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

    def test_recipes_and_dish_cost(self):
        dish = self.env["product.template"].search([("name", "=", "نص مندي لحم")])
        self.assertTrue(dish.gs_recipe_id, "every dish has its recipe")
        # 0.6 kg lamb * 9000 + 0.5 kg rice * 1600 + 0.02 kg spices * 6000 + 0.04 l oil * 1800
        self.assertAlmostEqual(dish.gs_recipe_cost, 5400 + 800 + 120 + 72, places=2)
        self.assertAlmostEqual(dish.gs_margin, 12500 - 6392, places=2)
        lamb = self.env["product.product"].search([("name", "=", "لحم غنم")])
        self.assertEqual(lamb.qty_available, 60)

    def test_sale_consumes_ingredients(self):
        from odoo import fields as f
        lamb = self.env["product.product"].search([("name", "=", "لحم غنم")])
        rice = self.env["product.product"].search([("name", "=", "رز بسمتي")])
        water = self.env["product.product"].search([("name", "=", "ماء صغير")])
        before = (lamb.qty_available, rice.qty_available, water.qty_available)
        self.config.open_ui()
        session = self.config.current_session_id
        dish = self.env["product.product"].search([("name", "=", "نص مندي لحم")])
        cash = self.config.payment_method_ids.filtered(lambda p: p.type == "cash")[:1]
        total = dish.lst_price * 2 + water.lst_price
        self.env["pos.order"].sync_from_ui([{
            "amount_total": total, "amount_tax": 0, "amount_paid": total, "amount_return": 0,
            "state": "paid", "date_order": f.Datetime.to_string(f.Datetime.now()),
            "company_id": self.env.company.id, "session_id": session.id,
            "lines": [Command.create({"qty": 2, "product_id": dish.id, "price_unit": dish.lst_price,
                                      "price_subtotal": dish.lst_price * 2, "price_subtotal_incl": dish.lst_price * 2}),
                      Command.create({"qty": 1, "product_id": water.id, "price_unit": water.lst_price,
                                      "price_subtotal": water.lst_price, "price_subtotal_incl": water.lst_price})],
            "payment_ids": [Command.create({"payment_method_id": cash.id, "amount": total})],
        }])
        lamb.invalidate_recordset(); rice.invalidate_recordset(); water.invalidate_recordset()
        self.assertAlmostEqual(lamb.qty_available, before[0] - 1.2, places=3)
        self.assertAlmostEqual(rice.qty_available, before[1] - 1.0, places=3)
        self.assertAlmostEqual(water.qty_available, before[2] - 1, places=3)
