"""Central audit log (v3: audit_log with a hash chain).

Rows are written by the server only. Nobody can change or delete them: there is no ORM access for
it, the model refuses it, and a PostgreSQL trigger refuses UPDATE, DELETE and TRUNCATE on the
table. Each row carries the SHA-256 of the previous row, so a change made directly in the
database is found by "check the log".
"""
import datetime
import hashlib
import json
import logging

import psycopg2

from odoo import SUPERUSER_ID, api, fields, models
from odoo.exceptions import AccessDenied, UserError
from odoo.http import request
from odoo.tools import mute_logger

from .gs_uuid import uuid7

_logger = logging.getLogger(__name__)

ACTIONS = [
    ("create", "إنشاء"), ("write", "تعديل"), ("unlink", "حذف"),
    ("approve", "اعتماد"), ("cancel", "إلغاء"), ("reopen", "إعادة فتح"), ("close", "إغلاق"),
    ("print", "طباعة"), ("export", "تصدير"),
    ("login", "دخول"), ("login_failed", "دخول فاشل"), ("denied", "رفض لنقص الصلاحية"),
    ("approval", "اعتماد مستند"), ("register", "عملية كاشير"),
]
SECRET_FIELDS = {"pin", "password", "new_password", "token", "api_key", "barcode"}
CHAIN_LOCK = 734100901      # pg advisory lock key for the hash chain
HASHED = ("gs_uuid", "occurred_at", "user_id", "company_id", "model", "res_id", "action",
          "old_values", "new_values", "source", "ip", "prev_hash")


def _context_info():
    info = {"source": "system", "ip": False, "session_hash": False, "user_agent": False}
    try:
        if not request or not request.httprequest:
            return info
        path = request.httprequest.path
        info["ip"] = request.httprequest.remote_addr
        info["user_agent"] = (request.httprequest.user_agent.string or "")[:200]
        sid = getattr(request.session, "sid", None)
        if sid:
            info["session_hash"] = hashlib.sha256(sid.encode()).hexdigest()[:16]
        if path.startswith("/gs/api/"):
            info["source"] = "api"
        elif path.startswith(("/xmlrpc", "/jsonrpc", "/json/2/")):
            info["source"] = "rpc"
        elif "/pos." in path or "pos.order/sync_from_ui" in path or path.startswith("/pos/"):
            info["source"] = "pos"
        else:
            info["source"] = "web"
    except RuntimeError:
        pass
    return info


class GsAuditLog(models.Model):
    _name = "gs.audit.log"
    _description = "Golden Soft audit log"
    _inherit = ["gs.uuid.mixin"]
    _order = "id desc"
    _log_access = False     # no write_date / write_uid: rows are never written twice

    occurred_at = fields.Datetime("الوقت", readonly=True, index=True)
    user_id = fields.Many2one("res.users", "المستخدم", readonly=True, index=True, ondelete="restrict")
    login = fields.Char("اسم الدخول", readonly=True)
    company_id = fields.Many2one("res.company", "الشركة / الفرع", readonly=True, index=True, ondelete="restrict")
    module = fields.Char("الوحدة", readonly=True)
    model = fields.Char("الجدول", readonly=True, index=True)
    screen = fields.Char("الشاشة", readonly=True)
    res_id = fields.Integer("رقم السجل", readonly=True, index=True)
    record_name = fields.Char("السجل", readonly=True)
    action = fields.Selection(ACTIONS, "العملية", readonly=True, index=True)
    old_values = fields.Text("القيم السابقة", readonly=True)
    new_values = fields.Text("القيم الجديدة", readonly=True)
    detail = fields.Char("التفاصيل", readonly=True)
    is_sensitive = fields.Boolean("حساسة", readonly=True)
    source = fields.Selection([("web", "الشاشات"), ("pos", "الكاشير"), ("api", "ربط التوصيل"), ("rpc", "API"),
                               ("system", "النظام")], "المصدر", readonly=True)
    ip = fields.Char("عنوان IP", readonly=True)
    user_agent = fields.Char("الجهاز", readonly=True)
    session_hash = fields.Char("بصمة الجلسة", readonly=True)
    prev_hash = fields.Char(readonly=True)
    hash = fields.Char("البصمة", readonly=True, index=True)

    def init(self):
        self.env.cr.execute("""
            CREATE OR REPLACE FUNCTION gs_audit_log_immutable() RETURNS trigger AS $$
            BEGIN
                RAISE EXCEPTION 'gs_audit_log rows cannot be changed or deleted';
            END $$ LANGUAGE plpgsql;
            DROP TRIGGER IF EXISTS gs_audit_log_no_change ON gs_audit_log;
            CREATE TRIGGER gs_audit_log_no_change BEFORE UPDATE OR DELETE ON gs_audit_log
                FOR EACH ROW EXECUTE FUNCTION gs_audit_log_immutable();
            DROP TRIGGER IF EXISTS gs_audit_log_no_truncate ON gs_audit_log;
            CREATE TRIGGER gs_audit_log_no_truncate BEFORE TRUNCATE ON gs_audit_log
                FOR EACH STATEMENT EXECUTE FUNCTION gs_audit_log_immutable();
        """)

    def write(self, vals):
        raise UserError("سجل التدقيق لا يُعدَّل.")

    def unlink(self):
        raise UserError("سجل التدقيق لا يُحذف.")

    # ------------------------------------------------------------------ writing
    @staticmethod
    def _digest(vals):
        def norm(value):
            if isinstance(value, datetime.datetime):
                return fields.Datetime.to_string(value)
            return value if value not in (False, None, 0, "") else None
        payload = json.dumps({k: norm(vals.get(k)) for k in HASHED}, ensure_ascii=False, sort_keys=True, default=str)
        return hashlib.sha256(payload.encode()).hexdigest()

    @api.model
    def _gs_prepare(self, values):
        env = self.env
        info = _context_info()
        user = env.user
        vals = {
            "occurred_at": fields.Datetime.now(), "user_id": user.id, "login": user.login,
            "company_id": values.pop("company_id", None) or env.company.id,
            **info, **values,
        }
        for key in ("old_values", "new_values"):
            if isinstance(vals.get(key), (dict, list)):
                vals[key] = json.dumps(vals[key], ensure_ascii=False, sort_keys=True, default=str)
        return vals

    def _gs_chain_create(self, vals_list, wait=True):
        cr = self.env.cr
        if wait:
            cr.execute("SELECT pg_advisory_xact_lock(%s)", [CHAIN_LOCK])
        else:
            cr.execute("SELECT pg_try_advisory_xact_lock(%s)", [CHAIN_LOCK])
            if not cr.fetchone()[0]:
                return False
        cr.execute("SELECT hash FROM gs_audit_log ORDER BY id DESC LIMIT 1")
        row = cr.fetchone()
        prev = row[0] if row else "GENESIS"
        records = self.browse()
        for vals in vals_list:
            vals = dict(vals, prev_hash=prev)
            vals.setdefault("gs_uuid", uuid7())
            vals["hash"] = self._digest(vals)
            records |= super(GsAuditLog, self.sudo()).create([vals])
            prev = vals["hash"]
        return records

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.context.get("gs_audit_internal"):
            raise UserError("سجل التدقيق يكتبه النظام وحده.")
        return super().create(vals_list)

    @api.model
    def gs_log(self, values_list):
        """Log inside the current transaction (kept only if the operation itself is kept)."""
        if isinstance(values_list, dict):
            values_list = [values_list]
        if getattr(self.env.cr, "readonly", False):
            # read-only requests (prints, exports, reads) cannot write: their own transaction
            return self.gs_log_kept(values_list)
        vals_list = [self._gs_prepare(dict(v)) for v in values_list]
        nowait = bool(self.env.context.get("gs_audit_nowait"))
        res = self.sudo().with_context(gs_audit_internal=True)._gs_chain_create(vals_list, wait=not nowait)
        if res is False:
            raise psycopg2.IntegrityError("audit chain busy")
        return res

    @api.model
    def gs_log_kept(self, values_list):
        """Log in its own transaction: for refusals and failed logins, whose request rolls back."""
        if isinstance(values_list, dict):
            values_list = [values_list]
        vals_list = [self._gs_prepare(dict(v)) for v in values_list]
        try:
            with mute_logger("odoo.sql_db"), self.env.registry.cursor() as cr:
                env = api.Environment(cr, SUPERUSER_ID, {"gs_audit_internal": True})
                if env["gs.audit.log"]._gs_chain_create(vals_list, wait=False) is not False:
                    return True
                raise psycopg2.IntegrityError("chain busy in this transaction")
        except Exception:      # noqa: BLE001 - logging never blocks the operation itself
            if getattr(self.env.cr, "readonly", False):
                _logger.warning("Golden Soft audit: could not log %s", [v.get("action") for v in vals_list])
                return False
            # rows referenced are not committed yet, or this transaction holds the chain: log here
            return self.sudo().with_context(gs_audit_internal=True)._gs_chain_create(vals_list)

    # ------------------------------------------------------------------ checking
    @api.model
    def gs_verify_chain(self):
        self.env.cr.execute(f"SELECT id, {', '.join(HASHED)}, hash FROM gs_audit_log ORDER BY id")
        cols = [d.name for d in self.env.cr.description]
        prev = "GENESIS"
        count = 0
        for row in self.env.cr.fetchall():
            rec = dict(zip(cols, row))
            count += 1
            if rec["prev_hash"] != prev or self._digest(rec) != rec["hash"]:
                return {"ok": False, "broken_id": rec["id"], "checked": count}
            prev = rec["hash"]
        return {"ok": True, "checked": count}

    @api.model
    def action_verify_chain(self):
        res = self.gs_verify_chain()
        if res["ok"]:
            msg, kind = f"السجل سليم: {res['checked']} سطراً، لم يُعدَّل أي سطر.", "success"
        else:
            msg, kind = f"السجل تغيّر خارج النظام عند السطر رقم {res['broken_id']}.", "danger"
        return {"type": "ir.actions.client", "tag": "display_notification",
                "params": {"title": "التحقق من سجل التدقيق", "message": msg, "type": kind, "sticky": True}}


class GsAuditRule(models.Model):
    """Which tables are traced field by field (changes, creations, deletions)."""
    _name = "gs.audit.rule"
    _description = "Audit rule"

    model_id = fields.Many2one("ir.model", "الجدول", required=True, ondelete="cascade")
    model = fields.Char(related="model_id.model", store=True)
    field_names = fields.Char("الحقول المتتبعة", help="أسماء الحقول التقنية مفصولة بفواصل. فارغ = كل الحقول المخزنة.")
    log_create = fields.Boolean("الإنشاء", default=True)
    log_write = fields.Boolean("التعديل", default=True)
    log_unlink = fields.Boolean("الحذف", default=True)
    is_sensitive = fields.Boolean("حساس")
    active = fields.Boolean(default=True)

    _model_unique = models.Constraint("unique(model_id)", "لهذا الجدول قاعدة تتبع من قبل.")

    @api.model
    @api.ormcache(cache="stable")
    def _gs_rules(self):
        rules = {}
        for rule in self.sudo().search([]):
            names = tuple(n.strip() for n in (rule.field_names or "").split(",") if n.strip())
            rules[rule.model] = {"fields": names, "create": rule.log_create,
                                 "write": rule.log_write, "unlink": rule.log_unlink, "sensitive": rule.is_sensitive}
        return rules

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)
        self.env.transaction.invalidate_ormcache('stable')
        return res

    def write(self, vals):
        res = super().write(vals)
        self.env.transaction.invalidate_ormcache('stable')
        return res

    def unlink(self):
        res = super().unlink()
        self.env.transaction.invalidate_ormcache('stable')
        return res


def _is_secret(name):
    return name in SECRET_FIELDS or any(s in name for s in ("password", "pin_", "_pin", "token"))


def _display(record, fnames):
    out = {}
    for name in fnames:
        field = record._fields.get(name)
        if not field:
            continue
        if _is_secret(name):
            out[name] = "••••" if record[name] else False
            continue
        value = record[name]
        if field.type == "many2one":
            out[name] = value.display_name or False
        elif field.type in ("one2many", "many2many"):
            out[name] = value.mapped("display_name")
        elif field.type in ("date", "datetime"):
            out[name] = fields.Datetime.to_string(value) if value else False
        elif field.type == "binary":
            out[name] = "(ملف)" if value else False
        else:
            out[name] = value
    return out


class Base(models.AbstractModel):
    """Field tracing for the tables listed in the audit rules."""
    _inherit = "base"

    def _gs_audit_rule(self, op):
        if self._name == "gs.audit.log" or self._name.startswith(("ir.", "bus.", "mail.", "base_import.")) \
                or self.env.context.get("gs_no_audit"):
            return None
        try:
            rule = self.env["gs.audit.rule"]._gs_rules().get(self._name)
        except KeyError:        # gs_access not loaded in this registry yet
            return None
        return rule if rule and rule[op] else None

    def _gs_audit_fields(self, rule, vals=None):
        stored = [n for n, f in self._fields.items() if f.store and n not in ("write_date", "write_uid", "create_date", "create_uid", "__last_update")]
        names = rule["fields"] or stored
        if vals is not None:
            names = [n for n in names if n in vals]
        return names

    def _gs_audit_entry(self, record, action, old, new, rule):
        return {"model": record._name, "res_id": record.id, "record_name": record.display_name,
                "screen": self.env["ir.model"]._get(record._name).name, "action": action,
                "old_values": old, "new_values": new, "is_sensitive": rule["sensitive"],
                "company_id": record.company_id.id if "company_id" in record._fields and record.company_id else None}

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        rule = records._gs_audit_rule("create") if records else None
        if rule:
            names = records._gs_audit_fields(rule)
            self.env["gs.audit.log"].gs_log([self._gs_audit_entry(r, "create", None, _display(r, names), rule) for r in records])
        return records

    def write(self, vals):
        rule = self._gs_audit_rule("write") if self else None
        if not rule:
            return super().write(vals)
        names = self._gs_audit_fields(rule, vals)
        if not names:
            return super().write(vals)
        secrets = [n for n in names if _is_secret(n)]
        before = {r.id: _display(r, names) for r in self}
        raw_before = {r.id: {n: r.sudo()[n] for n in secrets} for r in self}
        res = super().write(vals)
        entries = []
        for r in self:
            after = _display(r, names)
            changed = [n for n in names if (r.sudo()[n] != raw_before[r.id][n] if n in secrets
                                            else before[r.id].get(n) != after.get(n))]
            if changed:
                entries.append(self._gs_audit_entry(r, "write", {n: before[r.id].get(n) for n in changed},
                                                    {n: after.get(n) for n in changed}, rule))
        if entries:
            self.env["gs.audit.log"].gs_log(entries)
        return res

    def unlink(self):
        rule = self._gs_audit_rule("unlink") if self else None
        if rule:
            names = self._gs_audit_fields(rule)
            entries = [self._gs_audit_entry(r, "unlink", _display(r, names), None, rule) for r in self]
        res = super().unlink()
        if rule and entries:
            self.env["gs.audit.log"].gs_log(entries)
        return res


class ResUsersAudit(models.Model):
    _inherit = "res.users"

    def _login(self, credential, user_agent_env):
        try:
            auth_info = super()._login(credential, user_agent_env)
        except AccessDenied:
            self.env["gs.audit.log"].gs_log_kept({"action": "login_failed", "model": "res.users",
                                                  "detail": f"دخول فاشل باسم: {credential.get('login')}",
                                                  "is_sensitive": True})
            raise
        user = self.env["res.users"].browse(auth_info.get("uid"))
        self.env["gs.audit.log"].with_user(user).gs_log({
            "action": "login", "model": "res.users", "res_id": user.id, "record_name": user.name})
        return auth_info
