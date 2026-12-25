import uuid

from odoo import Command, fields
from odoo.exceptions import AccessError, UserError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsRegisterRules(TransactionCase):
    """What the register sends is checked on the server, whatever its screen allowed."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        env = cls.env
        cls.config = env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
        if not cls.config:
            return
        Emp = env["hr.employee"]
        cls.cashier = Emp.search([("name", "=", "كاشير")], limit=1)
        cls.waiter = Emp.search([("name", "=", "نادل")], limit=1)
        cls.manager = Emp.search([("name", "=", "مدير المطعم")], limit=1)
        cls.cashier.gs_pos_role_id = env.ref("gs_access.role_cashier")
        cls.waiter.gs_pos_role_id = env.ref("gs_access.role_waiter")
        cls.manager.gs_pos_role_id = env.ref("gs_access.role_branch_manager")
        cls.mandi = env["product.product"].search([("name", "=", "نص مندي لحم")], limit=1)
        cls.config.open_ui()
        cls.session = cls.config.current_session_id
        cls.Order = env["pos.order"].with_context(gs_pos_check_su=True)

    def setUp(self):
        super().setUp()
        if not self.config:
            self.skipTest("restaurant register not installed")

    def _line(self, qty=1, discount=0.0, price=None):
        price = self.mandi.lst_price if price is None else price
        return Command.create({"qty": qty, "product_id": self.mandi.id, "price_unit": price, "discount": discount,
                               "uuid": str(uuid.uuid4()), "price_subtotal": 0, "price_subtotal_incl": 0})

    def _sync(self, employee, lines, ref=None, table=None, state="draft"):
        ref = ref or str(uuid.uuid4())
        res = self.Order.sync_from_ui([{
            "uuid": ref, "amount_total": 0, "amount_tax": 0, "amount_paid": 0, "amount_return": 0,
            "state": state, "date_order": fields.Datetime.to_string(fields.Datetime.now()),
            "company_id": self.env.company.id, "session_id": self.session.id, "employee_id": employee.id,
            "table_id": (table or self.config.floor_ids.table_ids[:1]).id, "lines": lines, "payment_ids": []}])
        return self.env["pos.order"].browse(res["pos.order"][0]["id"]), ref

    def _events(self, ref, action):
        return self.env["gs.pos.event"].search([("order_uuid", "=", ref), ("action", "=", action)])

    # -------------------------------------------------------------- discount
    def test_discount_within_limit_is_logged(self):
        order, ref = self._sync(self.cashier, [self._line(discount=10)])
        self.assertEqual(order.lines.discount, 10)
        self.assertTrue(self._events(ref, "discount"))
        self.assertTrue(self.env["gs.audit.log"].search([("action", "=", "register"), ("detail", "like", "خصم")], limit=1),
                        "the central audit log gets the register event too")

    def test_discount_over_limit_refused(self):
        ref = str(uuid.uuid4())
        with self.assertRaises(UserError) as err:
            self._sync(self.cashier, [self._line(discount=20)], ref=ref)
        self.assertIn("يحتاج اعتماد مشرف", str(err.exception))
        self.assertIn("10", str(err.exception))
        self.assertFalse(self.env["pos.order"].search([("uuid", "=", ref)]))

    def test_supervisor_approval_from_the_server(self):
        ref = str(uuid.uuid4())
        res = self.session.gs_pos_authorize(ref, "discount", "1111", 20)
        self.assertEqual(res["supervisor"], self.manager.name)
        order, _ = self._sync(self.cashier, [self._line(discount=20)], ref=ref)
        self.assertEqual(order.lines.discount, 20)
        self.assertEqual(self._events(ref, "discount").supervisor_id, self.manager)
        # the approval is used: a second order needs its own
        with self.assertRaises(UserError):
            self._sync(self.cashier, [self._line(discount=20)])
        # a supervisor cannot approve more than their own ceiling (branch manager: 50%)
        with self.assertRaises(UserError):
            self.session.gs_pos_authorize(str(uuid.uuid4()), "discount", "1111", 60)

    def test_wrong_pin_locks_after_five_tries(self):
        ref = str(uuid.uuid4())
        for _i in range(5):
            try:        # plain try: the failed tries must stay counted, as after a real refused request
                self.session.gs_pos_authorize(ref, "discount", "9999", 15)
                self.fail("wrong PIN accepted")
            except UserError:
                pass
        self.assertEqual(self.env["gs.pos.event"].search_count(
            [("session_id", "=", self.session.id), ("action", "=", "pin_failed")]), 5)
        with self.assertRaises(UserError) as err:
            self.session.gs_pos_authorize(ref, "discount", "1111", 15)
        self.assertIn("أُوقف", str(err.exception))

    def test_refusal_is_logged_even_though_the_save_fails(self):
        ref = str(uuid.uuid4())
        try:
            self._sync(self.cashier, [self._line(discount=30)], ref=ref)
            self.fail("refused discount saved")
        except UserError:
            pass
        self.assertTrue(self._events(ref, "refused"))

    def test_cashier_cannot_approve(self):
        with self.assertRaises(UserError):
            self.session.gs_pos_authorize(str(uuid.uuid4()), "discount", "2222", 15)

    def test_employee_ceiling_lower_than_role(self):
        self.cashier.write({"gs_pos_discount_limit": True, "gs_pos_max_discount": 5})
        with self.assertRaises(UserError):
            self._sync(self.cashier, [self._line(discount=8)])
        self._sync(self.cashier, [self._line(discount=5)])

    # -------------------------------------------------------------- price
    def test_price_change_needs_permission(self):
        with self.assertRaises(UserError) as err:
            self._sync(self.cashier, [self._line(price=self.mandi.lst_price - 1000)])
        self.assertIn("تعديل السعر", str(err.exception))
        ref = str(uuid.uuid4())
        self.session.gs_pos_authorize(ref, "price", "1111")
        order, _ = self._sync(self.cashier, [self._line(price=self.mandi.lst_price - 1000)], ref=ref)
        self.assertEqual(self._events(ref, "price").value_after, self.mandi.lst_price - 1000)

    # -------------------------------------------------------------- what the kitchen received
    def test_removing_sent_item_needs_approval(self):
        order, ref = self._sync(self.cashier, [self._line(qty=2)])
        self.env["pos.prep.order"].update_last_order_change(order)
        line = order.lines
        update = [Command.update(line.id, {"qty": 1})]
        with self.assertRaises(UserError) as err:
            self._sync(self.cashier, update, ref=ref)
        self.assertIn("حذف صنف أُرسل للمطبخ", str(err.exception))
        self.assertEqual(line.qty, 2)
        with self.assertRaises(UserError):
            self._sync(self.cashier, [Command.delete(line.id)], ref=ref)
        self.session.gs_pos_authorize(ref, "remove", "1111")
        self._sync(self.cashier, update, ref=ref)
        self.assertEqual(line.qty, 1)
        self.assertEqual(self._events(ref, "remove").supervisor_id, self.manager)

    def test_adding_after_sending_is_free(self):
        order, ref = self._sync(self.cashier, [self._line(qty=1)])
        self.env["pos.prep.order"].update_last_order_change(order)
        self._sync(self.cashier, [Command.update(order.lines.id, {"qty": 3})], ref=ref)
        self.assertEqual(order.lines.qty, 3)

    def test_cancelling_sent_order_needs_approval(self):
        order, ref = self._sync(self.cashier, [self._line()])
        self.env["pos.prep.order"].update_last_order_change(order)
        with self.assertRaises(UserError):
            self._sync(self.cashier, [], ref=ref, state="cancel")
        self.session.gs_pos_authorize(ref, "cancel", "1111")
        self._sync(self.cashier, [], ref=ref, state="cancel")
        self.assertTrue(self._events(ref, "cancel"))

    # -------------------------------------------------------------- registers and floors
    def test_waiter_limited_to_his_floors(self):
        floors = self.config.floor_ids
        if len(floors) < 2:
            self.skipTest("one floor only")
        self.waiter.gs_pos_floor_ids = floors[0]
        self._sync(self.waiter, [self._line()], table=floors[0].table_ids[:1])
        with self.assertRaises(UserError) as err:
            self._sync(self.waiter, [self._line()], table=floors[1].table_ids[:1])
        self.assertIn("خارج الصالات", str(err.exception))

    def test_employee_not_on_this_register(self):
        stranger = self.env["hr.employee"].create({"name": "موظف فرع آخر", "gs_pos_role_id": self.env.ref("gs_access.role_cashier").id})
        with self.assertRaises(UserError):
            self._sync(stranger, [self._line()])

    def test_employee_without_role_keeps_odoo_rules(self):
        self.cashier.gs_pos_role_id = False
        order, _ = self._sync(self.cashier, [self._line(discount=40)])
        self.assertEqual(order.lines.discount, 40)

    def test_register_log_is_read_only(self):
        _order, ref = self._sync(self.cashier, [self._line(discount=5)])
        event = self._events(ref, "discount")
        with self.assertRaises(UserError):
            event.write({"value_after": 0})
        with self.assertRaises(UserError):
            event.unlink()

    # -------------------------------------------------------------- cost and margin
    def test_cost_hidden_from_cashiers(self):
        Users = self.env["res.users"].with_context(no_reset_password=True)
        pos_user = Users.create({"name": "كاشير بحساب", "login": "gs_cost_cashier",
                                 "group_ids": [Command.set([self.env.ref("base.group_user").id])]})
        keeper = Users.create({"name": "أمين مخزن", "login": "gs_cost_keeper",
                               "group_ids": [Command.set([self.env.ref("base.group_user").id])]})
        Assign = self.env["gs.user.role"]
        Assign.create({"user_id": pos_user.id, "role_id": self.env.ref("gs_access.role_cashier").id})
        Assign.create({"user_id": keeper.id, "role_id": self.env.ref("gs_access.role_storekeeper").id})
        tmpl = self.mandi.product_tmpl_id
        with self.assertRaises(AccessError):
            tmpl.with_user(pos_user).read(["gs_recipe_cost"])
        self.assertGreater(tmpl.with_user(keeper).read(["gs_recipe_cost"])[0]["gs_recipe_cost"], 0)

    # -------------------------------------------------------------- payment: the waiter takes orders, the cashier the money
    def _paid(self, employee, state="paid"):
        return {"uuid": str(uuid.uuid4()), "session_id": self.session.id, "employee_id": employee.id,
                "table_id": self.config.floor_ids.table_ids[:1].id, "state": state, "lines": [],
                "payment_ids": [Command.create({"amount": 10, "payment_method_id": self.config.payment_method_ids[:1].id})]}

    def test_rights_by_role(self):
        self.assertFalse(self.waiter._gs_pos_can_pay())
        self.assertTrue(self.cashier._gs_pos_can_pay())
        self.assertTrue(self.manager._gs_pos_can_pay())

    def test_waiter_payment_refused_on_server(self):
        with self.assertRaises(UserError) as err:
            self.Order._gs_check_register(self._paid(self.waiter), None)
        self.assertIn("القبض", str(err.exception))
        self.Order._gs_check_register(self._paid(self.cashier), None)

    def test_waiter_sends_to_kitchen_without_paying(self):
        order, _ = self._sync(self.waiter, [self._line()])
        self.assertEqual(order.state, "draft")

    def test_employee_choice_beats_role(self):
        self.waiter.gs_pos_pay = "yes"
        self.Order._gs_check_register(self._paid(self.waiter), None)
        self.cashier.gs_pos_pay = "no"
        with self.assertRaises(UserError):
            self.Order._gs_check_register(self._paid(self.cashier), None)

    def test_waiter_cash_move_refused(self):
        with self.assertRaises(UserError):
            self.session.try_cash_in_out("in", 5, "test", False, employee_id=self.waiter.id)

    def test_register_knows_who_may_pay(self):
        data = self.session.load_data({"records": {}, "search_params": {}})
        recs = {r["id"]: r for r in data["hr.employee"]["records"]}
        self.assertIs(recs[self.waiter.id]["_gs_can_pay"], False)
        self.assertIs(recs[self.cashier.id]["_gs_can_pay"], True)

    def test_offer_line_is_not_a_price_change(self):
        """An offer's discount line has its own price: it does not need the price right."""
        order = {"uuid": str(uuid.uuid4()), "session_id": self.session.id, "employee_id": self.cashier.id,
                 "table_id": self.config.floor_ids.table_ids[:1].id, "state": "draft",
                 "lines": [Command.create({"product_id": self.mandi.id, "qty": 1, "price_unit": -150.0,
                                           "is_reward_line": True, "uuid": str(uuid.uuid4())})]}
        self.Order._gs_check_register(order, None)
        order["lines"][0][2].pop("is_reward_line")
        with self.assertRaises(UserError):
            self.Order._gs_check_register(order, None)
