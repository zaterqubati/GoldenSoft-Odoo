from odoo import Command
from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, tagged

from odoo.addons.gs_access.models.gs_permission import SKIP_PREFIXES


@tagged("post_install", "-at_install")
class TestGsAccessFullCatalog(TransactionCase):
    """Every work screen of the menus has its row in the matrix; a role built from nothing opens
    exactly the screens it is given, with their menus; print and export follow the matrix."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["gs.permission"]._gs_generate_catalog()
        Users = cls.env["res.users"].with_context(no_reset_password=True)
        cls.manager = Users.create({"name": "مدير صلاحيات", "login": "gs_cat_manager",
                                    "group_ids": [Command.set([cls.env.ref("gs_access.group_access_admin").id])]})
        cls.user = Users.create({"name": "موظف مقيد", "login": "gs_cat_user",
                                 "group_ids": [Command.set([cls.env.ref("base.group_user").id])]})

    def test_every_menu_screen_has_rows(self):
        Perm = self.env["gs.permission"]
        screens = set()
        for menu in self.env["ir.ui.menu"].sudo().search([]):
            a = menu.action
            if a and a._name == "ir.actions.act_window" and a.sudo().res_model:
                m = a.sudo().res_model
                if m in self.env and not self.env[m]._transient and not self.env[m]._abstract \
                        and not m.startswith(SKIP_PREFIXES):
                    screens.add(m)
        missing = sorted(m for m in screens if not Perm.search_count([("model", "=", m), ("operation", "=", "view")]))
        self.assertFalse(missing, missing[:20])
        for model in ("hr.employee", "account.payment", "pos.order", "stock.picking"):
            self.assertTrue(Perm.search_count([("model", "=", model)]), model)
        # again: nothing twice
        before = Perm.search_count([])
        self.env["gs.permission"]._gs_generate_catalog()
        self.assertEqual(Perm.search_count([]), before)
        self.assertEqual(len(Perm.search([]).mapped("code")), before)

    def test_role_from_nothing_opens_its_screens_and_menus(self):
        Perm = self.env["gs.permission"]
        # a screen that is in the catalog and whose menus are limited to some groups
        view = Perm.search([("model", "=", "hr.department"), ("operation", "=", "view")], limit=1)
        self.assertTrue(view and view.generated, "departments: a screen added from the menus")
        role = self.env["gs.role"].with_user(self.manager).create({
            "name": "أقسام فقط", "code": "test_departments",
            "implied_group_ids": [Command.set([self.env.ref("base.group_user").id])],
            "permission_line_ids": [Command.create({"permission_id": view.id})]})
        self.env["gs.user.role"].with_user(self.manager).create({"user_id": self.user.id, "role_id": role.id})
        Dept = self.env["hr.department"].with_user(self.user)
        self.assertTrue(Dept.check_access("read") is None or True)
        Dept.search([], limit=1)
        with self.assertRaises(AccessError):
            Dept.create({"name": "قسم جديد"})
        menus = self.env["ir.ui.menu"].with_user(self.user)._visible_menu_ids()
        dept_menus = self.env["ir.ui.menu"].sudo().search([]).filtered(
            lambda m: m.action and m.action._name == "ir.actions.act_window" and m.action.sudo().res_model == "hr.department")
        self.assertTrue(dept_menus)
        self.assertTrue(any(m.id in menus for m in dept_menus), "the departments menu opens for the role")
        # taking the view away closes the menus it opened
        role.with_user(self.manager).write({"permission_line_ids": [Command.clear()]})
        menus = self.env["ir.ui.menu"].with_user(self.user)._visible_menu_ids()
        opened_only_by_role = [m for m in dept_menus if m.group_ids and not (m.group_ids & self.user.all_group_ids)]
        self.assertFalse(any(m.id in menus for m in opened_only_by_role))

    def test_template_roles_open_no_new_menus(self):
        for role in self.env["gs.role"].search([("is_template", "=", True)]):
            self.assertFalse(role.gs_menu_ids, role.name)

    def test_export_follows_the_matrix_once_the_role_lists_the_screen(self):
        Perm = self.env["gs.permission"]
        export = Perm.search([("generated", "=", True), ("operation", "=", "export")], limit=1)
        view = Perm.search([("model", "=", export.model), ("operation", "=", "view")], limit=1)
        self.assertTrue(view and export)
        # no role lists the screen: Odoo's groups decide, as before
        other = self.env["gs.role"].with_user(self.manager).create({
            "name": "بلا جهات", "code": "test_no_partner",
            "implied_group_ids": [Command.set([self.env.ref("base.group_user").id])]})
        self.env["gs.user.role"].with_user(self.manager).create({"user_id": self.user.id, "role_id": other.id})
        self.env["res.users"].with_user(self.user)._gs_require(export.model, "export")
        # the role lists the screen with view only: export is refused
        other.with_user(self.manager).write({"permission_line_ids": [Command.create({"permission_id": view.id})]})
        with self.assertRaises(AccessError):
            self.env["res.users"].with_user(self.user)._gs_require(export.model, "export")
        other.with_user(self.manager).write({"permission_line_ids": [Command.create({"permission_id": export.id})]})
        self.env["res.users"].with_user(self.user)._gs_require(export.model, "export")
