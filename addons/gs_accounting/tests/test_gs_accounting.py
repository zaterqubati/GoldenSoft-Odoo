# Copyright Golden Soft. Proprietary module.
from datetime import date

from odoo import Command
from odoo.tests import TransactionCase, tagged

DAY = date(2099, 3, 15)   # far from any other data in the database


@tagged("post_install", "-at_install", "gs")
class TestGsAccounting(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        Account = cls.env["account.account"]

        def acc(t):
            return Account.search([*Account._check_company_domain(cls.company), ("account_type", "=", t)], limit=1)

        cls.cash = acc("asset_cash")
        cls.income = acc("income")
        cls.expense = acc("expense")
        cls.cost = acc("expense_direct_cost")
        cls.equity = acc("equity")
        cls.journal = cls.env["account.journal"].search(
            [*cls.env["account.journal"]._check_company_domain(cls.company), ("type", "=", "general")], limit=1)
        # sales 1000, cost of food 300, rent 200, owner capital 5000
        for debit, credit, amount in ((cls.cash, cls.income, 1000), (cls.cost, cls.cash, 300),
                                      (cls.expense, cls.cash, 200), (cls.cash, cls.equity, 5000)):
            cls.env["account.move"].create({
                "move_type": "entry", "journal_id": cls.journal.id, "date": DAY,
                "line_ids": [Command.create({"account_id": debit.id, "debit": amount, "credit": 0}),
                             Command.create({"account_id": credit.id, "debit": 0, "credit": amount})],
            }).action_post()
        # a draft entry that must be ignored by default
        cls.env["account.move"].create({
            "move_type": "entry", "journal_id": cls.journal.id, "date": DAY,
            "line_ids": [Command.create({"account_id": cls.cash.id, "debit": 99, "credit": 0}),
                         Command.create({"account_id": cls.income.id, "debit": 0, "credit": 99})],
        })

    def _report(self, rtype, **kw):
        rep = self.env["gs.account.report"].create({
            "report_type": rtype, "date_from": date(2099, 1, 1), "date_to": date(2099, 12, 31), **kw})
        action = rep.action_compute()
        self.assertEqual(action["res_model"], "gs.account.report.line")
        return rep

    def _total(self, rep, name):
        return rep.line_ids.filtered(lambda l: l.name == name).amount

    def test_profit_and_loss(self):
        rep = self._report("pl")
        self.assertAlmostEqual(self._total(rep, "إجمالي الإيرادات"), 1000)
        self.assertAlmostEqual(self._total(rep, "مجمل الربح"), 700)
        self.assertAlmostEqual(self._total(rep, "صافي الربح (الخسارة)"), 500)

    def test_draft_entries_optional(self):
        rep = self._report("pl", posted_only=False)
        self.assertAlmostEqual(self._total(rep, "إجمالي الإيرادات"), 1099)

    def test_trial_balance_balances(self):
        rep = self._report("trial", date_from=date(2099, 3, 1), date_to=date(2099, 3, 31))
        total = rep.line_ids.filtered(lambda l: l.line_type == "total")
        self.assertAlmostEqual(total.debit, total.credit)
        self.assertGreaterEqual(total.debit, 6500)
        cash = rep.line_ids.filtered(lambda l: l.account_id == self.cash)
        self.assertAlmostEqual(cash.closing - cash.opening, 1000 - 300 - 200 + 5000)

    def test_balance_sheet_balances(self):
        rep = self._report("bs")
        assets = self._total(rep, "مجموع الأصول")
        other = self._total(rep, "مجموع الالتزامات وحقوق الملكية")
        self.assertAlmostEqual(assets, other)

    def test_ledger_and_pdf(self):
        rep = self._report("trial", date_from=date(2099, 3, 1), date_to=date(2099, 3, 31))
        line = rep.line_ids.filtered(lambda l: l.account_id == self.income)
        action = line.action_open_ledger()
        items = self.env["account.move.line"].search(action["domain"])
        self.assertEqual(set(items.mapped("balance")), {-1000.0})
        html, _ = self.env["ir.actions.report"]._render_qweb_html("gs_accounting.report_gs_account", rep.ids)
        self.assertIn("ميزان المراجعة", html.decode())

    def test_menu_visible_to_admin(self):
        admin = self.env.ref("base.user_admin")
        self.assertTrue(admin.has_group("account.group_account_user"))
