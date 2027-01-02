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
        Menu = self.env["ir.ui.menu"].sudo()
        visible_before = self.env["ir.ui.menu"].with_user(self.user)._visible_menu_ids()
        # a screen added from the menus that this user can neither see nor read today
        view = menus = None
        for p in Perm.search([("generated", "=", True), ("operation", "=", "view")]):
            if self.env[p.model].with_user(self.user).has_access("read"):
                continue
            ms = Menu.search([]).filtered(lambda m: m.action and m.action._name == "ir.actions.act_window"
                                          and m.action.sudo().res_model == p.model and m.id not in visible_before)
            if ms:
                view, menus = p, ms
                break
        self.assertTrue(view, "a screen added from the menus, closed to the user")
        role = self.env["gs.role"].with_user(self.manager).create({
            "name": "شاشة واحدة", "code": "test_one_screen",
            "implied_group_ids": [Command.set([self.env.ref("base.group_user").id])],
            "permission_line_ids": [Command.create({"permission_id": view.id})]})
        self.env["gs.user.role"].with_user(self.manager).create({"user_id": self.user.id, "role_id": role.id})
        Model = self.env[view.model].with_user(self.user)
        self.assertTrue(Model.has_access("read"), view.model)
        self.assertFalse(Model.has_access("create"), view.model)
        visible = self.env["ir.ui.menu"].with_user(self.user)._visible_menu_ids()
        self.assertTrue(any(m.id in visible for m in menus), f"the menu of {view.model} opens for the role")
        self.assertTrue(role.gs_menu_ids)
        # taking the view away closes the menus it opened
        role.with_user(self.manager).write({"permission_line_ids": [Command.clear()]})
        self.assertFalse(role.gs_menu_ids)
        visible = self.env["ir.ui.menu"].with_user(self.user)._visible_menu_ids()
        self.assertFalse(any(m.id in visible for m in menus))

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
