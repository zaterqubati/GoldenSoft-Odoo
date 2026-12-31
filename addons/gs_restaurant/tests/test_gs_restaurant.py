# Copyright GOLDEN ERP. Proprietary module.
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

    def test_return_not_more_than_sold(self):
        from odoo import fields as f
        from odoo.exceptions import ValidationError
        self.config.open_ui()
        session = self.config.current_session_id
        dish = self.env["product.product"].search([("name", "=", "نص مندي لحم")])
        cash = self.config.payment_method_ids.filtered(lambda p: p.type == "cash")[:1]

        def send(qty, refunded=None):
            amount = dish.lst_price * qty
            line = {"qty": qty, "product_id": dish.id, "price_unit": dish.lst_price,
                    "price_subtotal": amount, "price_subtotal_incl": amount}
            if refunded:
                line["refunded_orderline_id"] = refunded.id
            import uuid
            res = self.env["pos.order"].sync_from_ui([{
                "uuid": str(uuid.uuid4()), "amount_total": amount, "amount_tax": 0, "amount_paid": amount,
                "amount_return": 0, "state": "paid", "date_order": f.Datetime.to_string(f.Datetime.now()),
                "company_id": self.env.company.id, "session_id": session.id,
                "lines": [Command.create(line)],
                "payment_ids": [Command.create({"payment_method_id": cash.id, "amount": amount})]}])
            return res

        send(1)
        sold = self.env["pos.order.line"].search([("product_id", "=", dish.id), ("qty", "=", 1),
                                                  ("order_id.session_id", "=", session.id)], order="id desc", limit=1)
        send(-1, sold)
        self.assertEqual(sold.refunded_qty, 1)
        with self.assertRaises(ValidationError):
            send(-1, sold)

    def _kitchen_order(self):
        from odoo import fields as f
        self.config.open_ui()
        session = self.config.current_session_id
        mandi = self.env["product.product"].search([("name", "=", "نص مندي لحم")])
        juice = self.env["product.product"].search([("name", "=", "عصير مانجو")])
        table = self.config.floor_ids.table_ids[:1]
        res = self.env["pos.order"].sync_from_ui([{
            "amount_total": 0, "amount_tax": 0, "amount_paid": 0, "amount_return": 0,
            "state": "draft", "date_order": f.Datetime.to_string(f.Datetime.now()),
            "company_id": self.env.company.id, "session_id": session.id, "table_id": table.id,
            "lines": [Command.create({"qty": 2, "product_id": mandi.id, "price_unit": mandi.lst_price, "note": "بدون بصل",
                                      "price_subtotal": 0, "price_subtotal_incl": 0}),
                      Command.create({"qty": 1, "product_id": juice.id, "price_unit": juice.lst_price,
                                      "price_subtotal": 0, "price_subtotal_incl": 0})],
            "payment_ids": [],
        }])
        order = self.env["pos.order"].browse(res["pos.order"][0]["id"])
        self.env["pos.prep.order"].update_last_order_change(order)   # what the register does on "Order"
        return order, table

    def test_kitchen_display(self):
        order, table = self._kitchen_order()
        prep = order.prep_order_ids
        tickets = [t for t in self.env["pos.prep.order"].gs_kds_tickets() if t["id"] == prep.id]
        self.assertEqual(len(tickets), 1)
        t = tickets[0]
        self.assertEqual(t["state"], "new")
        self.assertEqual(t["table"], table.table_number)
        self.assertEqual({(l["name"], l["qty"]) for l in t["lines"]}, {("نص مندي لحم", 2), ("عصير مانجو", 1)})
        self.assertIn("بدون بصل", [l["note"] for l in t["lines"]])
        # the drinks station sees only the juice
        drinks = self.env["gs.kitchen.station"].search([("name", "=", "المشروبات والحلويات")])
        t2 = [t for t in self.env["pos.prep.order"].gs_kds_tickets(station_id=drinks.id) if t["id"] == prep.id][0]
        self.assertEqual([l["name"] for l in t2["lines"]], ["عصير مانجو"])
        # new -> preparing -> ready -> served
        for expected in ("preparing", "ready", "served"):
            prep.gs_kds_next()
            self.assertEqual(prep.gs_state, expected)
        prep.gs_kds_recall()
        self.assertEqual(prep.gs_state, "preparing")
        line = prep.prep_line_ids[:1]
        line.gs_kds_toggle()
        self.assertTrue(line.gs_done)

    def test_kitchen_cancellation(self):
        order, _table = self._kitchen_order()
        mandi_line = order.lines.filtered(lambda l: l.product_id.name == "نص مندي لحم")
        mandi_line.qty = 1                                           # one portion cancelled at the register
        self.env["pos.prep.order"].update_last_order_change(order)
        t = [t for t in self.env["pos.prep.order"].gs_kds_tickets() if t["id"] == order.prep_order_ids[:1].id][0]
        mandi = [l for l in t["lines"] if l["name"] == "نص مندي لحم"][0]
        self.assertEqual((mandi["qty"], mandi["cancelled"]), (1, 1))

    def test_register_sync_keeps_kitchen_state(self):
        order, _table = self._kitchen_order()
        prep = order.prep_order_ids[:1]
        prep.gs_kds_next()
        self.assertEqual(prep.gs_state, "preparing")
        # the register syncs the record again with what it knows
        prep.write({"gs_state": False})
        self.assertEqual(prep.gs_state, "preparing")
        fields_ = self.env["pos.prep.order"]._load_pos_data_fields(self.config)
        self.assertTrue(fields_)
        self.assertFalse([f for f in fields_ if f.startswith("gs_")])
        self.assertIn("prep_line_ids", fields_)

    def test_reservations(self):
        from datetime import timedelta
        from odoo import fields as f
        from odoo.exceptions import ValidationError
        Res = self.env["gs.table.reservation"]
        table = self.config.floor_ids.table_ids.filtered(lambda t: t.seats >= 4)[:1]
        start = f.Datetime.now() + timedelta(hours=1)
        r1 = Res.create({"name": "أبو محمد", "phone": "771234567", "guests": 4, "table_id": table.id,
                         "date_start": start, "duration": 2})
        self.assertEqual(r1.date_end, start + timedelta(hours=2))
        with self.assertRaises(ValidationError):
            Res.create({"name": "آخر", "guests": 2, "table_id": table.id,
                        "date_start": start + timedelta(minutes=30), "duration": 1})
        r2 = Res.create({"name": "بعده", "guests": 2, "table_id": table.id,
                         "date_start": start + timedelta(hours=2), "duration": 1})   # right after: allowed
        upcoming = Res.gs_pos_upcoming(self.config.id, hours_ahead=6)
        self.assertEqual(upcoming[str(table.id)]["name"], "أبو محمد")
        self.assertFalse(upcoming[str(table.id)]["now"])
        r1.action_cancel()
        self.assertEqual(Res.gs_pos_upcoming(self.config.id, hours_ahead=6)[str(table.id)]["name"], "بعده")
        r2.action_no_show()
        self.assertNotIn(str(table.id), Res.gs_pos_upcoming(self.config.id, hours_ahead=6))


@tagged("post_install", "-at_install", "gs")
class TestGsSystemSettings(TransactionCase):

    def test_settings_screen(self):
        action = self.env.ref("gs_restaurant.action_gs_system_settings")
        view = self.env.ref("gs_restaurant.view_gs_system_settings")
        self.assertEqual(action.view_id, view)
        arch = self.env["res.config.settings"].get_view(view.id, "form")["arch"]
        for tab in ["الإعدادات العامة", "إعدادات الحسابات", "إعدادات المخازن", "إعدادات المشتريات",
                    "إعدادات نقاط البيع", "إعدادات الموارد البشرية", "خيارات الطباعة"]:
            self.assertIn(tab, arch)

    def test_settings_save(self):
        company = self.env.company
        s = self.env["res.config.settings"].create({"gs_month_days": 26, "display_invoice_amount_total_words": True})
        s.execute()
        self.assertEqual(company.gs_month_days, 26)
        self.assertTrue(company.display_invoice_amount_total_words)
        self.assertTrue(self.env["res.config.settings"].create({}).gs_pdf_state)
        self.assertEqual(s.action_gs_printers()["res_model"], "pos.printer")
