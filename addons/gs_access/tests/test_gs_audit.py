import json

import psycopg2

from odoo import Command
from odoo.exceptions import AccessDenied, UserError
from odoo.tests import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install")
class TestGsAudit(TransactionCase):

    def _last(self, **domain):
        return self.env["gs.audit.log"].search([(k, "=", v) for k, v in domain.items()], limit=1)

    def test_role_changes_traced(self):
        role = self.env["gs.role"].create({"name": "دور للتدقيق", "code": "audit_role", "default_scope": "branch"})
        created = self._last(model="gs.role", res_id=role.id, action="create")
        self.assertTrue(created)
        self.assertTrue(created.is_sensitive)
        role.default_scope = "company"
        changed = self._last(model="gs.role", res_id=role.id, action="write")
        self.assertEqual(json.loads(changed.old_values), {"default_scope": "branch"})
        self.assertEqual(json.loads(changed.new_values), {"default_scope": "company"})

    def test_price_change_old_and_new(self):
        product = self.env["product.template"].create({"name": "طبق التدقيق", "list_price": 1000})
        product.list_price = 1500
        entry = self._last(model="product.template", res_id=product.id, action="write")
        self.assertEqual(json.loads(entry.old_values), {"list_price": 1000})
        self.assertEqual(json.loads(entry.new_values), {"list_price": 1500})
        self.assertEqual(entry.user_id, self.env.user)
        self.assertTrue(entry.occurred_at)

    def test_untracked_changes_not_logged(self):
        product = self.env["product.template"].create({"name": "طبق", "list_price": 10})
        count = self.env["gs.audit.log"].search_count([])
        product.description_sale = "وصف"
        self.assertEqual(self.env["gs.audit.log"].search_count([]), count)

    def test_secrets_masked(self):
        employee = self.env["hr.employee"].create({"name": "موظف الرقم السري"})
        employee.pin = "4321"
        employee.pin = "8765"
        entry = self._last(model="hr.employee", res_id=employee.id, action="write")
        self.assertEqual(json.loads(entry.new_values)["pin"], "••••")
        self.assertNotIn("4321", entry.new_values + (entry.old_values or ""))

    def test_deletion_traced(self):
        product = self.env["product.template"].create({"name": "طبق سيحذف", "list_price": 5})
        pid = product.id
        product.unlink()
        entry = self._last(model="product.template", res_id=pid, action="unlink")
        self.assertEqual(json.loads(entry.old_values)["name"], "طبق سيحذف")

    def test_failed_login_kept(self):
        user = self.env["res.users"].with_context(no_reset_password=True).create(
            {"name": "دخول", "login": "gs_audit_login", "password": "Good-Pass-2026"})
        try:        # plain try: the failed login stays recorded, as after a real refused request
            self.env["res.users"].authenticate({"type": "password", "login": "gs_audit_login", "password": "bad"},
                                               {"interactive": False})
            self.fail("bad password accepted")
        except AccessDenied:
            pass
        entry = self.env["gs.audit.log"].search([("action", "=", "login_failed"),
                                                 ("detail", "like", "gs_audit_login")], limit=1)
        self.assertTrue(entry)
        self.env["res.users"].authenticate({"type": "password", "login": "gs_audit_login", "password": "Good-Pass-2026"},
                                           {"interactive": False})
        self.assertTrue(self._last(action="login", user_id=user.id))

    def test_rows_cannot_be_changed(self):
        self.env["product.template"].create({"name": "سطر", "list_price": 1})
        entry = self.env["gs.audit.log"].search([], limit=1)
        with self.assertRaises(UserError):
            entry.write({"detail": "x"})
        with self.assertRaises(UserError):
            entry.unlink()
        with self.assertRaises(UserError):
            self.env["gs.audit.log"].create({"action": "login"})
        for sql in ("UPDATE gs_audit_log SET detail = 'x' WHERE id = %s", "DELETE FROM gs_audit_log WHERE id = %s"):
            with self.assertRaises(psycopg2.Error), mute_logger("odoo.sql_db"), self.cr.savepoint():
                self.cr.execute(sql, [entry.id])
        with self.assertRaises(psycopg2.Error), mute_logger("odoo.sql_db"), self.cr.savepoint():
            self.cr.execute("TRUNCATE gs_audit_log")

    def test_chain_detects_tampering(self):
        self.env["product.template"].create({"name": "سلسلة", "list_price": 1})
        self.assertTrue(self.env["gs.audit.log"].gs_verify_chain()["ok"])
        entry = self.env["gs.audit.log"].search([], order="id desc", limit=1)
        with self.cr.savepoint(flush=False) as sp:
            self.cr.execute("ALTER TABLE gs_audit_log DISABLE TRIGGER gs_audit_log_no_change")
            self.cr.execute("UPDATE gs_audit_log SET new_values = '{\"list_price\": 0}' WHERE id = %s", [entry.id])
            res = self.env["gs.audit.log"].gs_verify_chain()
            self.assertFalse(res["ok"])
            self.assertEqual(res["broken_id"], entry.id)
            sp.rollback()
        self.assertTrue(self.env["gs.audit.log"].gs_verify_chain()["ok"])

    def test_approval_and_operations_logged(self):
        from odoo.addons.gs_access.models.gs_sod import gs_sod_check
        user = self.env["res.users"].with_context(no_reset_password=True).create(
            {"name": "معتمد", "login": "gs_audit_approver", "group_ids": [Command.set([self.env.ref("base.group_user").id])]})
        partner = self.env["res.partner"].create({"name": "شريك"})
        # an approval on any record of a company document: here the partner's company is the user's
        partner.company_id = self.env.company
        gs_sod_check(partner.with_user(user), "payment_out", lambda r: self.env.user, lambda r: 10, "السند")
        self.assertTrue(self._last(action="approval", model="res.partner", res_id=partner.id))
