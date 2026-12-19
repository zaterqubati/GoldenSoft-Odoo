"""Operation permissions beyond create/read/update/delete: approve, cancel, print, export, close, reopen.

A check runs when a person asks for the operation: the button or method they called over the web
client, JSON-2, XML-RPC or JSON-RPC, a report they open under /report/, an export under /web/export.
The same method called by Odoo itself inside another operation (posting the entries of a POS
session while closing it, posting the move of a payment) is not checked again: the person's
operation was checked once, at the door.
"""
import logging

from odoo import api, models
from odoo.exceptions import AccessError
from odoo.http import request

_logger = logging.getLogger(__name__)


def _rpc_target():
    """(model, method) the current HTTP request asked for, '*' for raw RPC, or None."""
    try:
        if not request or not request.httprequest:
            return None
        path = request.httprequest.path
    except RuntimeError:
        return None
    if path.startswith(("/web/dataset/call_kw", "/web/dataset/call_button")):
        params = request.params or {}
        return params.get("model"), params.get("method")
    if path.startswith("/json/2/"):
        parts = path.split("/")
        return (parts[3], parts[4]) if len(parts) > 4 else None
    if path.startswith(("/xmlrpc", "/jsonrpc")):
        return "*"
    if path.startswith("/report/"):
        return "report"
    if path.startswith("/web/export/"):
        return "export"
    return None


def gs_check_operation(records, operation, method=None):
    """Raise AccessError when the person who asked for `operation` on `records` lacks the permission."""
    target = _rpc_target()
    if target is None:
        return
    if target != "*" and method is not None and target != (records._name, method):
        return
    records.env["res.users"]._gs_require(records._name, operation)


class ResUsersGuard(models.Model):
    _inherit = "res.users"

    @api.model
    def _gs_require(self, model, operation):
        env = self.env
        if env.su:
            return
        user = env.user
        if not user._gs_effective_assignments():
            return          # not managed by Golden Soft roles yet: Odoo's groups decide
        Permission = env["gs.permission"].sudo()
        perm = Permission.search([("code", "=", f"{model}.{operation}")], limit=1)
        if not perm:
            return          # operation not governed on this screen
        roles = user._gs_effective_assignments().role_id
        if roles.permission_line_ids.filtered(lambda l: l.permission_id == perm):
            return
        granting = env["gs.role"].sudo().search([("permission_line_ids.permission_id", "=", perm.id)], limit=4)
        _logger.info("Golden Soft: %s (id=%s) refused %s", user.login, user.id, perm.code)
        names = "، ".join(granting.mapped("name")) or "لا يوجد دور يمنحها حالياً"
        raise AccessError(f"ليست لديك صلاحية «{perm.name}».\n"
                          f"تمنحها الأدوار: {names}.\n"
                          f"اطلبها من مدير النظام. (الكود: {perm.code})")


class AccountMove(models.Model):
    _inherit = "account.move"

    def action_post(self):
        gs_check_operation(self, "approve", "action_post")
        return super().action_post()

    def button_cancel(self):
        gs_check_operation(self, "cancel", "button_cancel")
        return super().button_cancel()

    def button_draft(self):
        gs_check_operation(self, "reopen", "button_draft")
        return super().button_draft()


class AccountPayment(models.Model):
    _inherit = "account.payment"

    def action_post(self):
        gs_check_operation(self, "approve", "action_post")
        return super().action_post()

    def action_cancel(self):
        gs_check_operation(self, "cancel", "action_cancel")
        return super().action_cancel()

    def action_draft(self):
        gs_check_operation(self, "reopen", "action_draft")
        return super().action_draft()


class PosOrder(models.Model):
    _inherit = "pos.order"

    def action_pos_order_cancel(self):
        gs_check_operation(self, "cancel", "action_pos_order_cancel")
        return super().action_pos_order_cancel()


class PosSession(models.Model):
    _inherit = "pos.session"

    def close_session_from_ui(self, *args, **kwargs):
        gs_check_operation(self, "close", "close_session_from_ui")
        return super().close_session_from_ui(*args, **kwargs)


class StockPicking(models.Model):
    _inherit = "stock.picking"

    def button_validate(self):
        gs_check_operation(self, "approve", "button_validate")
        return super().button_validate()

    def action_cancel(self):
        gs_check_operation(self, "cancel", "action_cancel")
        return super().action_cancel()


class Base(models.AbstractModel):
    _inherit = "base"

    def export_data(self, fields_to_export):
        target = _rpc_target()
        if target in ("export", "*") or target == (self._name, "export_data"):
            self.env["res.users"]._gs_require(self._name, "export")
        return super().export_data(fields_to_export)


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    def _gs_check_print(self, report_ref):
        if _rpc_target() in ("report", "*"):
            report = self._get_report(report_ref)
            if report.model:
                self.env["res.users"]._gs_require(report.model, "print")

    def _render_qweb_pdf(self, report_ref, res_ids=None, data=None):
        self._gs_check_print(report_ref)
        return super()._render_qweb_pdf(report_ref, res_ids=res_ids, data=data)

    def _render_qweb_html(self, report_ref, docids, data=None):
        self._gs_check_print(report_ref)
        return super()._render_qweb_html(report_ref, docids, data=data)

    def _render_qweb_text(self, report_ref, docids, data=None):
        self._gs_check_print(report_ref)
        return super()._render_qweb_text(report_ref, docids, data=data)
