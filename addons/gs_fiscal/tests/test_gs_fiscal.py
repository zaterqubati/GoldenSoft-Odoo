from datetime import date

from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsFiscal(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.year = cls.env["gs.fiscal.year"].create({
            "name": "GS-2031", "company_id": cls.company.id, "date_from": date(2031, 1, 1), "date_to": date(2031, 12, 31)})
        cls.journal = cls.env["account.journal"].search(
            [("type", "=", "general"), ("company_id", "=", cls.company.id)], limit=1)
        accounts = cls.env["account.account"].search([("company_ids", "in", cls.company.id), ("gs_allow_posting", "=", True),
                                                       ("account_type", "in", ("expense", "asset_current"))], limit=2)
        cls.acc_a, cls.acc_b = accounts[0], accounts[1]

    def _entry(self, day):
        return self.env["account.move"].create({
            "move_type": "entry", "journal_id": self.journal.id, "date": day,
            "line_ids": [(0, 0, {"account_id": self.acc_a.id, "debit": 100, "name": "مدين"}),
                         (0, 0, {"account_id": self.acc_b.id, "credit": 100, "name": "دائن"})]})

    def test_periods_generated(self):
        self.year.action_generate_periods()
        self.assertEqual(len(self.year.period_ids), 12)
        feb = self.year.period_ids.sorted("date_from")[1]
        self.assertEqual((feb.date_from, feb.date_to), (date(2031, 2, 1), date(2031, 2, 28)))
        self.assertIn("فبراير", feb.name)
        self.year.action_generate_periods()
        self.assertEqual(len(self.year.period_ids), 12, "generating twice adds nothing")

    def test_overlapping_year_refused(self):
        with self.assertRaises(ValidationError):
            self.env["gs.fiscal.year"].create({"name": "GS-2031b", "company_id": self.company.id,
                                               "date_from": date(2031, 6, 1), "date_to": date(2032, 5, 31)})

    def test_draft_year_does_not_block(self):
        move = self._entry(date(2031, 3, 10))
        move.action_post()
        self.assertEqual(move.state, "posted")

    def test_closed_period_blocks_posting_and_reset(self):
        self.year.action_open()
        march = self.year.period_ids.filtered(lambda p: p.date_from == date(2031, 3, 1))
        posted = self._entry(date(2031, 3, 5))
        posted.action_post()
        self.assertEqual(posted.gs_fiscal_period_id, march)
        self.assertEqual(posted.gs_fiscal_year_id, self.year)
        march.action_close()
        self.assertEqual(march.state, "closed")
        self.assertEqual(march.closed_by_id, self.env.user)
        with self.assertRaises(UserError):
            self._entry(date(2031, 3, 20)).action_post()
        with self.assertRaises(UserError):
            posted.button_draft()
        april = self._entry(date(2031, 4, 2))
        april.action_post()
        self.assertEqual(april.state, "posted")
        march.action_reopen()
        self._entry(date(2031, 3, 21)).action_post()

    def test_draft_entry_blocks_closing(self):
        self.year.action_open()
        self._entry(date(2031, 5, 9))
        may = self.year.period_ids.filtered(lambda p: p.date_from == date(2031, 5, 1))
        with self.assertRaises(UserError) as err:
            may.action_close()
        self.assertIn("مسودة", str(err.exception))

    def test_year_closes_after_its_periods(self):
        self.year.action_open()
        with self.assertRaises(UserError):
            self.year.action_close()
        self.year.period_ids.action_close()
        self.year.action_close()
        self.assertEqual(self.year.state, "closed")
        with self.assertRaises(UserError):
            self._entry(date(2031, 8, 1)).action_post()
        with self.assertRaises(UserError):
            self.year.unlink()

    def test_branch_follows_parent_company_year(self):
        self.year.action_open()
        branch = self.env["res.company"].create({"name": "فرع اختبار الفترات", "parent_id": self.company.id})
        period = self.env["gs.fiscal.year"]._gs_period_for(branch, date(2031, 7, 15))
        self.assertEqual(period.year_id, self.year)

    def test_only_manager_closes(self):
        self.year.action_open()
        user = self.env["res.users"].create({
            "name": "محاسب فترات", "login": "gs_fiscal_acc", "company_id": self.company.id,
            "company_ids": [(6, 0, self.company.ids)],
            "group_ids": [(6, 0, [self.env.ref("base.group_user").id, self.env.ref("account.group_account_readonly").id])]})
        period = self.year.period_ids[:1]
        with self.assertRaises(Exception):
            period.with_user(user).action_close()
        self.assertEqual(period.state, "open")
