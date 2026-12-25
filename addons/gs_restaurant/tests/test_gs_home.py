# Copyright Golden Soft. Proprietary module.
from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsHome(TransactionCase):

    def test_main_screen_opens_first(self):
        home = self.env.ref("gs_home.menu_gs_home")
        apps = self.env["ir.ui.menu"].search([("parent_id", "=", False)], order="sequence, id")
        self.assertEqual(apps[:1], home, "the main screen is the first app, opened after signing in")
        self.assertEqual(home.action.tag, "gs_home")

    def test_favorites_per_user(self):
        cashier = self.env["res.users"].create({
            "name": "كاشير الشاشة", "login": "gs_home_cashier",
            "group_ids": [Command.set([self.env.ref("base.group_user").id])]})
        Users = self.env["res.users"].with_user(cashier)
        self.assertEqual(Users.gs_home_data()["favorites"], [])
        menu = self.env.ref("gs_home.menu_gs_home")
        Users.gs_home_set_favorites([menu.id, menu.id + 0])
        self.assertEqual(Users.gs_home_data()["favorites"], [menu.id, menu.id])
        self.assertEqual(self.env["res.users"].gs_home_data()["favorites"], [], "the admin's list is separate")
        self.assertTrue(Users.gs_home_data()["company"])

    def test_cashier_sees_only_the_register(self):
        cashier = self.env["res.users"].create({
            "name": "كاشير القوائم", "login": "gs_menu_cashier",
            "group_ids": [Command.set([self.env.ref("point_of_sale.group_pos_user").id])]})
        visible = self.env["ir.ui.menu"].with_user(cashier)._visible_menu_ids()
        for xmlid in ("base.menu_apps", "base.menu_module_tree", "hr.menu_hr_root",
                      "spreadsheet_dashboard.spreadsheet_dashboard_menu_configuration"):
            menu = self.env.ref(xmlid)
            self.assertNotIn(menu.id, visible, "%s groups=%s user groups=%s" % (
                xmlid, menu.group_ids.mapped("full_name"), cashier.all_group_ids.mapped("full_name")))
        self.assertIn(self.env.ref("point_of_sale.menu_point_root").id, visible)
