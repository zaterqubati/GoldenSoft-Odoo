import json

from odoo import Command
from odoo.tests import HttpCase, tagged

PASSWORD = "Ops-Test-2026"


@tagged("post_install", "-at_install")
class TestGsOperations(HttpCase):
    """Approve, cancel, print, export are checked on the server when a person asks for them."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        env = cls.env
        cls.company = env.company
        cls.sale_journal = env["account.journal"].search([("type", "=", "sale"), ("company_id", "=", cls.company.id)], limit=1)
        cls.bank_journal = env["account.journal"].search([("type", "in", ("bank", "cash")), ("company_id", "=", cls.company.id)], limit=1)
        cls.income = env["account.account"].search([("account_type", "=", "income")], limit=1)
        cls.partner = env["res.partner"].create({"name": "عميل الاختبار"})
        Users = env["res.users"].with_context(no_reset_password=True)

        def user(login, *groups):
            return Users.create({"name": login, "login": login, "password": PASSWORD,
                                 "group_ids": [Command.set([env.ref(g).id for g in ("base.group_user",) + groups])]})
        cls.accountant = user("gs_ops_accountant")
        cls.boss = user("gs_ops_boss")
        cls.payer = user("gs_ops_payer")
        cls.viewer = user("gs_ops_viewer")
        cls.legacy = user("gs_ops_legacy", "account.group_account_manager")     # no Golden Soft role
        Assign = env["gs.user.role"]
        Assign.create({"user_id": cls.accountant.id, "role_id": env.ref("gs_access.role_accountant").id})
        Assign.create({"user_id": cls.boss.id, "role_id": env.ref("gs_access.role_company_manager").id})

        def role(code, perms, groups):
            return env["gs.role"].create({
                "name": code, "code": code, "default_scope": "company",
                "implied_group_ids": [Command.set([env.ref(g).id for g in groups])],
                "permission_line_ids": [Command.create({"permission_id": env.ref(f"gs_access.perm_{p}").id}) for p in perms]})
        cashier_payments = role("ops_payments", ["account_payment_view", "account_payment_create", "account_payment_update",
                                                 "account_payment_approve", "account_move_view"], ["account.group_account_invoice"])
        read_only = role("ops_read_only", ["account_move_view", "account_account_view"], ["account.group_account_readonly"])
        Assign.create({"user_id": cls.payer.id, "role_id": cashier_payments.id})
        Assign.create({"user_id": cls.viewer.id, "role_id": read_only.id})

    def setUp(self):
        super().setUp()
        if not (self.sale_journal and self.income):
            self.skipTest("no chart of accounts in this database")

    def _invoice(self):
        return self.env["account.move"].create({
            "move_type": "out_invoice", "partner_id": self.partner.id, "journal_id": self.sale_journal.id,
            "invoice_line_ids": [Command.create({"name": "خدمة", "quantity": 1, "price_unit": 100,
                                                 "account_id": self.income.id, "tax_ids": [Command.clear()]})]})

    def _call(self, login, model, method, args, kwargs=None, button=False):
        self.authenticate(login, PASSWORD)
        kind = "call_button" if button else "call_kw"
        body = {"jsonrpc": "2.0", "method": "call",
                "params": {"model": model, "method": method, "args": args, "kwargs": kwargs or {}}}
        return self.url_open(f"/web/dataset/{kind}/{model}/{method}", data=json.dumps(body),
                             headers={"Content-Type": "application/json"}).json()

    # -------------------------------------------------------------- approve
    def test_accountant_cannot_post_and_is_told_why(self):
        move = self._invoice()
        res = self._call("gs_ops_accountant", "account.move", "action_post", [move.ids], button=True)
        self.assertIn("error", res)
        message = res["error"]["data"]["message"]
        self.assertIn("ليست لديك صلاحية", message)
        self.assertIn("القيود والفواتير: اعتماد", message)
        self.assertIn("مدير الشركة", message)
        self.assertEqual(move.state, "draft")

    def test_company_manager_posts(self):
        move = self._invoice()
        res = self._call("gs_ops_boss", "account.move", "action_post", [move.ids], button=True)
        self.assertNotIn("error", res, res)
        self.assertEqual(move.state, "posted")

    def test_inner_steps_not_checked_twice(self):
        """Posting a payment posts its journal entry inside: only the payment approval is asked for."""
        if not self.bank_journal:
            self.skipTest("no bank journal")
        payment = self.env["account.payment"].create({
            "payment_type": "inbound", "partner_type": "customer", "partner_id": self.partner.id,
            "amount": 50, "journal_id": self.bank_journal.id})
        res = self._call("gs_ops_payer", "account.payment", "action_post", [payment.ids], button=True)
        self.assertNotIn("error", res, res)
        self.assertEqual(payment.state, "in_process" if "in_process" in dict(payment._fields["state"].selection) else payment.state)
        self.assertTrue(payment.move_id.state == "posted")

    def test_cancel_needs_permission(self):
        move = self._invoice()
        move.action_post()
        res = self._call("gs_ops_accountant", "account.move", "button_cancel", [move.ids], button=True)
        self.assertIn("error", res)
        self.assertEqual(move.state, "posted")
        res = self._call("gs_ops_accountant", "account.move", "button_draft", [move.ids], button=True)
        self.assertIn("error", res)
        self.assertIn("إعادة فتح", res["error"]["data"]["message"])

    def test_user_without_roles_unchanged(self):
        move = self._invoice()
        res = self._call("gs_ops_legacy", "account.move", "action_post", [move.ids], button=True)
        self.assertNotIn("error", res, res)
        self.assertEqual(move.state, "posted")

    # -------------------------------------------------------------- export
    def test_export(self):
        accounts = self.env["account.account"].search([], limit=2)
        res = self._call("gs_ops_accountant", "account.account", "export_data", [accounts.ids, ["name"]])
        self.assertNotIn("error", res, res)
        res = self._call("gs_ops_viewer", "account.account", "export_data", [accounts.ids, ["name"]])
        self.assertIn("error", res)
        self.assertIn("تصدير", res["error"]["data"]["message"])

    # -------------------------------------------------------------- print
    def test_print(self):
        move = self._invoice()
        move.action_post()
        url = f"/report/pdf/account.report_invoice_with_payments/{move.id}"
        self.authenticate("gs_ops_viewer", PASSWORD)
        res = self.url_open(url)
        self.assertFalse(res.status_code == 200 and res.headers.get("Content-Type", "").startswith("application/pdf"))
        self.authenticate("gs_ops_accountant", PASSWORD)
        res = self.url_open(url, timeout=120)
        self.assertEqual(res.status_code, 200)
        self.assertTrue(res.headers.get("Content-Type", "").startswith("application/pdf"))

    def test_server_side_call_not_blocked(self):
        """Odoo's own code (cron, other modules, tests) is not refused by the person-level checks."""
        move = self._invoice()
        move.with_user(self.accountant).sudo(False).action_post()
        self.assertEqual(move.state, "posted")
