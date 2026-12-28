from datetime import date, datetime, timedelta

from odoo.exceptions import UserError
from odoo.tests import Form, TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsHr(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.company.write({"gs_month_days": 30})
        cls.company.gs_payroll_setup_accounts()
        cls.emp = cls.env["hr.employee"].create({"name": "علي أحمد"})
        cls.emp.version_id.wage = 90000

    def test_employee_number(self):
        other = self.env["hr.employee"].create({"name": "سالم"})
        self.assertTrue(self.emp.gs_code and other.gs_code)
        self.assertNotEqual(self.emp.gs_code, other.gs_code)
        self.assertEqual(self.emp.gs_status, "active")

    def test_four_part_name(self):
        with Form(self.env["hr.employee"]) as f:
            f.gs_name_first = "محمد"
            f.gs_name_second = "علي"
            f.gs_name_third = "صالح"
            f.gs_name_family = "اليافعي"
            emp = f.save()
        self.assertEqual(emp.name, "محمد علي صالح اليافعي")

    def test_documents_alert(self):
        Doc = self.env["gs.hr.document"]
        today = date.today()
        expired = Doc.create({"employee_id": self.emp.id, "doc_type": "passport", "date_expiry": today - timedelta(days=1)})
        soon = Doc.create({"employee_id": self.emp.id, "doc_type": "health", "date_expiry": today + timedelta(days=10)})
        ok = Doc.create({"employee_id": self.emp.id, "doc_type": "id", "date_expiry": today + timedelta(days=200)})
        self.assertEqual((expired.alert, soon.alert, ok.alert), ("expired", "soon", "ok"))
        found = Doc.search([("employee_id", "=", self.emp.id), ("alert", "in", ["expired", "soon"])])
        self.assertEqual(found, expired | soon)
        self.assertEqual(self.emp.gs_documents_alert, 2)
        self.env["hr.employee"]._gs_documents_reminder()
        self.assertTrue(soon.reminded and expired.reminded and not ok.reminded)

    def test_permission(self):
        p = self.env["gs.hr.permission"].create({"employee_id": self.emp.id, "hour_from": 10, "hour_to": 11.5})
        self.assertEqual(p.hours, 1.5)
        self.assertTrue(p.name and p.name != "جديد")
        p.action_submit()
        p.action_approve()
        self.assertEqual(p.state, "approved")
        with self.assertRaises(UserError):
            self.env["gs.hr.permission"].create({"employee_id": self.emp.id, "hour_from": 12, "hour_to": 11})

    def test_custody_lost_becomes_penalty(self):
        c = self.env["gs.hr.custody"].create({"employee_id": self.emp.id, "name": "جوال المطبخ", "value": 25000})
        self.assertEqual(self.emp.gs_custody_open, 1)
        c.action_lost()
        self.assertEqual(c.state, "lost")
        self.assertEqual(c.violation_id.amount, 25000)
        self.assertEqual(c.violation_id.state, "draft", "the penalty waits for approval")
        self.assertEqual(self.emp.gs_custody_open, 0)

    def test_penalty_days_and_payroll(self):
        vtype = self.env.ref("gs_hr.violation_type_absent")
        vio = self.env["gs.hr.violation"].create({"employee_id": self.emp.id, "type_id": vtype.id, "date": date(2097, 1, 10)})
        self.assertEqual(vio.penalty_kind, "days")
        self.assertAlmostEqual(vio.amount, 3000, msg="one day of a 90,000 wage over 30 days")
        draft = self.env["gs.hr.violation"].create({"employee_id": self.emp.id, "penalty_kind": "amount",
                                                    "penalty_value": 500, "date": date(2097, 1, 11)})
        vio.action_approve()
        slip = self.env["gs.payslip"].create({"employee_id": self.emp.id, "date_from": date(2097, 1, 1), "date_to": date(2097, 1, 31)})
        self.assertAlmostEqual(slip.penalty, 3000, msg="only approved penalties go into the payroll")
        slip.action_confirm()
        slip.action_post()
        self.assertEqual(vio.state, "applied")
        self.assertEqual(vio.payslip_id, slip)
        self.assertEqual(draft.state, "draft")
        with self.assertRaises(UserError):
            vio.unlink()

    def test_unpaid_leave_in_payroll(self):
        unpaid = self.env.ref("gs_hr.leave_gs_unpaid")
        self.assertTrue(unpaid.unpaid)
        Leave = self.env["hr.leave"].with_context(leave_skip_state_check=True, mail_create_nolog=True)
        type_field = "work_entry_type_id" if "work_entry_type_id" in Leave._fields else "holiday_status_id"
        leave = Leave.create({"employee_id": self.emp.id, type_field: unpaid.id,
                              "request_date_from": date(2097, 2, 2), "request_date_to": date(2097, 2, 3)})
        leave.sudo().write({"state": "validate"})
        slip = self.env["gs.payslip"].create({"employee_id": self.emp.id, "date_from": date(2097, 2, 1), "date_to": date(2097, 2, 28)})
        self.assertGreater(slip.absence_days, 0, "unpaid time off is deducted")
        self.assertLessEqual(slip.absence_days, 2)

    def test_yemeni_leave_types(self):
        names = self.env["hr.work.entry.type"].search([("code", "like", "GS_")]).mapped("name")
        for n in ["إجازة سنوية", "إجازة مرضية", "إجازة بدون راتب", "إجازة أمومة"]:
            self.assertIn(n, names)

    def test_role_rights(self):
        approve = self.env.ref("gs_hr.perm_gs_hr_violation_approve")
        self.assertIn(approve, self.env.ref("gs_access.role_hr_manager").permission_line_ids.permission_id)
        self.assertNotIn(approve, self.env.ref("gs_access.role_hr_officer").permission_line_ids.permission_id)
        self.env["gs.role"]._gs_hr_rights()
        lines = self.env.ref("gs_access.role_hr_manager").permission_line_ids.filtered(lambda l: l.permission_id == approve)
        self.assertEqual(len(lines), 1)
