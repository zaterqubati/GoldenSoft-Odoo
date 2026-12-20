import json

from odoo import Command
from odoo.exceptions import UserError
from odoo.tests import HttpCase, tagged

PASSWORD = "Sod-Test-2026"


class SodBase(HttpCase):

    @classmethod
    def _user(cls, login, role_xmlid=None, role=None, groups=()):
        env = cls.env
        user = env["res.users"].with_context(no_reset_password=True).create({
            "name": login, "login": login, "password": PASSWORD,
            "group_ids": [Command.set([env.ref(g).id for g in ("base.group_user",) + tuple(groups)])]})
        env["gs.user.role"].create({"user_id": user.id, "role_id": (role or env.ref(role_xmlid)).id})
        return user

    @classmethod
    def _role(cls, code, perms, groups, scope="company"):
        env = cls.env
        return env["gs.role"].create({
            "name": code, "code": code, "default_scope": scope,
            "implied_group_ids": [Command.set([env.ref(g).id for g in groups])],
            "permission_line_ids": [Command.create({"permission_id": env.ref(p if "." in p else f"gs_access.perm_{p}").id})
                                    for p in perms]})

    def _call(self, login, model, method, ids, button=True, password=PASSWORD):
        self.authenticate(login, password)
        kind = "call_button" if button else "call_kw"
        body = {"jsonrpc": "2.0", "method": "call", "params": {"model": model, "method": method, "args": [ids], "kwargs": {}}}
        return self.url_open(f"/web/dataset/{kind}/{model}/{method}", data=json.dumps(body),
                             headers={"Content-Type": "application/json"}).json()


@tagged("post_install", "-at_install")
class TestGsSod(SodBase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        env = cls.env
        cls.company = env.company
        cls.bank = env["account.journal"].search([("type", "in", ("bank", "cash")), ("company_id", "=", cls.company.id)], limit=1)
        cls.general = env["account.journal"].search([("type", "=", "general"), ("company_id", "=", cls.company.id)], limit=1)
        cls.expense = env["account.account"].search([("account_type", "=", "expense")], limit=1)
        cls.income = env["account.account"].search([("account_type", "=", "income")], limit=1)
        cls.partner = env["res.partner"].create({"name": "مورد الاختبار"})
        payments = cls._role("sod_payments", ["account_payment_view", "account_payment_create", "account_payment_update",
                                              "account_payment_approve", "account_move_view"], ["account.group_account_invoice"])
        cls.payer = cls._user("gs_sod_payer", role=payments)
        cls.boss = cls._user("gs_sod_boss", "gs_access.role_company_manager")
        cls.boss2 = cls._user("gs_sod_boss2", "gs_access.role_company_manager")

    def setUp(self):
        super().setUp()
        if not (self.bank and self.general and self.expense and self.income):
            self.skipTest("no chart of accounts in this database")

    def _payment(self, user, kind="outbound", amount=1000):
        return self.env["account.payment"].with_user(user).create({
            "payment_type": kind, "partner_type": "supplier" if kind == "outbound" else "customer",
            "partner_id": self.partner.id, "amount": amount, "journal_id": self.bank.id})

    def _entry(self, user, amount):
        return self.env["account.move"].with_user(user).create({
            "move_type": "entry", "journal_id": self.general.id, "ref": "قيد يدوي",
            "line_ids": [Command.create({"account_id": self.expense.id, "name": "مصروف", "debit": amount, "credit": 0}),
                         Command.create({"account_id": self.income.id, "name": "مقابل", "debit": 0, "credit": amount})]})

    # -------------------------------------------------------------- payment vouchers
    def test_voucher_creator_cannot_approve(self):
        payment = self._payment(self.payer)
        res = self._call("gs_sod_payer", "account.payment", "action_post", payment.ids)
        self.assertIn("error", res)
        self.assertIn("فصل الصلاحيات", res["error"]["data"]["message"])
        self.assertEqual(payment.state, "draft")
        res = self._call("gs_sod_payer", "account.payment", "action_post", payment.ids, button=False)
        self.assertIn("error", res, "the same rule over a direct API call")
        res = self._call("gs_sod_boss", "account.payment", "action_post", payment.ids)
        self.assertNotIn("error", res, res)
        self.assertNotEqual(payment.state, "draft")
        self.assertEqual(payment.gs_approved_by_id, self.boss)
        approval = self.env["gs.approval"].search([("res_model", "=", "account.payment"), ("res_id", "=", payment.id)])
        self.assertEqual((approval.requested_by_id, approval.approved_by_id, approval.step), (self.payer, self.boss, 1))

    def test_receipts_not_restricted(self):
        payment = self._payment(self.payer, "inbound")
        res = self._call("gs_sod_payer", "account.payment", "action_post", payment.ids)
        self.assertNotIn("error", res, res)

    def test_policy_can_be_turned_off(self):
        policy = self.env["gs.sod.policy"].search([("company_id", "=", self.company.id), ("document", "=", "payment_out")])
        policy.active = False
        payment = self._payment(self.payer)
        res = self._call("gs_sod_payer", "account.payment", "action_post", payment.ids)
        self.assertNotIn("error", res, res)

    # -------------------------------------------------------------- manual entries above the amount
    def test_manual_entry_threshold(self):
        policy = self.env["gs.sod.policy"].search([("company_id", "=", self.company.id), ("document", "=", "manual_entry")])
        self.assertEqual(policy.amount_threshold, 500000)
        small = self._entry(self.boss, 1000)
        self.assertNotIn("error", self._call("gs_sod_boss", "account.move", "action_post", small.ids))
        self.assertEqual(small.state, "posted")
        big = self._entry(self.boss, 600000)
        res = self._call("gs_sod_boss", "account.move", "action_post", big.ids)
        self.assertIn("فصل الصلاحيات", res["error"]["data"]["message"])
        self.assertEqual(big.state, "draft")
        self.assertNotIn("error", self._call("gs_sod_boss2", "account.move", "action_post", big.ids))
        self.assertEqual(big.state, "posted")

    def test_approval_log_cannot_be_changed(self):
        payment = self._payment(self.payer)
        self._call("gs_sod_boss", "account.payment", "action_post", payment.ids)
        approval = self.env["gs.approval"].search([("res_id", "=", payment.id), ("res_model", "=", "account.payment")])
        with self.assertRaises(UserError):
            approval.write({"approved_by_id": self.payer.id})
        with self.assertRaises(UserError):
            approval.unlink()

    def test_new_company_gets_policies(self):
        branch = self.env["res.company"].create({"name": "فرع السياسات", "parent_id": self.company.id})
        docs = self.env["gs.sod.policy"].search([("company_id", "=", branch.id)]).mapped("document")
        self.assertEqual(sorted(docs), sorted(["payment_out", "manual_entry", "inventory", "payroll_run", "salary_advance"]))


@tagged("post_install", "-at_install")
class TestGsSodInventory(SodBase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        env = cls.env
        cls.warehouse = env["stock.warehouse"].search([("company_id", "=", env.company.id)], limit=1)
        cls.keeper = cls._user("gs_sod_keeper", "gs_access.role_storekeeper")
        cls.branch_mgr = cls._user("gs_sod_branch", "gs_access.role_branch_manager")
        cls.product = env["product.product"].create({"name": "أرز الاختبار", "type": "consu", "is_storable": True})

    def _count(self, user, qty):
        return self.env["stock.quant"].with_user(user).with_context(inventory_mode=True).create({
            "product_id": self.product.id, "location_id": self.warehouse.lot_stock_id.id, "inventory_quantity": qty})

    def test_count_needs_a_second_person(self):
        if not self.warehouse:
            self.skipTest("no warehouse")
        quant = self._count(self.keeper, 7)
        self.assertEqual(quant.gs_counted_by_id, self.keeper)
        res = self._call("gs_sod_keeper", "stock.quant", "action_apply_inventory", quant.ids)
        self.assertIn("error", res)
        self.assertIn("اعتماد", res["error"]["data"]["message"])
        res = self._call("gs_sod_branch", "stock.quant", "action_apply_inventory", quant.ids)
        self.assertNotIn("error", res, res)
        self.assertEqual(quant.quantity, 7)
        quant.with_user(self.branch_mgr).with_context(inventory_mode=True).write({"inventory_quantity": 9})
        res = self._call("gs_sod_branch", "stock.quant", "action_apply_inventory", quant.ids)
        self.assertIn("فصل الصلاحيات", res["error"]["data"]["message"])
        self.assertEqual(quant.quantity, 7)
