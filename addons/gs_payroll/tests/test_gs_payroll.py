# Copyright Golden Soft. Proprietary module.
from datetime import date

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsPayroll(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company.write({"gs_tax_exempt": 10000, "gs_tax_band1": 20000, "gs_tax_rate1": 10, "gs_tax_rate2": 15,
                           "gs_si_employee_rate": 6, "gs_si_employer_rate": 9, "gs_month_days": 30,
                           "gs_day_hours": 8, "gs_overtime_factor": 1.5})
        cls.company.gs_payroll_setup_accounts()
        cls.emp = cls.env["hr.employee"].create({"name": "موظف الاختبار", "gs_allowance_housing": 20000})
        cls.emp.version_id.wage = 100000
        Journal = cls.env["account.journal"]
        cls.cash = Journal.search([*Journal._check_company_domain(cls.company), ("type", "=", "cash")], limit=1)

    def test_salary_tax_brackets(self):
        tax = self.company.gs_salary_tax
        self.assertEqual(tax(9000), 0)
        self.assertEqual(tax(10000), 0)
        self.assertEqual(tax(15000), 500)          # 10% of 5,000
        self.assertEqual(tax(20000), 1000)         # 10% of 10,000
        self.assertEqual(tax(100000), 13000)       # 1,000 + 15% of 80,000

    def _slip(self, **kw):
        return self.env["gs.payslip"].create({"employee_id": self.emp.id, "date_from": date(2097, 1, 1),
                                              "date_to": date(2097, 1, 31), **kw})

    def test_payslip_amounts_and_entry(self):
        adv = self.env["gs.salary.advance"].create({"employee_id": self.emp.id, "amount": 30000, "installments": 3,
                                                    "payment_journal_id": self.cash.id, "date": date(2096, 12, 20)})
        adv.action_pay()
        self.assertEqual(adv.state, "paid")
        slip = self._slip(overtime_hours=10)
        self.assertEqual((slip.basic, slip.allowances), (100000, 20000))
        self.assertAlmostEqual(slip.overtime_amount, 6250, places=2)        # 100000/30/8 * 10 * 1.5
        self.assertAlmostEqual(slip.gross, 126250, places=2)
        self.assertAlmostEqual(slip.si_base, 120000, places=2)              # no overtime in the base
        self.assertAlmostEqual(slip.si_employee, 7200, places=2)
        self.assertAlmostEqual(slip.si_employer, 10800, places=2)
        self.assertAlmostEqual(slip.taxable, 119050, places=2)
        self.assertAlmostEqual(slip.tax, 1000 + (119050 - 20000) * 0.15, places=2)
        self.assertAlmostEqual(slip.advance_deduction, 10000, places=2)
        self.assertAlmostEqual(slip.net, 126250 - 7200 - 15857.5 - 10000, places=2)
        slip.action_confirm()
        slip.action_post()
        move = slip.move_id
        self.assertEqual(move.state, "posted")
        self.assertAlmostEqual(sum(move.line_ids.mapped("debit")), sum(move.line_ids.mapped("credit")))
        self.assertAlmostEqual(sum(move.line_ids.mapped("debit")), 126250 + 10800, places=2)
        self.assertAlmostEqual(adv.remaining, 20000, places=2)

    def test_absence_and_exemptions(self):
        self.emp.write({"gs_si_enrolled": False, "gs_tax_exempt": True})
        slip = self._slip(absence_days=3)
        self.assertAlmostEqual(slip.absence_deduction, 12000, places=2)     # (100000+20000)/30*3
        self.assertAlmostEqual(slip.gross, 108000, places=2)
        self.assertEqual((slip.si_employee, slip.tax), (0, 0))
        self.assertAlmostEqual(slip.net, 108000, places=2)

    def test_run_generate_post_and_pay(self):
        run = self.env["gs.payslip.run"].create({"name": "رواتب يناير", "date_from": date(2097, 2, 1),
                                                 "date_to": date(2097, 2, 28), "payment_journal_id": self.cash.id})
        run.action_generate()
        slip = run.slip_ids.filtered(lambda s: s.employee_id == self.emp)
        self.assertTrue(slip)
        run.action_confirm()
        run.action_post()
        self.assertTrue(all(run.slip_ids.mapped("move_id")))
        run.action_pay()
        self.assertEqual(run.state, "paid")
        pay = run.payment_move_id
        self.assertAlmostEqual(sum(pay.line_ids.mapped("credit")), run.total_net, places=2)
        html, _ = self.env["ir.actions.report"]._render_qweb_html("gs_payroll.report_payslip", slip.ids)
        self.assertIn("صافي الراتب", html.decode())
