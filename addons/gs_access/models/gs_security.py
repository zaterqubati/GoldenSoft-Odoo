"""Technical protection: Argon2id passwords, progressive account lockout, idle sessions,
signing a user out everywhere, and new users with the least rights."""
import logging
import secrets
import time
from datetime import timedelta

from odoo import SUPERUSER_ID, api, fields, models
from odoo.addons.base.models.res_users import MIN_ROUNDS, CryptContext
from odoo.exceptions import AccessDenied
from odoo.http import request
from odoo.tools import mute_logger

_logger = logging.getLogger(__name__)

# failures in a row -> minutes locked
LOCK_STEPS = ((15, 24 * 60), (10, 30), (5, 5))
IDLE_PARAM = "gs_access.idle_timeout_minutes"
IDLE_DEFAULT = 30


def _now():
    return time.time()


def argon2_available():
    try:
        from passlib.hash import argon2
        return bool(argon2.has_backend())
    except Exception:  # noqa: BLE001
        return False


def _lock_minutes(failures):
    return next((minutes for count, minutes in LOCK_STEPS if failures >= count), 0)


class ResUsers(models.Model):
    _inherit = "res.users"

    gs_failed_logins = fields.Integer("محاولات دخول فاشلة متتالية", readonly=True, copy=False, groups="base.group_system")
    gs_locked_until = fields.Datetime("مقفل حتى", readonly=True, copy=False, groups="base.group_system")
    gs_session_salt = fields.Char(readonly=True, copy=False, groups="base.group_system")

    # ------------------------------------------------------------------ passwords
    @api.ormcache(cache="stable")
    def _crypt_context(self):
        if not argon2_available():
            return super()._crypt_context()
        rounds = max(MIN_ROUNDS, self.env["ir.config_parameter"].sudo().get_int("password.hashing.rounds"))
        # new passwords and every successful login with an older hash -> Argon2id
        return CryptContext(
            ["argon2", "pbkdf2_sha512", "plaintext"],
            deprecated=["pbkdf2_sha512", "plaintext"],
            argon2__type="ID", argon2__memory_cost=19456, argon2__time_cost=2, argon2__parallelism=1,
            pbkdf2_sha512__rounds=rounds,
        )

    def _register_hook(self):
        super()._register_hook()
        if not argon2_available():
            _logger.warning("Golden Soft: argon2-cffi is not installed, passwords stay on PBKDF2-SHA512.")

    # ------------------------------------------------------------------ least privilege
    def _default_groups(self):
        """New internal users start with the base employee group only; rights come from roles."""
        return self.env.ref("base.group_user")

    # ------------------------------------------------------------------ sign out everywhere
    def _get_session_token_fields(self):
        return super()._get_session_token_fields() | {"gs_session_salt"}

    def action_gs_logout_everywhere(self):
        for user in self.sudo():
            user.with_context(gs_role_sync=True).gs_session_salt = secrets.token_hex(16)
            self.env["gs.audit.log"].gs_log({"model": "res.users", "res_id": user.id, "record_name": user.name,
                                             "action": "write", "is_sensitive": True,
                                             "detail": "إنهاء كل جلسات المستخدم"})
        return True

    def action_gs_unlock(self):
        self.env.cr.execute("UPDATE res_users SET gs_failed_logins = 0, gs_locked_until = NULL WHERE id IN %s",
                            [tuple(self.ids)])
        self.invalidate_recordset(["gs_failed_logins", "gs_locked_until"])
        for user in self:
            self.env["gs.audit.log"].gs_log({"model": "res.users", "res_id": user.id, "record_name": user.name,
                                             "action": "write", "is_sensitive": True, "detail": "فتح قفل الحساب"})
        return True

    # ------------------------------------------------------------------ lockout
    def _gs_record_failure(self, user_id):
        """Counted in its own transaction: the failed login request rolls back."""
        sql = """UPDATE res_users SET gs_failed_logins = COALESCE(gs_failed_logins, 0) + 1
                 WHERE id = %s RETURNING gs_failed_logins"""
        failures = None
        try:
            with mute_logger("odoo.sql_db"), self.env.registry.cursor() as cr:
                cr.execute(sql, [user_id])
                row = cr.fetchone()
                if row:
                    failures = row[0]
                    if _lock_minutes(failures):
                        cr.execute("UPDATE res_users SET gs_locked_until = %s WHERE id = %s",
                                   [fields.Datetime.now() + timedelta(minutes=_lock_minutes(failures)), user_id])
        except Exception:  # noqa: BLE001
            failures = None
        if failures is None:        # user not committed yet (same transaction) or no second cursor
            self.env.cr.execute(sql, [user_id])
            row = self.env.cr.fetchone()
            failures = row[0] if row else 0
            if _lock_minutes(failures):
                self.env.cr.execute("UPDATE res_users SET gs_locked_until = %s WHERE id = %s",
                                    [fields.Datetime.now() + timedelta(minutes=_lock_minutes(failures)), user_id])
        return failures

    def _login(self, credential, user_agent_env):
        login = credential.get("login")
        user = self.sudo().with_context(active_test=False).search(self._get_login_domain(login), limit=1) if login else self
        if user:
            self.env.cr.execute("SELECT gs_locked_until FROM res_users WHERE id = %s", [user.id])
            locked_until = self.env.cr.fetchone()[0]
            if locked_until and locked_until > fields.Datetime.now():
                self.env["gs.audit.log"].gs_log_kept({
                    "action": "login_failed", "model": "res.users", "res_id": user.id, "is_sensitive": True,
                    "detail": f"الحساب مقفل حتى {fields.Datetime.to_string(locked_until)}: {login}"})
                raise AccessDenied("الحساب مقفل مؤقتاً بعد محاولات دخول فاشلة متكررة.")
        try:
            auth_info = super()._login(credential, user_agent_env)
        except AccessDenied:
            if user:
                failures = self._gs_record_failure(user.id)
                if _lock_minutes(failures):
                    self.env["gs.audit.log"].gs_log_kept({
                        "action": "login_failed", "model": "res.users", "res_id": user.id, "is_sensitive": True,
                        "detail": f"قُفل الحساب {_lock_minutes(failures)} دقيقة بعد {failures} محاولات: {login}"})
            raise
        if user:
            self.env.cr.execute("""UPDATE res_users SET gs_failed_logins = 0, gs_locked_until = NULL
                                   WHERE id = %s AND (gs_failed_logins > 0 OR gs_locked_until IS NOT NULL)""", [user.id])
        return auth_info


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    @classmethod
    def _must_check_identity(cls):
        res = super()._must_check_identity()
        if res or not request or request.session.uid is None:
            return res
        session = request.session
        path = request.httprequest.path
        if path.startswith("/pos/"):
            # a register stays open all day; employees switch on it with their PINs
            if not session.get("gs_pos"):
                session["gs_pos"] = True
            return res
        minutes = request.env["ir.config_parameter"].sudo().get_int(IDLE_PARAM, IDLE_DEFAULT)
        now = _now()
        last = session.get("gs_last_seen")
        if minutes > 0 and last and not session.get("gs_pos") and now - last > minutes * 60:
            return {"logout": True, "log_reason": f"Golden Soft: no activity for {minutes} minutes"}
        if not last or now - last > 30:         # write the session at most every 30 seconds
            session["gs_last_seen"] = now
        return res
