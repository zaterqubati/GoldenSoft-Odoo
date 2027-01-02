from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsFoundation(TransactionCase):

    def test_company_codes(self):
        self.assertTrue(self.env.company.gs_code, "existing companies get a code at update")
        branch = self.env["res.company"].create({"name": "فرع الرموز", "parent_id": self.env.company.id})
        self.assertRegex(branch.gs_code, r"^C\d{3}$")
        self.assertTrue(branch.gs_is_branch)
        other = self.env["res.company"].create({"name": "فرع آخر", "parent_id": self.env.company.id})
        self.assertNotEqual(other.gs_code, branch.gs_code)
        with self.assertRaises(ValidationError):
            other.gs_code = branch.gs_code
        with self.assertRaises(ValidationError):
            branch.gs_code = "رمز عربي"

    def test_branches_screen(self):
        action = self.env.ref("gs_accounting.action_gs_branches")
        self.assertIn("parent_id", action.domain)
        arch = self.env["res.company"].get_views([(self.env.ref("gs_accounting.gs_view_branch_form").id, "form")])["views"]["form"]["arch"]
        for f in ("gs_code", "gs_name_en", "gs_state", "gs_branch_manager_id", "parent_id"):
            self.assertIn(f'name="{f}"', arch)

    def _accounts(self):
        return self.env["account.account"].search([("company_ids", "in", self.env.company.id),
                                                    ("account_type", "in", ("expense", "asset_current"))], limit=2)

    def _entry(self, debit_acc, credit_acc):
        journal = self.env["account.journal"].search([("type", "=", "general"), ("company_id", "=", self.env.company.id)], limit=1)
        return self.env["account.move"].create({
            "move_type": "entry", "journal_id": journal.id,
            "line_ids": [(0, 0, {"account_id": debit_acc.id, "debit": 50, "name": "م"}),
                         (0, 0, {"account_id": credit_acc.id, "credit": 50, "name": "د"})]})

    def test_suspended_branch_refuses_posting(self):
        a, b = self._accounts()
        move = self._entry(a, b)
        self.env.company.gs_state = "suspended"
        with self.assertRaises(UserError):
            move.action_post()
        self.env.company.gs_state = "active"
        move.action_post()
        self.assertEqual(move.state, "posted")

    def test_chart_tree(self):
        a, b = self._accounts()
        head = self.env["account.account"].create({"name": "مصروفات تشغيلية", "code": "GS9000", "account_type": "expense",
                                                  "gs_allow_posting": False})
        child = self.env["account.account"].create({"name": "كهرباء", "code": "GS9001", "account_type": "expense",
                                                   "parent_id": head.id})
        self.assertEqual(head.gs_level, 1)
        self.assertEqual(child.gs_level, 2)
        self.assertEqual(child.gs_nature, "debit")
        self.assertIn(child, head.gs_child_ids)
        income = self.env["account.account"].create({"name": "إيراد", "code": "GS9100", "account_type": "income"})
        self.assertEqual(income.gs_nature, "credit")
        with self.assertRaises(UserError):
            self._entry(head, b).action_post()
        moved = self._entry(child, b)
        moved.action_post()
        with self.assertRaises(ValidationError):
            child.gs_allow_posting = False
        views = self.env["account.account"].get_views([(self.env.ref("gs_accounting.gs_view_account_hierarchy").id, "hierarchy")])
        self.assertIn("gs_child_ids", views["views"]["hierarchy"]["arch"])

    def test_cost_centers(self):
        plan = self.env.ref("gs_accounting.gs_cost_center_plan")
        hall = self.env["account.analytic.account"].create({"name": "الصالة", "plan_id": plan.id, "gs_cc_type": "revenue"})
        vip = self.env["account.analytic.account"].create({"name": "صالة كبار الزوار", "plan_id": plan.id, "gs_parent_id": hall.id})
        self.assertEqual(vip.gs_level, 2)
        self.assertIn(vip, hall.gs_child_ids)
        with self.assertRaises(ValidationError):
            hall.gs_parent_id = vip
        action = self.env.ref("gs_accounting.action_gs_cost_centers")
        self.assertIn(str(plan.id), action.domain)

    def test_numbering_screen(self):
        action = self.env.ref("gs_accounting.action_gs_numbering")
        self.assertEqual(action.res_model, "ir.sequence")
        self.assertTrue(self.env["ir.sequence"].search_count([("code", "!=", False)]))
