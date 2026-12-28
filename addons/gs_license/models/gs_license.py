# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""GOLDEN ERP license keys.

A key is  GS1.<payload>.<signature>  (base64url). The payload is JSON:
  {"customer": str, "db_uuid": str, "company": str (optional), "expires": "YYYY-MM-DD",
   "terminals": int, "issued": "YYYY-MM-DD"}
When "company" is present the key only works for a database whose main company has that name
(the name printed on the receipts), so a key copied to another database is useless.
signed with GOLDEN ERP's Ed25519 private key. Only the public key is in this module.
"""
import base64
import json
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError

PUBLIC_KEY_B64 = "9fb8raz0IPW/2usNKAZMRjylPlYsUYzOxQyRvuQpzmw="
PREFIX = "GS1"
REQUEST_PREFIX = "GSREQ1"
GRACE_DAYS = 7           # after a paid key ends; there is no free trial


def _in_tests():
    """True while Odoo's own test runner is running tests (never in normal use)."""
    from odoo.modules import module
    return bool(getattr(module, "current_test", None))


def get_param(env, key, default=None):
    """ir.config_parameter read (Odoo 20: get_str; older: get_param)."""
    params = env["ir.config_parameter"].sudo()
    getter = getattr(params, "get_str", None) or params.get_param
    value = getter(key)
    return value if value not in (None, False, "") else default


def set_param(env, key, value):
    params = env["ir.config_parameter"].sudo()
    setter = getattr(params, "set_str", None) or params.set_param
    setter(key, value or "")


def _b64e(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def _norm(name):
    return " ".join((name or "").split()).casefold()


def _b64d(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


class GsLicense(models.AbstractModel):
    _name = "gs.license"
    _description = "GOLDEN ERP license"

    # ---------------------------------------------------------------- keys
    @api.model
    def _public_key(self):
        from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
        return Ed25519PublicKey.from_public_bytes(base64.b64decode(PUBLIC_KEY_B64))

    @api.model
    def _decode(self, key):
        """Payload dict of a correctly signed key, else raises UserError."""
        from cryptography.exceptions import InvalidSignature
        key = (key or "").strip().replace("\n", "").replace(" ", "")
        parts = key.split(".")
        if len(parts) != 3 or parts[0] != PREFIX:
            raise UserError("مفتاح الترخيص غير صالح (الصيغة).")
        try:
            self._public_key().verify(_b64d(parts[2]), f"{parts[0]}.{parts[1]}".encode())
            payload = json.loads(_b64d(parts[1]))
        except (InvalidSignature, ValueError):
            raise UserError("مفتاح الترخيص غير صالح (التوقيع).") from None
        return payload

    @api.model
    def _db_uuid(self):
        return get_param(self.env, "database.uuid")

    @api.model
    def _company_name(self):
        """Name of the main company, the one on the receipts."""
        return self.env["res.company"].sudo().search([], order="id", limit=1).name or ""

    @api.model
    def _db_created(self):
        """When this database was created, from records the user cannot edit (create_date is
        written by the ORM itself): the base module, the first company, the first users."""
        self.env.cr.execute("""
            SELECT LEAST((SELECT create_date FROM ir_module_module WHERE name = 'base'),
                         (SELECT min(create_date) FROM res_company),
                         (SELECT min(create_date) FROM res_users))""")
        row = self.env.cr.fetchone()
        return row[0].date() if row and row[0] else fields.Date.context_today(self)

    @api.model
    def _request_code(self):
        """One string the reseller copies into the key generator: database number + company name."""
        payload = json.dumps({"u": self._db_uuid(), "c": self._company_name()}, ensure_ascii=False,
                             separators=(",", ":")).encode()
        return f"{REQUEST_PREFIX}.{_b64e(payload)}"

    # -------------------------------------------------------------- status
    @api.model
    def _status(self):
        """state: valid, grace, unlicensed, expired, invalid, other_db, other_company"""
        today = fields.Date.context_today(self)
        key = get_param(self.env, "gs_license.key")
        if key:
            try:
                p = self._decode(key)
            except UserError as e:
                return {"state": "invalid", "message": str(e)}
            if p.get("db_uuid") != self._db_uuid():
                return {"state": "other_db", "customer": p.get("customer"),
                        "message": "هذا المفتاح لقاعدة بيانات أخرى."}
            if p.get("company") and _norm(p["company"]) != _norm(self._company_name()):
                return {"state": "other_company", "customer": p.get("customer"),
                        "message": f"هذا المفتاح صادر لشركة «{p['company']}» وليس لهذه الشركة."}
            expires = fields.Date.to_date(p["expires"])
            info = {"customer": p.get("customer"), "expires": expires,
                    "terminals": int(p.get("terminals") or 0), "days_left": (expires - today).days}
            if today <= expires:
                return {"state": "valid", **info}
            if today <= expires + timedelta(days=GRACE_DAYS):
                return {"state": "grace", **info,
                        "message": f"انتهى الترخيص في {expires}. يتوقف النظام بعد {GRACE_DAYS} أيام من الانتهاء."}
            return {"state": "expired", **info, "message": f"انتهى الترخيص في {expires}."}
        # no key: GOLDEN ERP does not work, only its license screen
        return {"state": "unlicensed", "message": "النظام غير مفعّل. أدخل مفتاح الترخيص."}

    @api.model
    def _is_usable(self):
        if _in_tests() and not self.env.context.get("gs_license_real"):
            return True
        return self._status()["state"] in ("valid", "grace")

    @api.model
    def _gs_contact(self):
        return get_param(self.env, "gs_license.contact", "GOLDEN ERP")

    @api.model
    def gs_web_status(self):
        """For the web client: may this database be used, and what to show when not."""
        if self._is_usable():
            return {"ok": True}
        status = self._status()
        return {"ok": False, "message": status.get("message", ""), "request_code": self._request_code(),
                "contact": self._gs_contact(), "is_admin": self.env.user.has_group("base.group_system"),
                "db_uuid": self._db_uuid(), "company": self._company_name()}

    @api.model
    def _check(self, feature="", terminals_in_use=0):
        """Raises when the GOLDEN ERP modules may not be used now."""
        if _in_tests() and not self.env.context.get("gs_license_real"):
            return {"state": "valid", "terminals": 0}
        status = self._status()
        if status["state"] not in ("valid", "grace"):
            contact = get_param(self.env, "gs_license.contact", "GOLDEN ERP")
            raise UserError(f"{status.get('message', '')}\nلا يمكن {feature or 'المتابعة'} بدون ترخيص ساري.\n"
                            f"رمز الطلب: {self._request_code()}\nللتجديد تواصل مع: {contact}")
        allowed = status.get("terminals") or 0
        if terminals_in_use and allowed and terminals_in_use > allowed:
            raise UserError(f"الترخيص يسمح بـ {allowed} كاشير، وعدد الكاشيرات المستخدمة {terminals_in_use}.\n"
                            "أوقف أحد الكاشيرات أو اطلب ترخيصاً لعدد أكبر.")
        return status

    @api.model
    def gs_web_activate(self, key):
        """The license screen shown instead of the system: only a system administrator may enter a key."""
        if not self.env.user.has_group("base.group_system"):
            raise UserError("تفعيل الترخيص لمدير النظام فقط. اطلب منه إدخال المفتاح.")
        if not (key or "").strip():
            raise UserError("الصق مفتاح الترخيص أولاً.")
        payload = self._set_key(key)
        return {"customer": payload.get("customer"), "expires": payload.get("expires")}

    @api.model
    def _set_key(self, key):
        payload = self._decode(key)
        if payload.get("db_uuid") != self._db_uuid():
            raise UserError("هذا المفتاح صادر لقاعدة بيانات أخرى.\n"
                            f"رقم قاعدة البيانات هذه: {self._db_uuid()}")
        if payload.get("company") and _norm(payload["company"]) != _norm(self._company_name()):
            raise UserError(f"هذا المفتاح صادر لشركة «{payload['company']}»، واسم الشركة هنا «{self._company_name()}».\n"
                            "اطلب مفتاحاً جديداً برمز الطلب الظاهر في هذه الشاشة.")
        set_param(self.env, "gs_license.key", key.strip())
        return payload


class GsLicenseWizard(models.TransientModel):
    _name = "gs.license.wizard"
    _description = "GOLDEN ERP license screen"

    db_uuid = fields.Char(string="رقم قاعدة البيانات", readonly=True,
                          default=lambda self: self.env["gs.license"]._db_uuid())
    company_name = fields.Char(string="اسم الشركة", readonly=True,
                               default=lambda self: self.env["gs.license"]._company_name())
    request_code = fields.Char(string="رمز الطلب", readonly=True,
                               default=lambda self: self.env["gs.license"]._request_code())
    key = fields.Text(string="مفتاح الترخيص الجديد")
    state = fields.Char(string="الحالة", readonly=True, compute="_compute_info")
    customer = fields.Char(string="العميل", readonly=True, compute="_compute_info")
    expires = fields.Date(string="صالح حتى", readonly=True, compute="_compute_info")
    terminals = fields.Integer(string="عدد الكاشيرات", readonly=True, compute="_compute_info")
    message = fields.Char(string="ملاحظة", readonly=True, compute="_compute_info")

    STATES = {"valid": "ساري", "grace": "منتهي (فترة سماح)", "unlicensed": "غير مفعّل", "expired": "منتهي",
              "invalid": "غير صالح", "other_db": "لقاعدة أخرى",
              "other_company": "لشركة أخرى"}

    def _compute_info(self):
        st = self.env["gs.license"]._status()
        for w in self:
            w.state = self.STATES.get(st["state"], st["state"])
            w.customer = st.get("customer") or ""
            w.expires = st.get("expires")
            w.terminals = st.get("terminals") or 0
            w.message = st.get("message") or ""

    def action_apply(self):
        self.ensure_one()
        if not self.key:
            raise UserError("الصق مفتاح الترخيص أولاً.")
        p = self.env["gs.license"]._set_key(self.key)
        return {"type": "ir.actions.client", "tag": "display_notification",
                "params": {"title": "تم تفعيل الترخيص", "type": "success", "sticky": False,
                           "message": f"{p.get('customer')} — صالح حتى {p.get('expires')}",
                           "next": {"type": "ir.actions.act_window_close"}}}
