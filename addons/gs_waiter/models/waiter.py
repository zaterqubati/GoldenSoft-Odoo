# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Waiters' phones.

A manager adds a device and gets a 6-digit pairing code (30 minutes). The phone app sends the code
once and receives a long secret; from then on it signs in with that secret (credential type
"gs_waiter") and opens the register, where the waiter picks his name and types his PIN. The device
has its own user with the waiter role, so it can do nothing a waiter cannot.
"""
import hashlib
import hmac
import secrets
import socket
import uuid
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import AccessDenied

PAIR_MINUTES = 30


def _hash(value):
    return hashlib.sha256((value or "").encode()).hexdigest()


class GsWaiterDevice(models.Model):
    _name = "gs.waiter.device"
    _description = "جهاز نادل"
    _order = "name"

    name = fields.Char("اسم الجهاز", required=True)
    config_id = fields.Many2one(
        "pos.config", "الكاشير", required=True, domain=[("module_pos_restaurant", "=", True)],
        default=lambda self: self.env["pos.config"].search([("module_pos_restaurant", "=", True)], limit=1))
    company_id = fields.Many2one(related="config_id.company_id", store=True)
    user_id = fields.Many2one("res.users", "مستخدم الجهاز", readonly=True, ondelete="restrict", copy=False)
    active = fields.Boolean(default=True)
    pair_code = fields.Char("رمز الربط", readonly=True, copy=False)
    pair_until = fields.Datetime("صالح حتى", readonly=True, copy=False)
    token_hash = fields.Char(copy=False, groups="base.group_system")
    paired_at = fields.Datetime("تاريخ الربط", readonly=True, copy=False)
    last_seen = fields.Datetime("آخر استخدام", readonly=True, copy=False)
    state = fields.Selection([("new", "بانتظار الربط"), ("paired", "مربوط")], "الحالة", compute="_compute_state")
    server_hint = fields.Char("عنوان الخادم في التطبيق", compute="_compute_server_hint")

    def _compute_state(self):
        for rec in self:
            rec.state = "paired" if rec.paired_at else "new"

    def _compute_server_hint(self):
        port = self.env["ir.config_parameter"].sudo().get_str("web.base.url") or ""
        port = port.rsplit(":", 1)[-1] if port.count(":") == 2 else "8069"
        try:
            ips = [ip for ip in socket.gethostbyname_ex(socket.gethostname())[2] if not ip.startswith("127.")]
        except OSError:
            ips = []
        hint = "  أو  ".join(f"http://{ip}:{port}" for ip in ips[:3]) or "عنوان هذا الحاسوب في الشبكة"
        for rec in self:
            rec.server_hint = hint

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for rec in records:
            rec._gs_make_user()
            rec.action_pair_code()
        return records

    def _gs_make_user(self):
        """The device's own user: the waiter role only, in the register's company."""
        self.ensure_one()
        company = self.config_id.company_id
        user = self.env["res.users"].sudo().with_context(no_reset_password=True).create({
            "name": f"جهاز نادل: {self.name}",
            "login": f"gs-waiter-{uuid.uuid4().hex[:12]}",
            "password": secrets.token_urlsafe(24),
            "company_id": company.id,
            "company_ids": [(6, 0, company.ids)],
            "lang": self.env.user.lang or "ar_001",
        })
        self.env["gs.user.role"].sudo().create({
            "user_id": user.id, "role_id": self.env.ref("gs_access.role_waiter").id,
            "company_ids": [(6, 0, company.ids)],
        })
        self.sudo().user_id = user

    def action_pair_code(self):
        """A new 6-digit code; the phone paired before stops working until it is paired again."""
        for rec in self.sudo():
            rec.write({"pair_code": f"{secrets.randbelow(10 ** 6):06d}",
                       "pair_until": fields.Datetime.now() + timedelta(minutes=PAIR_MINUTES),
                       "token_hash": False, "paired_at": False})
            rec.user_id.action_gs_logout_everywhere()
        return True

    def action_unpair(self):
        for rec in self.sudo():
            rec.write({"pair_code": False, "pair_until": False, "token_hash": False, "paired_at": False})
            rec.user_id.action_gs_logout_everywhere()
        return True

    def write(self, vals):
        res = super().write(vals)
        if "active" in vals:
            self.sudo().user_id.write({"active": vals["active"]})
            if not vals["active"]:
                self.action_unpair()
        return res

    # --------------------------------------------------------------- phone
    @api.model
    def _gs_pair(self, code):
        code = (code or "").strip()
        if len(code) != 6 or not code.isdigit():
            raise AccessDenied()
        device = self.sudo().search([("pair_code", "=", code), ("pair_until", ">=", fields.Datetime.now())], limit=1)
        if not device:
            raise AccessDenied()
        token = secrets.token_urlsafe(32)
        device.write({"token_hash": _hash(token), "pair_code": False, "pair_until": False,
                      "paired_at": fields.Datetime.now(), "last_seen": fields.Datetime.now()})
        return {"login": device.user_id.login, "token": token, "device": device.name,
                "restaurant": device.config_id.company_id.name, "config_id": device.config_id.id}

    @api.model
    def _gs_device(self, login, token):
        """The paired device for this login and secret, or nothing."""
        if not login or not token:
            return self.browse()
        device = self.sudo().search([("user_id.login", "=", login)], limit=1)
        if device and device.token_hash and hmac.compare_digest(device.token_hash, _hash(token)):
            return device
        return self.browse()


class ResUsers(models.Model):
    _inherit = "res.users"

    def _check_credentials(self, credential, env):
        if credential.get("type") != "gs_waiter":
            return super()._check_credentials(credential, env)
        device = self.env["gs.waiter.device"]._gs_device(self.env.user.login, credential.get("token"))
        if not device or device.user_id != self.env.user:
            raise AccessDenied()
        device.sudo().last_seen = fields.Datetime.now()
        return {"uid": self.env.user.id, "auth_method": "gs_waiter", "mfa": "skip"}


class PosPrepOrder(models.Model):
    _inherit = "pos.prep.order"

    def write(self, vals):
        res = super().write(vals)
        if vals.get("gs_state") == "ready":
            for prep in self:
                order = prep.pos_order_id
                if order and order.config_id:
                    order.config_id._notify("GS_KITCHEN_READY", {
                        "order_id": order.id,
                        "order": order.tracking_number or order.pos_reference or order.name,
                        "table": order.table_id.table_number if "table_id" in order._fields and order.table_id else False,
                        "floor": order.table_id.floor_id.name if "table_id" in order._fields and order.table_id else False,
                        "employee_id": order.employee_id.id if "employee_id" in order._fields else False,
                    })
        return res
