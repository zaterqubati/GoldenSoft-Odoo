# Copyright Golden Soft. Proprietary module.
from odoo import Command
from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsRoleAccess(TransactionCase):

    def _user(self, login, role):
        user = self.env["res.users"].with_context(no_reset_password=True).create({
            "name": login, "login": login, "company_id": self.env.company.id,
            "company_ids": [Command.set(self.env.company.ids)]})
        self.env["gs.user.role"].create({"user_id": user.id, "role_id": self.env.ref("gs_access." + role).id,
                                         "company_ids": [Command.set(self.env.company.ids)]})
        return user

    def test_hr_manager_saves_payroll_rates_not_accounts(self):
        hrm = self._user("gs_t_hrm", "role_hr_manager")
        company = self.env.company.with_user(hrm)
        company.write({"gs_overtime_factor": 1.75})
        self.assertEqual(self.env.company.gs_overtime_factor, 1.75)
        with self.assertRaises(AccessError):
            company.write({"name": "اسم آخر"})
        with self.assertRaises(AccessError):
            company.write({"gs_overtime_factor": 2, "gs_salary_expense_account_id": False})

    def test_payroll_settings_menu_opens_for_hr_manager(self):
        hrm = self._user("gs_t_hrm2", "role_hr_manager")
        action = self.env.ref("gs_payroll.action_gs_payroll_settings").with_user(hrm)
        res = action.run()
        self.assertEqual(res["res_model"], "res.company")

    def test_company_manager_has_full_accounting(self):
        manager = self._user("gs_t_company", "role_company_manager")
        self.assertTrue(manager.has_group("account.group_account_user"))
        visible = self.env["ir.ui.menu"].with_user(manager)._visible_menu_ids()
        self.assertIn(self.env.ref("account.menu_finance").id, visible)


@tagged("post_install", "-at_install", "gs")
class TestGsDatabaseManager(TransactionCase):

    def test_manager_hidden_when_switched_off(self):
        from unittest.mock import patch
        from werkzeug.exceptions import NotFound
        from odoo.addons.gs_access.controllers.database import GsDatabase
        from odoo.tools import config
        with patch.dict(config.options, {"list_db": False}):
            with self.assertRaises(NotFound):
                GsDatabase().manager()
            with self.assertRaises(NotFound):
                GsDatabase().selector()
