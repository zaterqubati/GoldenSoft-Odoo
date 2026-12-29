from datetime import date

from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install", "gs")
class TestGsHrPhase2(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company.write({"gs_month_days": 30})
        cls.company.gs_payroll_setup_accounts()
        cls.emp = cls.env["hr.employee"].create({
            "name": "خالد سعيد", "gs_hire_date": date(2090, 1, 1), "gs_si_enrolled": False,
            "gs_allowance_housing": 30000})
        cls.emp.version_id.wage = 90000   # full wage 120,000 a month, 4,000 a day

    def _settle(self, **vals):
        return self.env["gs.hr.settlement"].create(dict({"employee_id": self.emp.id, "last_day": date(2094, 12, 31),
                                                          "reason": "contract_end"}, **vals))

    def test_gratuity_per_year(self):
        s = self._settle()
        self.assertEqual(s.monthly_wage, 120000)
        self.assertEqual(s.daily_wage, 4000)
        self.assertAlmostEqual(s.service_years, 5, places=2)
        self.assertEqual(s.service_text, "5 سنة و0 شهر و0 يوم")
        self.assertAlmostEqual(s.gratuity, 600000, delta=1, msg="one month's wage for each year (Art. 120)")
        self.assertTrue(s.name.startswith("مخالصة/"))

    def test_part_of_a_year_and_basic(self):
        s = self._settle(last_day=date(2091, 6, 30), wage_base="basic")
        self.assertEqual(s.monthly_wage, 90000)
        self.assertAlmostEqual(s.service_years, 1.5, places=2)
        self.assertAlmostEqual(s.gratuity, 135000, delta=1)

    def test_insured_gets_it_from_insurance(self):
        self.emp.gs_si_enrolled = True
        s = self._settle()
        self.assertTrue(s.insured)
        self.assertEqual(s.gratuity, 0.0)
        s.grant_gratuity = True
        self.assertGreater(s.gratuity, 0.0)

    def test_notice(self):
        s = self._settle(reason="termination", notice_given=False)
        self.assertEqual(s.notice_pay, 120000, msg="30 days' wage instead of notice (Art. 38)")
        r = self._settle(reason="resignation", notice_given=False)
        self.assertEqual(r.notice_deduction, 120000)
        self.assertEqual(r.notice_pay, 0.0)
        ok = self._settle(reason="termination", notice_given=True)
        self.assertEqual(ok.notice_pay, 0.0)

    def test_arbitrary_compensation_limit(self):
        s = self._settle(reason="arbitrary", notice_given=False, compensation=720000)
        self.assertEqual(s.compensation, 720000)
        with self.assertRaises(ValidationError):
            s.compensation = 720001
        with self.assertRaises(ValidationError):
            self._settle(compensation=1000)

    def test_deductions_and_posting(self):
        self.env["gs.hr.custody"].create({"employee_id": self.emp.id, "name": "جوال", "value": 15000})
        vio = self.env["gs.hr.violation"].create({"employee_id": self.emp.id, "penalty_kind": "amount", "penalty_value": 5000})
        vio.action_approve()
        cash = self.env["account.journal"].search([("type", "=", "cash"), ("company_id", "=", self.company.id)], limit=1)
        s = self._settle(salary_days=10)
        self.assertEqual(s.custody_due, 15000)
        self.assertEqual(s.penalty_due, 5000)
        self.assertEqual(s.salary_pay, 40000)
        self.assertAlmostEqual(s.net, s.total_due - 20000, places=2)
        with self.assertRaises(UserError):
            s.action_post()
        s.action_approve()
        self.assertEqual(self.emp.gs_status, "left")
        s.action_post()
        self.assertEqual(s.state, "posted")
        self.assertEqual(s.move_id.state, "posted")
        self.assertAlmostEqual(sum(s.move_id.line_ids.mapped("debit")), s.total_due, places=2)
        self.assertEqual(vio.state, "applied")
        s.payment_journal_id = cash
        s.action_pay()
        self.assertEqual(s.state, "paid")
        with self.assertRaises(UserError):
            s.unlink()
        pdf, _kind = self.env["ir.actions.report"]._render_qweb_html("gs_hr.action_report_settlement", s.ids)
        self.assertIn("مخالصة نهائية".encode(), pdf)

    def test_training(self):
        other = self.env["hr.employee"].create({"name": "سالم"})
        t = self.env["gs.hr.training"].create({"name": "سلامة الغذاء", "date_from": date(2095, 1, 1), "date_to": date(2095, 1, 3),
                                               "line_ids": [(0, 0, {"employee_id": self.emp.id}), (0, 0, {"employee_id": other.id})]})
        self.assertEqual(t.trainee_count, 2)
        t.action_start()
        with self.assertRaises(UserError):
            t.action_done()
        t.line_ids[0].result = "pass"
        t.line_ids[1].result = "fail"
        t.action_done()
        self.assertEqual((t.state, t.passed_count), ("done", 1))
        self.assertIn(t, self.emp.gs_training_line_ids.training_id)
        with self.assertRaises(Exception), mute_logger("odoo.sql_db"):
            with self.env.cr.savepoint():
                self.env["gs.hr.training.line"].create({"training_id": t.id, "employee_id": self.emp.id})

    def test_appraisal(self):
        a = self.env["gs.hr.appraisal"].create({"employee_id": self.emp.id})
        self.assertEqual(len(a.line_ids), 6, "the six ready criteria")
        self.assertEqual(sum(a.line_ids.mapped("weight")), 100)
        for line in a.line_ids:
            line.score = 90
        self.assertEqual((a.total, a.grade), (90.0, "ممتاز"))
        a.line_ids[0].score = 40   # weight 20: 90 - 10 = 80
        self.assertEqual((a.total, a.grade), (80.0, "جيد جداً"))
        with self.assertRaises(ValidationError):
            a.line_ids[0].score = 120
        a.action_approve()
        self.assertEqual(a.state, "done")

    def test_rights(self):
        approve = self.env.ref("gs_hr.perm_gs_hr_settlement_approve")
        self.assertIn(approve, self.env.ref("gs_access.role_hr_manager").permission_line_ids.permission_id)
        self.assertNotIn(approve, self.env.ref("gs_access.role_hr_officer").permission_line_ids.permission_id)
