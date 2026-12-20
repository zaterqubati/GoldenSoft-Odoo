import json
import time
from datetime import timedelta
from unittest.mock import patch

from odoo import Command, fields
from odoo.exceptions import AccessDenied
from odoo.tests import HttpCase, TransactionCase, tagged

from odoo.addons.gs_access.models import gs_security

PASSWORD = "Sec-Test-2026"


def _hash_of(env, user):
    env.flush_all()
    env.cr.execute("SELECT password FROM res_users WHERE id = %s", [user.id])
    return env.cr.fetchone()[0]


@tagged("post_install", "-at_install")
class TestGsPasswordsAndLockout(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = cls.env["res.users"].with_context(no_reset_password=True).create(
            {"name": "موظف الحماية", "login": "gs_sec_user", "password": PASSWORD})

    def _auth(self, password):
        return self.env["res.users"].authenticate({"type": "password", "login": "gs_sec_user", "password": password},
                                                  {"interactive": False})

    def _fail(self, password="wrong"):
        try:        # plain try: failures stay counted, as after a real refused request
            self._auth(password)
        except AccessDenied:
            return True
        return False

    def test_argon2id(self):
        if not gs_security.argon2_available():
            self.skipTest("argon2-cffi not installed")
        self.assertTrue(_hash_of(self.env, self.user).startswith("$argon2id$"))
        self._auth(PASSWORD)

    def test_old_hash_upgraded_on_login(self):
        if not gs_security.argon2_available():
            self.skipTest("argon2-cffi not installed")
        from passlib.hash import pbkdf2_sha512
        self.env.cr.execute("UPDATE res_users SET password = %s WHERE id = %s", [pbkdf2_sha512.hash(PASSWORD), self.user.id])
        self.env.invalidate_all()
        self._auth(PASSWORD)
        self.assertTrue(_hash_of(self.env, self.user).startswith("$argon2id$"))

    def test_without_argon2_stays_pbkdf2(self):
        with patch.object(gs_security, "argon2_available", return_value=False):
            self.env.transaction.invalidate_ormcache("stable")
            self.user.password = "Other-Pass-2026"
            self.assertTrue(_hash_of(self.env, self.user).startswith("$pbkdf2-sha512$"))
        self.env.transaction.invalidate_ormcache("stable")

    def test_progressive_lockout(self):
        for _i in range(4):
            self.assertTrue(self._fail())
        self.assertFalse(self.user.sudo().gs_locked_until)
        self.assertTrue(self._fail())
        self.user.invalidate_recordset()
        locked = self.user.sudo().gs_locked_until
        self.assertTrue(locked and locked > fields.Datetime.now())
        self.assertTrue(self._fail(PASSWORD), "the right password is refused while locked")
        log = self.env["gs.audit.log"].search([("action", "=", "login_failed"), ("res_id", "=", self.user.id),
                                               ("detail", "like", "مقفل")], limit=1)
        self.assertTrue(log)
        # the lock ends by itself; a good login clears the counter
        self.env.cr.execute("UPDATE res_users SET gs_locked_until = %s WHERE id = %s",
                            [fields.Datetime.now() - timedelta(minutes=1), self.user.id])
        self.env.invalidate_all()
        self._auth(PASSWORD)
        self.user.invalidate_recordset()
        self.assertEqual(self.user.sudo().gs_failed_logins, 0)

    def test_longer_lock_after_ten(self):
        self.env.cr.execute("UPDATE res_users SET gs_failed_logins = 9 WHERE id = %s", [self.user.id])
        self._fail()
        self.user.invalidate_recordset()
        minutes = (self.user.sudo().gs_locked_until - fields.Datetime.now()).total_seconds() / 60
        self.assertGreater(minutes, 25)

    def test_admin_unlocks(self):
        for _i in range(5):
            self._fail()
        self.user.action_gs_unlock()
        self._auth(PASSWORD)

    def test_new_user_gets_least_rights(self):
        user = self.env["res.users"].with_context(no_reset_password=True).create({"name": "جديد", "login": "gs_sec_new"})
        for xmlid in ("point_of_sale.group_pos_user", "account.group_account_invoice", "stock.group_stock_user",
                      "hr.group_hr_user", "base.group_system"):
            self.assertFalse(user.has_group(xmlid), xmlid)


@tagged("post_install", "-at_install")
class TestGsSessions(HttpCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = cls.env["res.users"].with_context(no_reset_password=True).create(
            {"name": "موظف الجلسة", "login": "gs_sess_user", "password": PASSWORD,
             "group_ids": [Command.set([cls.env.ref("base.group_user").id])]})

    def _ping(self):
        body = {"jsonrpc": "2.0", "method": "call", "params": {
            "model": "res.users", "method": "read", "args": [[self.user.id], ["name"]], "kwargs": {}}}
        return self.url_open("/web/dataset/call_kw/res.users/read", data=json.dumps(body),
                             headers={"Content-Type": "application/json"}).json()

    def _later(self, seconds):
        """Move the idle-timeout clock forward."""
        return patch.object(gs_security, "_now", return_value=time.time() + seconds)

    def test_idle_session_ends(self):
        self.authenticate("gs_sess_user", PASSWORD)
        self.assertNotIn("error", self._ping())
        with self._later(31 * 60):
            res = self._ping()
        self.assertIn("error", res)
        self.assertIn("SessionExpired", res["error"]["data"]["name"])

    def test_active_session_kept(self):
        self.authenticate("gs_sess_user", PASSWORD)
        self.assertNotIn("error", self._ping())
        with self._later(10 * 60):
            self.assertNotIn("error", self._ping())
        with self._later(35 * 60):     # 25 minutes after the last activity
            self.assertNotIn("error", self._ping())

    def test_register_session_not_timed_out(self):
        self.authenticate("gs_sess_user", PASSWORD)
        self._ping()
        self.url_open("/pos/ui")        # this browser opened the register
        with self._later(3 * 60 * 60):
            self.assertNotIn("error", self._ping())

    def test_logout_everywhere(self):
        self.authenticate("gs_sess_user", PASSWORD)
        self.assertNotIn("error", self._ping())
        self.user.action_gs_logout_everywhere()
        self.assertIn("error", self._ping())
        self.assertTrue(self.env["gs.audit.log"].search([("res_id", "=", self.user.id), ("detail", "like", "إنهاء كل جلسات")]))

    def test_deactivated_user_loses_access(self):
        self.authenticate("gs_sess_user", PASSWORD)
        self.assertNotIn("error", self._ping())
        self.user.active = False
        self.assertIn("error", self._ping())
