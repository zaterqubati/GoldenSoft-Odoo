"""Register rules enforced when the register sends an order to the server.

The register runs in a browser: what its screen hides can still be sent by hand. Every rule below
is checked again here, on every order the register saves, and a breach refuses the whole save.
A supervisor's approval is a short-lived token the server issues after checking the supervisor's
PIN itself; the order that needs it consumes it.
"""
from datetime import timedelta

import psycopg2

from odoo import SUPERUSER_ID, Command, api, fields, models
from odoo.exceptions import UserError
from odoo.tools import mute_logger

ACTIONS = [("discount", "خصم أعلى من الحد"), ("price", "تعديل السعر"),
           ("cancel", "إلغاء طلب أُرسل للمطبخ"), ("remove", "حذف صنف أُرسل للمطبخ")]
LABEL = dict(ACTIONS)
EVENTS = ACTIONS + [("approved", "اعتماد مشرف"), ("refused", "رفض"), ("pin_failed", "رقم سري خاطئ")]
TOKEN_MINUTES = 10
PIN_TRIES, PIN_WINDOW_MINUTES = 5, 15


class GsPosAuthorization(models.Model):
    _name = "gs.pos.authorization"
    _description = "Supervisor approval on the register"
    _order = "id desc"

    session_id = fields.Many2one("pos.session", required=True, index=True, readonly=True)
    order_uuid = fields.Char(required=True, index=True, readonly=True)
    action = fields.Selection(ACTIONS, required=True, readonly=True)
    value = fields.Float("حتى نسبة خصم", readonly=True)
    supervisor_id = fields.Many2one("hr.employee", "المشرف", readonly=True)
    expires_at = fields.Datetime(readonly=True)
    used_at = fields.Datetime(readonly=True)


class GsPosEvent(models.Model):
    """Every discount, price change, cancellation and removal, and every approval or refusal."""
    _name = "gs.pos.event"
    _description = "Register event"
    _inherit = ["gs.uuid.mixin"]
    _order = "id desc"

    session_id = fields.Many2one("pos.session", "الوردية", readonly=True, index=True)
    config_id = fields.Many2one(related="session_id.config_id", store=True, string="الكاشير")
    company_id = fields.Many2one(related="session_id.config_id.company_id", store=True)
    order_uuid = fields.Char(readonly=True, index=True)
    order_ref = fields.Char("الطلب", readonly=True)
    action = fields.Selection(EVENTS, "العملية", readonly=True)
    employee_id = fields.Many2one("hr.employee", "الموظف", readonly=True)
    supervisor_id = fields.Many2one("hr.employee", "المشرف", readonly=True)
    user_id = fields.Many2one("res.users", "حساب الكاشير", readonly=True, default=lambda s: s.env.user)
    product_id = fields.Many2one("product.product", "الصنف", readonly=True)
    value_before = fields.Float("قبل", readonly=True)
    value_after = fields.Float("بعد", readonly=True)
    detail = fields.Char("التفاصيل", readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        events = super().create(vals_list)
        labels = dict(EVENTS)
        self.env["gs.audit.log"].gs_log([{
            "model": "pos.order", "action": "register", "user_id": e.user_id.id, "login": e.user_id.login, "is_sensitive": e.action in ("refused", "pin_failed", "approved"),
            "record_name": e.order_ref or e.order_uuid, "company_id": e.company_id.id,
            "detail": "، ".join(x for x in (labels.get(e.action), e.product_id.display_name, e.detail,
                                            e.employee_id.name and f"الموظف {e.employee_id.name}",
                                            e.supervisor_id.name and f"المشرف {e.supervisor_id.name}") if x),
            "old_values": {"value": e.value_before} if e.value_before else None,
            "new_values": {"value": e.value_after} if e.value_after else None,
        } for e in events])
        return events

    def write(self, vals):
        raise UserError("سجل عمليات الكاشير لا يُعدَّل.")

    def unlink(self):
        raise UserError("سجل عمليات الكاشير لا يُحذف.")


def _log_kept(env, vals_list):
    """Refusals and wrong PINs are written in their own transaction: the error that follows rolls
    back the request, and the log (and the PIN lockout that counts it) must survive it."""
    try:
        with mute_logger("odoo.sql_db"), env.registry.cursor() as cr:
            api.Environment(cr, SUPERUSER_ID, {"gs_audit_nowait": True})["gs.pos.event"].create(vals_list)
    except psycopg2.IntegrityError:
        # the session itself is not committed yet (opened in this same transaction): log here
        env["gs.pos.event"].sudo().create(vals_list)


class PosSession(models.Model):
    _inherit = "pos.session"

    def gs_pos_authorize(self, order_uuid, action, pin, value=0.0):
        """Called from the register: the supervisor typed their PIN for `action` on this order."""
        self.ensure_one()
        self.check_access("read")
        if action not in LABEL:
            raise UserError("عملية غير معروفة.")
        Event = self.env["gs.pos.event"].sudo()
        since = fields.Datetime.now() - timedelta(minutes=PIN_WINDOW_MINUTES)
        if Event.search_count([("session_id", "=", self.id), ("action", "=", "pin_failed"),
                               ("create_date", ">=", since)]) >= PIN_TRIES:
            raise UserError(f"أُوقف اعتماد المشرف {PIN_WINDOW_MINUTES} دقيقة بعد {PIN_TRIES} محاولات خاطئة.")
        config = self.config_id
        candidates = self.env["hr.employee"].sudo().search(
            config._employee_domain(config.current_user_id.id) + [("pin", "=", str(pin or "")), ("pin", "!=", False)])
        supervisor = next((emp for emp in candidates if _may(emp, config, action, value)), None)
        log = {"session_id": self.id, "order_uuid": order_uuid, "value_after": value,
               "detail": LABEL[action]}
        if not supervisor:
            _log_kept(self.env, [dict(log, action="pin_failed" if not candidates else "refused",
                                      supervisor_id=candidates[:1].id, user_id=self.env.uid)])
            raise UserError("رقم سري خاطئ، أو المشرف لا يملك هذه الصلاحية.")
        self.env["gs.pos.authorization"].sudo().create({
            "session_id": self.id, "order_uuid": order_uuid, "action": action, "value": value,
            "supervisor_id": supervisor.id,
            "expires_at": fields.Datetime.now() + timedelta(minutes=TOKEN_MINUTES)})
        Event.create(dict(log, action="approved", supervisor_id=supervisor.id))
        return {"supervisor": supervisor.name, "minutes": TOKEN_MINUTES}


def _may(employee, config, action, value):
    rights = employee._gs_pos_rights()
    if rights is None:      # employee without a Golden Soft role: a manager of this register may approve
        return employee in config.manager_employee_ids or bool(
            employee.user_id and employee.user_id.has_group("point_of_sale.group_pos_manager"))
    if action == "discount":
        return rights["discount"] >= value
    return rights[action]


def _takes_payment(order, existing):
    """Does this save add a payment or close the order as paid?"""
    for cmd in order.get("payment_ids") or []:
        if isinstance(cmd, (list, tuple)) and cmd and cmd[0] in (Command.CREATE, Command.UPDATE):
            vals = cmd[2] if len(cmd) > 2 and isinstance(cmd[2], dict) else {}
            if vals.get("payment_status") != "cancelled":
                return True
    if order.get("state") in ("paid", "done", "invoiced"):
        return not (existing and existing.state in ("paid", "done", "invoiced"))
    return False


class PosSessionCash(models.Model):
    _inherit = "pos.session"

    def try_cash_in_out(self, _type, amount, reason, partner_id, **kwargs):
        employee = self.env["hr.employee"].browse(kwargs.get("employee_id") or 0).exists().sudo()
        if employee and not employee._gs_pos_can_pay():
            _log_kept(self.env, [{"session_id": self.id, "employee_id": employee.id, "user_id": self.env.uid,
                                  "action": "refused", "detail": "إيداع أو سحب نقدي بلا صلاحية"}])
            raise UserError(f"الموظف «{employee.name}» لا يملك صلاحية إيداع أو سحب النقد.")
        return super().try_cash_in_out(_type, amount, reason, partner_id, **kwargs)


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _process_order(self, order, existing_order):
        self._gs_check_register(order, existing_order)
        return super()._process_order(order, existing_order)

    @api.model
    def _gs_check_register(self, order, existing):
        if self.env.su and not self.env.context.get("gs_pos_check_su"):
            return
        session = self.env["pos.session"].browse(order.get("session_id")).exists()
        employee = self.env["hr.employee"].browse(order.get("employee_id") or 0).exists().sudo()
        if not session or not employee:
            return
        rights = employee._gs_pos_rights()
        if rights is None:
            return
        config = session.config_id
        Event = self.env["gs.pos.event"].sudo()
        base = {"session_id": session.id, "order_uuid": order.get("uuid"), "employee_id": employee.id,
                "user_id": self.env.uid,
                "order_ref": order.get("pos_reference") or order.get("name")}

        allowed = self.env["hr.employee"].sudo().search(config._employee_domain(config.current_user_id.id))
        if employee not in allowed:
            _log_kept(self.env, [dict(base, action="refused", detail="موظف غير مسموح له بهذا الكاشير")])
            raise UserError(f"الموظف «{employee.name}» غير مسموح له بالعمل على هذا الكاشير.")
        table = self.env["restaurant.table"].browse(order.get("table_id") or 0).exists()
        if table and employee.gs_pos_floor_ids and table.floor_id not in employee.gs_pos_floor_ids:
            _log_kept(self.env, [dict(base, action="refused", detail=f"طاولة خارج صالاته: {table.table_number}")])
            raise UserError(f"الطاولة في «{table.floor_id.name}»، وهي خارج الصالات المسموحة للموظف «{employee.name}».")

        if not rights["pay"] and _takes_payment(order, existing):
            _log_kept(self.env, [dict(base, action="refused", detail="قبض بلا صلاحية")])
            raise UserError(f"الموظف «{employee.name}» لا يملك صلاحية القبض.\n"
                            "أرسل الطلب للمطبخ، والكاشير يقبضه.")

        needs, logs = {}, []
        lines = existing.lines if existing else self.env["pos.order.line"]
        by_id = {line.id: line for line in lines}
        by_uuid = {line.uuid: line for line in lines}
        new_qty = {line.id: line.qty for line in lines}
        pricelist = self.env["product.pricelist"].browse(order.get("pricelist_id") or 0).exists() or config.pricelist_id
        for cmd in order.get("lines") or []:
            if not isinstance(cmd, (list, tuple)) or not cmd:
                continue
            if cmd[0] in (Command.DELETE, Command.UNLINK) and len(cmd) > 1:
                new_qty[cmd[1]] = 0.0
                continue
            if cmd[0] not in (Command.CREATE, Command.UPDATE) or len(cmd) < 3:
                continue
            vals = cmd[2] or {}
            old = by_id.get(cmd[1]) if cmd[0] == Command.UPDATE else by_uuid.get(vals.get("uuid"))
            if old and "qty" in vals:
                new_qty[old.id] = vals["qty"]
            product = self.env["product.product"].browse(vals.get("product_id") or 0).exists() or (old and old.product_id)
            qty = vals.get("qty", old.qty if old else 1.0)
            if "discount" in vals:
                discount = vals["discount"] or 0.0
                before = old.discount if old else 0.0
                if discount > rights["discount"] + 1e-6:
                    needs["discount"] = max(needs.get("discount", 0.0), discount)
                if discount and abs(discount - before) > 1e-6:
                    logs.append(dict(base, action="discount", product_id=product.id if product else False,
                                     value_before=before, value_after=discount))
            if "price_unit" in vals and product and qty > 0 and not (
                    vals.get("combo_parent_id") or vals.get("combo_line_ids") or vals.get("attribute_value_ids")
                    or vals.get("refunded_orderline_id") or (old and (old.combo_parent_id or old.combo_line_ids))
                    # an offer's reward line (gs_promotions checks its days and hours)
                    or vals.get("is_reward_line") or (old and getattr(old, "is_reward_line", False))):
                expected = pricelist._get_product_price(product, qty or 1.0) if pricelist else product.lst_price
                if abs((vals["price_unit"] or 0.0) - expected) > max(0.01, config.currency_id.rounding):
                    if not rights["price"]:
                        needs["price"] = 0.0
                    if not old or abs(old.price_unit - vals["price_unit"]) > 0.001:
                        logs.append(dict(base, action="price", product_id=product.id,
                                         value_before=expected, value_after=vals["price_unit"]))
        for line in lines:
            sent = sum(pl.quantity - pl.cancelled for pl in line.sudo().prep_line_ids)
            if sent > 1e-6 and new_qty.get(line.id, line.qty) < sent - 1e-6:
                if not rights["remove"]:
                    needs["remove"] = 0.0
                logs.append(dict(base, action="remove", product_id=line.product_id.id,
                                 value_before=sent, value_after=new_qty.get(line.id, line.qty)))
        if existing and order.get("state") == "cancel" and existing.state != "cancel" and existing.sudo().prep_order_ids:
            if not rights["cancel"]:
                needs["cancel"] = 0.0
            logs.append(dict(base, action="cancel", detail="إلغاء طلب أُرسل للمطبخ"))

        Auth = self.env["gs.pos.authorization"].sudo()
        now = fields.Datetime.now()
        missing = []
        approvers = {}
        for action, value in needs.items():
            auth = Auth.search([("order_uuid", "=", order.get("uuid")), ("action", "=", action),
                                ("used_at", "=", False), ("expires_at", ">", now), ("value", ">=", value - 1e-6)],
                               order="id desc", limit=1)
            if auth:
                auth.used_at = now
                approvers[action] = auth.supervisor_id.id
            else:
                missing.append(action)
        if missing:
            _log_kept(self.env, [dict(base, action="refused", detail=LABEL[a]) for a in missing])
            names = "، ".join(LABEL[a] for a in missing)
            limit = f" (حدّك {rights['discount']:g}%)" if "discount" in missing else ""
            raise UserError(f"يحتاج اعتماد مشرف: {names}{limit}.\n"
                            "اطلب من المشرف زر «اعتماد مشرف» ورقمه السري، ثم أعد المحاولة.")
        for log in logs:
            log["supervisor_id"] = approvers.get(log["action"])
        if logs:
            Event.create(logs)
