# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Golden Soft license keys.

A key is  GS1.<payload>.<signature>  (base64url). The payload is JSON:
  {"customer": str, "db_uuid": str, "expires": "YYYY-MM-DD", "terminals": int, "issued": "YYYY-MM-DD"}
signed with Golden Soft's Ed25519 private key. Only the public key is in this module.
"""
import base64
import json
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError

PUBLIC_KEY_B64 = "9fb8raz0IPW/2usNKAZMRjylPlYsUYzOxQyRvuQpzmw="
PREFIX = "GS1"
TRIAL_DAYS = 14
GRACE_DAYS = 7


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


def _b64d(text):
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


class GsLicense(models.AbstractModel):
    _name = "gs.license"
    _description = "Golden Soft license"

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

    # -------------------------------------------------------------- status
    @api.model
    def _status(self):
        """state: valid, grace, trial, expired, trial_over, invalid, other_db"""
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
            expires = fields.Date.to_date(p["expires"])
            info = {"customer": p.get("customer"), "expires": expires,
                    "terminals": int(p.get("terminals") or 0), "days_left": (expires - today).days}
            if today <= expires:
                return {"state": "valid", **info}
            if today <= expires + timedelta(days=GRACE_DAYS):
                return {"state": "grace", **info,
                        "message": f"انتهى الترخيص في {expires}. يتوقف النظام بعد {GRACE_DAYS} أيام من الانتهاء."}
            return {"state": "expired", **info, "message": f"انتهى الترخيص في {expires}."}
        start = fields.Date.to_date(get_param(self.env, "gs_license.trial_start") or today)
        end = start + timedelta(days=TRIAL_DAYS)
        if today <= end:
            return {"state": "trial", "expires": end, "days_left": (end - today).days, "terminals": 1,
                    "message": f"نسخة تجريبية حتى {end}."}
        return {"state": "trial_over", "expires": end, "message": f"انتهت الفترة التجريبية في {end}."}

    @api.model
    def _check(self, feature="", terminals_in_use=0):
        """Raises when the Golden Soft modules may not be used now."""
        status = self._status()
        if status["state"] not in ("valid", "grace", "trial"):
            contact = get_param(self.env, "gs_license.contact", "Golden Soft")
            raise UserError(f"{status.get('message', '')}\nلا يمكن {feature or 'المتابعة'} بدون ترخيص ساري.\n"
                            f"رقم قاعدة البيانات: {self._db_uuid()}\nللتجديد تواصل مع: {contact}")
        allowed = status.get("terminals") or 0
        if terminals_in_use and allowed and terminals_in_use > allowed:
            raise UserError(f"الترخيص يسمح بـ {allowed} كاشير، وعدد الكاشيرات المستخدمة {terminals_in_use}.\n"
                            "أوقف أحد الكاشيرات أو اطلب ترخيصاً لعدد أكبر.")
        return status

    @api.model
    def _set_key(self, key):
        payload = self._decode(key)
        if payload.get("db_uuid") != self._db_uuid():
            raise UserError("هذا المفتاح صادر لقاعدة بيانات أخرى.\n"
                            f"رقم قاعدة البيانات هذه: {self._db_uuid()}")
        set_param(self.env, "gs_license.key", key.strip())
        return payload


class GsLicenseWizard(models.TransientModel):
    _name = "gs.license.wizard"
    _description = "Golden Soft license screen"

    db_uuid = fields.Char(string="رقم قاعدة البيانات", readonly=True,
                          default=lambda self: self.env["gs.license"]._db_uuid())
    key = fields.Text(string="مفتاح الترخيص الجديد")
    state = fields.Char(string="الحالة", readonly=True, compute="_compute_info")
    customer = fields.Char(string="العميل", readonly=True, compute="_compute_info")
    expires = fields.Date(string="صالح حتى", readonly=True, compute="_compute_info")
    terminals = fields.Integer(string="عدد الكاشيرات", readonly=True, compute="_compute_info")
    message = fields.Char(string="ملاحظة", readonly=True, compute="_compute_info")

    STATES = {"valid": "ساري", "grace": "منتهي (فترة سماح)", "trial": "تجريبي", "expired": "منتهي",
              "trial_over": "انتهت التجربة", "invalid": "غير صالح", "other_db": "لقاعدة أخرى"}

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
