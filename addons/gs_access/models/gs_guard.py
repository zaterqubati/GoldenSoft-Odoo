"""Operation permissions beyond create/read/update/delete: approve, cancel, print, export, close, reopen.

A check runs when a person asks for the operation: the button or method they called over the web
client, JSON-2, XML-RPC or JSON-RPC, a report they open under /report/, an export under /web/export.
The same method called by Odoo itself inside another operation (posting the entries of a POS
session while closing it, posting the move of a payment) is not checked again: the person's
operation was checked once, at the door.
"""
import logging

from odoo import api, fields, models
from odoo.exceptions import AccessError
from odoo.http import request

from .gs_sod import gs_sod_check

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
    if operation in ("approve", "cancel", "reopen", "close") and records:
        records.env["gs.audit.log"].gs_log([{
            "model": r._name, "res_id": r.id, "record_name": r.display_name, "action": operation,
            "screen": records.env["ir.model"]._get(r._name).name, "is_sensitive": True,
            "company_id": r.company_id.id if "company_id" in r._fields and r.company_id else None,
        } for r in records])


class ResUsersGuard(models.Model):
    _inherit = "res.users"

    @api.model
    def _gs_require(self, model, operation):
        env = self.env
        if env.su:
            return
        user = env.user
        if not user._gs_effective_assignments():
            return          # not managed by GOLDEN ERP roles yet: Odoo's groups decide
        Permission = env["gs.permission"].sudo()
        perm = Permission.search([("code", "=", f"{model}.{operation}")], limit=1)
        if not perm:
            return          # operation not governed on this screen
        roles = user._gs_effective_assignments().role_id
        if roles.permission_line_ids.filtered(lambda l: l.permission_id == perm):
            return
        if perm.generated and not roles.permission_line_ids.filtered(lambda l: l.permission_id.model == perm.model):
            return          # a screen added from the menus that none of the user's roles lists yet
        granting = env["gs.role"].sudo().search([("permission_line_ids.permission_id", "=", perm.id)], limit=4)
        _logger.info("GOLDEN ERP: %s (id=%s) refused %s", user.login, user.id, perm.code)
        env["gs.audit.log"].gs_log_kept({"action": "denied", "model": model, "is_sensitive": True,
                                         "detail": f"{perm.name} ({perm.code})"})
        names = "، ".join(granting.mapped("name")) or "لا يوجد دور يمنحها حالياً"
        raise AccessError(f"ليست لديك صلاحية «{perm.name}».\n"
                          f"تمنحها الأدوار: {names}.\n"
                          f"اطلبها من مدير النظام. (الكود: {perm.code})")


def _person_asked(records, method):
    target = _rpc_target()
    return target == "*" or target == (records._name, method)


class AccountMove(models.Model):
    _inherit = ["account.move", "gs.approval.mixin"]
    _name = "account.move"

    def action_post(self):
        gs_check_operation(self, "approve", "action_post")
        if _person_asked(self, "action_post"):
            manual = self.filtered(lambda m: m.move_type == "entry" and not m.origin_payment_id
                                   and not m.statement_line_id and m.journal_id.type == "general")
            gs_sod_check(manual, "manual_entry", lambda m: m.create_uid, lambda m: m.amount_total_signed, "القيد اليدوي")
        return super().action_post()

    def button_cancel(self):
        gs_check_operation(self, "cancel", "button_cancel")
        return super().button_cancel()

    def button_draft(self):
        gs_check_operation(self, "reopen", "button_draft")
        return super().button_draft()


class AccountPayment(models.Model):
    _inherit = ["account.payment", "gs.approval.mixin"]
    _name = "account.payment"

    def action_post(self):
        gs_check_operation(self, "approve", "action_post")
        if _person_asked(self, "action_post"):
            gs_sod_check(self.filtered(lambda p: p.payment_type == "outbound"), "payment_out",
                         lambda p: p.create_uid, lambda p: p.amount_company_currency_signed or p.amount, "سند الصرف")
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


class StockQuant(models.Model):
    _inherit = "stock.quant"

    gs_counted_by_id = fields.Many2one("res.users", "عدّه", readonly=True, copy=False)

    @api.model
    def _get_inventory_fields_create(self):
        return super()._get_inventory_fields_create() + ["gs_counted_by_id"]

    @api.model
    def _get_inventory_fields_write(self):
        return super()._get_inventory_fields_write() + ["gs_counted_by_id"]

    def write(self, vals):
        if "inventory_quantity" in vals and not self.env.su:
            vals = dict(vals, gs_counted_by_id=self.env.uid)
        return super().write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        if not self.env.su:
            vals_list = [dict(v, gs_counted_by_id=self.env.uid) if "inventory_quantity" in v else v for v in vals_list]
        return super().create(vals_list)

    def action_apply_inventory(self, *args, **kwargs):
        gs_check_operation(self, "approve", "action_apply_inventory")
        if _person_asked(self, "action_apply_inventory"):
            gs_sod_check(self.filtered("inventory_quantity_set"), "inventory",
                         lambda q: q.gs_counted_by_id or q.write_uid,
                         lambda q: q.inventory_diff_quantity * q.product_id.standard_price or 1, "فرق الجرد")
        return super().action_apply_inventory(*args, **kwargs)


class Base(models.AbstractModel):
    _inherit = "base"

    def export_data(self, fields_to_export):
        target = _rpc_target()
        if target in ("export", "*") or target == (self._name, "export_data"):
            self.env["res.users"]._gs_require(self._name, "export")
            self.env["gs.audit.log"].gs_log({"model": self._name, "action": "export",
                                             "detail": f"{len(self)} سجل: {', '.join(fields_to_export)[:180]}"})
        return super().export_data(fields_to_export)


class IrActionsReport(models.Model):
    _inherit = "ir.actions.report"

    def _gs_check_print(self, report_ref, ids=None):
        if _rpc_target() in ("report", "*") and not self.env.context.get("gs_print_checked"):
            report = self._get_report(report_ref)
            if report.model:
                self.env["res.users"]._gs_require(report.model, "print")
                self.env["gs.audit.log"].gs_log({"model": report.model, "action": "print",
                                                 "res_id": (ids or [0])[0] if len(ids or []) == 1 else 0,
                                                 "detail": f"{report.name}: {list(ids or [])[:20]}"})
                return self.with_context(gs_print_checked=True)
        return self

    def _render_qweb_pdf(self, report_ref, res_ids=None, data=None):
        self = self._gs_check_print(report_ref, res_ids)
        return super(IrActionsReport, self)._render_qweb_pdf(report_ref, res_ids=res_ids, data=data)

    def _render_qweb_html(self, report_ref, docids, data=None):
        self = self._gs_check_print(report_ref, docids)
        return super(IrActionsReport, self)._render_qweb_html(report_ref, docids, data=data)

    def _render_qweb_text(self, report_ref, docids, data=None):
        self = self._gs_check_print(report_ref, docids)
        return super(IrActionsReport, self)._render_qweb_text(report_ref, docids, data=data)
