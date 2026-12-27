import re
import uuid
from datetime import timedelta

from odoo import Command, fields
from odoo.exceptions import AccessError, UserError, ValidationError
from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger

from odoo.addons.gs_access.models.gs_uuid import uuid7

ROLE_CODES = ["system_admin", "company_manager", "branch_manager", "accountant", "cashier", "storekeeper",
              "hall_supervisor", "waiter", "cook", "hr_officer", "hr_manager", "auditor"]


@tagged("post_install", "-at_install")
class TestGsAccess(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        Users = cls.env["res.users"].with_context(no_reset_password=True)
        cls.manager = Users.create({"name": "مدير صلاحيات", "login": "gs_access_manager",
                                    "group_ids": [Command.set([cls.env.ref("gs_access.group_access_admin").id])]})
        cls.manager2 = Users.create({"name": "مدير صلاحيات 2", "login": "gs_access_manager2",
                                     "group_ids": [Command.set([cls.env.ref("gs_access.group_access_admin").id])]})
        cls.plain = Users.create({"name": "موظف", "login": "gs_access_plain",
                                  "group_ids": [Command.set([cls.env.ref("base.group_user").id])]})
        cls.Role = cls.env["gs.role"].with_user(cls.manager)
        cls.Assign = cls.env["gs.user.role"].with_user(cls.manager)

    def _role(self, code):
        return self.env.ref(f"gs_access.role_{code}")

    def _custom_role(self, perms, implied=("base.group_user",)):
        return self.Role.create({
            "name": "دور اختبار", "code": f"test_{len(perms)}_{self.env['gs.role'].search_count([])}",
            "implied_group_ids": [Command.set([self.env.ref(g).id for g in implied])],
            "permission_line_ids": [Command.create({"permission_id": self.env.ref(f"gs_access.{p}").id}) for p in perms],
        })

    # -------------------------------------------------------------- data
    def test_twelve_template_roles(self):
        roles = self.env["gs.role"].search([("is_template", "=", True)])
        # the twelve of gs_access; modules added later bring their own (purchases: مسؤول المشتريات)
        self.assertTrue(set(ROLE_CODES) <= set(roles.mapped("code")), sorted(set(ROLE_CODES) - set(roles.mapped("code"))))
        for role in roles:
            self.assertTrue(role.group_id, role.code)
            self.assertTrue(role.permission_line_ids, role.code)
            self.assertIn(self.env.ref("base.group_user"), role.group_id.implied_ids)
        auditor = self._role("auditor")
        self.assertFalse(auditor.permission_line_ids.filtered(
            lambda l: l.operation in ("create", "update", "delete", "approve", "cancel", "close", "reopen")))
        self.assertTrue(all(a.operation == "r" for a in auditor.access_ids), auditor.access_ids.mapped("operation"))

    def test_catalog(self):
        perms = self.env["gs.permission"].search([])
        self.assertGreaterEqual(len(perms), 60)
        self.assertEqual(len(perms), len(set(perms.mapped("code"))))
        self.assertTrue(set(perms.mapped("operation")) == {"view", "create", "update", "delete", "approve", "cancel",
                                                           "print", "export", "close", "reopen"})
        self.assertTrue(self.env.ref("gs_access.perm_account_payment_approve").is_sensitive)

    def test_admin_holds_system_role(self):
        admin = self.env.ref("base.user_admin")
        self.assertIn(self._role("system_admin"), admin.gs_role_ids)
        self.assertIn(self._role("system_admin").group_id, admin.group_ids)

    # -------------------------------------------------------------- uuid7
    def test_uuid7(self):
        a, b = uuid7(), uuid7()
        for value in (a, b):
            u = uuid.UUID(value)
            self.assertEqual(u.version, 7)
            self.assertEqual(u.variant, uuid.RFC_4122)
        self.assertLessEqual(a[:13], b[:13], "time-ordered")
        role = self._role("cashier")
        self.assertTrue(re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-7[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}", role.gs_uuid))

    # -------------------------------------------------------------- templates locked, copy
    def test_template_locked(self):
        cashier = self._role("cashier").with_user(self.manager)
        with self.assertRaises(UserError):
            cashier.write({"name": "اسم آخر"})
        with self.assertRaises(UserError):
            cashier.permission_line_ids[:1].unlink()
        with self.assertRaises(UserError):
            cashier.unlink()

    def test_copy_role(self):
        cashier = self._role("cashier").with_user(self.manager)
        action = cashier.action_copy_role()
        copy = self.env["gs.role"].browse(action["res_id"])
        self.assertFalse(copy.is_template)
        self.assertEqual(copy.copied_from_id, cashier)
        self.assertNotEqual(copy.group_id, cashier.group_id)
        self.assertEqual(copy.permission_line_ids.permission_id, cashier.permission_line_ids.permission_id)
        self.assertEqual(copy.group_id.implied_ids, cashier.group_id.implied_ids)
        copy.with_user(self.manager).write({"name": "أمين صندوق الفرع 2"})
        self.assertEqual(copy.group_id.name, "GOLDEN ERP: أمين صندوق الفرع 2")

    # -------------------------------------------------------------- matrix -> access
    def test_matrix_generates_access(self):
        role = self._custom_role(["perm_pos_session_view"])
        self.Assign.create({"user_id": self.plain.id, "role_id": role.id})
        Session = self.env["pos.session"].with_user(self.plain)
        self.assertTrue(Session.has_access("read"))
        self.assertFalse(Session.has_access("write"))
        self.assertFalse(Session.has_access("unlink"))
        role.with_user(self.manager).write({"permission_line_ids": [
            Command.create({"permission_id": self.env.ref("gs_access.perm_pos_session_update").id})]})
        self.assertTrue(Session.has_access("write"))
        role.permission_line_ids.with_user(self.manager).unlink()
        self.assertFalse(Session.has_access("read"))

    def test_user_without_role_sees_nothing_new(self):
        self.assertFalse(self.env["pos.session"].with_user(self.plain).has_access("read"))
        with self.assertRaises(AccessError):
            self.env["pos.session"].with_user(self.plain).search([])

    # -------------------------------------------------------------- assignment, multi-role, dates
    def test_multi_roles_union(self):
        self.Assign.create({"user_id": self.plain.id, "role_id": self._role("cashier").id})
        self.Assign.create({"user_id": self.plain.id, "role_id": self._role("storekeeper").id})
        self.assertEqual(self.plain.gs_role_ids, self._role("cashier") | self._role("storekeeper"))
        self.assertTrue(self.plain.has_group("point_of_sale.group_pos_user"))
        self.assertTrue(self.plain.has_group("stock.group_stock_user"))
        self.assertFalse(self.plain.has_group("account.group_account_user"))

    def test_remove_and_archive_assignment(self):
        assignment = self.Assign.create({"user_id": self.plain.id, "role_id": self._role("cashier").id})
        self.assertTrue(self.plain.has_group("point_of_sale.group_pos_user"))
        assignment.write({"active": False})
        self.assertFalse(self.plain.has_group("point_of_sale.group_pos_user"))
        assignment.write({"active": True})
        self.assertTrue(self.plain.has_group("point_of_sale.group_pos_user"))
        assignment.unlink()
        self.assertFalse(self.plain.has_group("point_of_sale.group_pos_user"))

    def test_temporary_role(self):
        today = fields.Date.context_today(self.env.user)
        assignment = self.Assign.create({"user_id": self.plain.id, "role_id": self._role("cashier").id,
                                         "valid_until": today + timedelta(days=1)})
        self.assertTrue(self.plain.has_group("point_of_sale.group_pos_user"))
        assignment.sudo().write({"valid_until": today - timedelta(days=1)})
        self.assertFalse(self.plain.has_group("point_of_sale.group_pos_user"))
        future = self.Assign.create({"user_id": self.plain.id, "role_id": self._role("storekeeper").id,
                                     "valid_from": today + timedelta(days=3)})
        self.assertFalse(self.plain.has_group("stock.group_stock_user"))
        future.sudo().write({"valid_from": today})
        self.env["gs.user.role"]._cron_sync_dates()
        self.assertTrue(self.plain.has_group("stock.group_stock_user"))
        with self.assertRaises(Exception), mute_logger("odoo.sql_db"):
            with self.cr.savepoint():
                future.sudo().write({"valid_until": today - timedelta(days=5)})

    def test_archived_role_stops_granting(self):
        role = self._custom_role(["perm_pos_session_view"])
        self.Assign.create({"user_id": self.plain.id, "role_id": role.id})
        self.assertTrue(self.env["pos.session"].with_user(self.plain).has_access("read"))
        role.with_user(self.manager).write({"active": False})
        self.assertFalse(self.env["pos.session"].with_user(self.plain).has_access("read"))
        with self.assertRaises(UserError):
            role.with_user(self.manager).unlink()

    # -------------------------------------------------------------- privilege escalation
    def test_plain_user_cannot_assign(self):
        with self.assertRaises(AccessError):
            self.env["gs.user.role"].with_user(self.plain).create({"user_id": self.plain.id,
                                                                   "role_id": self._role("company_manager").id})
        with self.assertRaises(AccessError):
            self.env["gs.role"].with_user(self.plain).create({"name": "x", "code": "x"})

    def test_cannot_assign_self(self):
        with self.assertRaises(ValidationError):
            self.Assign.create({"user_id": self.manager.id, "role_id": self._role("company_manager").id})
        other = self.env["gs.user.role"].with_user(self.manager2).create(
            {"user_id": self.manager.id, "role_id": self._role("cashier").id})
        with self.assertRaises(ValidationError):
            other.with_user(self.manager).write({"role_id": self._role("company_manager").id})

    def test_role_groups_not_editable_on_user(self):
        group = self._role("company_manager").group_id
        with self.assertRaises(ValidationError):
            self.plain.with_user(self.env.ref("base.user_admin")).write({"group_ids": [Command.link(group.id)]})
        self.assertFalse(self.plain.has_group("point_of_sale.group_pos_manager"))

    def test_user_with_history_is_archived_not_deleted(self):
        self.Assign.create({"user_id": self.plain.id, "role_id": self._role("cashier").id})
        with self.assertRaises(UserError):
            self.plain.unlink()
        self.plain.action_archive()
        self.assertFalse(self.plain.active)
