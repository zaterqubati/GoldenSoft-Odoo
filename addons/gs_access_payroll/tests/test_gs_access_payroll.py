from odoo.exceptions import UserError
from odoo.tests import tagged

from odoo.addons.gs_access.tests.test_gs_access_sod import SodBase


@tagged("post_install", "-at_install")
class TestGsPayrollSod(SodBase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        env = cls.env
        cls.officer = cls._user("gs_pay_officer", "gs_access.role_hr_officer")
        cls.hr_boss = cls._user("gs_pay_hrmanager", "gs_access.role_hr_manager")
        cls.boss = cls._user("gs_pay_boss", "gs_access.role_company_manager")
        cls.employee = env["hr.employee"].create({"name": "موظف السلفة", "company_id": env.company.id})
        cls.cash = env["account.journal"].search([("type", "=", "cash"), ("company_id", "=", env.company.id)], limit=1)

    def test_roles_got_payroll_permissions(self):
        officer = self.env.ref("gs_access.role_hr_officer")
        self.assertTrue(officer._gs_has_permission("gs.payslip.run.create"))
        self.assertFalse(officer._gs_has_permission("gs.payslip.run.approve"))
        self.assertTrue(self.env.ref("gs_access.role_hr_manager")._gs_has_permission("gs.payslip.run.approve"))

    def test_payroll_run_needs_two_other_approvers(self):
        run = self.env["gs.payslip.run"].with_user(self.officer).create({"name": "رواتب الاختبار"})
        res = self._call("gs_pay_officer", "gs.payslip.run", "action_confirm", run.ids)
        self.assertIn("error", res, "the preparer has no approval permission")
        res = self._call("gs_pay_hrmanager", "gs.payslip.run", "action_confirm", run.ids)
        self.assertNotIn("error", res, res)
        self.assertEqual(run.state, "draft", "first approval only")
        res = self._call("gs_pay_hrmanager", "gs.payslip.run", "action_confirm", run.ids)
        self.assertIn("سبق أن اعتمدت", res["error"]["data"]["message"])
        res = self._call("gs_pay_boss", "gs.payslip.run", "action_confirm", run.ids)
        self.assertNotIn("error", res, res)
        self.assertEqual(run.state, "confirmed")
        self.assertEqual(len(run.sudo().gs_approval_ids), 2, "the officer may not read approvals given by others")
        self.assertEqual(len(run.gs_approval_ids), 0)
        with self.assertRaises(UserError):
            run.unlink()

    def test_preparer_cannot_approve_own_run(self):
        run = self.env["gs.payslip.run"].with_user(self.hr_boss).create({"name": "مسير المدير"})
        res = self._call("gs_pay_hrmanager", "gs.payslip.run", "action_confirm", run.ids)
        self.assertIn("فصل الصلاحيات", res["error"]["data"]["message"])

    def test_advance_paid_by_someone_else(self):
        if not self.cash:
            self.skipTest("no cash journal")
        own = self.env["gs.salary.advance"].with_user(self.hr_boss).create(
            {"employee_id": self.employee.id, "amount": 20000, "payment_journal_id": self.cash.id})
        res = self._call("gs_pay_hrmanager", "gs.salary.advance", "action_pay", own.ids)
        self.assertIn("فصل الصلاحيات", res["error"]["data"]["message"])
        adv = self.env["gs.salary.advance"].with_user(self.officer).create(
            {"employee_id": self.employee.id, "amount": 20000, "payment_journal_id": self.cash.id})
        res = self._call("gs_pay_hrmanager", "gs.salary.advance", "action_pay", adv.ids)
        self.assertNotIn("error", res, res)
        self.assertEqual(adv.state, "paid")
        with self.assertRaises(UserError):
            adv.unlink()
