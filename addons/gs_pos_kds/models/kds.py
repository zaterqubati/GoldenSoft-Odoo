# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""Kitchen display on top of Odoo's own preparation records.

Every time a register sends an order to the kitchen, Odoo stores a pos.prep.order with its
pos.prep.line (quantity, cancelled). The kitchen screen reads those records, so it works with
any number of registers and needs no printer.
"""
from datetime import timedelta

from odoo import api, fields, models

STATES = [("new", "جديد"), ("preparing", "قيد التحضير"), ("ready", "جاهز"), ("served", "تم التقديم")]
NEXT = {"new": "preparing", "preparing": "ready", "ready": "served"}
# fields the register must never reset (gs_done may be cleared by the kitchen itself)
GS_DEFAULTS = {"pos.prep.order": {"gs_state": "new"}, "pos.prep.line": {"gs_done": False}}


class GsKitchenStation(models.Model):
    _name = "gs.kitchen.station"
    _description = "Kitchen station"
    _order = "sequence, id"

    name = fields.Char(string="قسم التحضير", required=True)
    sequence = fields.Integer(default=10)
    pos_category_ids = fields.Many2many("pos.category", string="أقسام المنيو",
                                        help="Empty = every dish.")
    config_ids = fields.Many2many("pos.config", string="الكاشيرات", help="Empty = every register.")
    active = fields.Boolean(default=True)


class PosPrepOrder(models.Model):
    _inherit = "pos.prep.order"

    gs_state = fields.Selection(STATES, string="حالة المطبخ", default="new", index=True)
    gs_state_date = fields.Datetime(string="آخر تغيير")

    # The register loads and syncs these records. Keep the kitchen fields out of what it loads,
    # so it never sends them back empty, and never let an empty value overwrite them.
    @api.model
    def _load_pos_data_fields(self, config):
        fields_ = super()._load_pos_data_fields(config)
        if not fields_:
            fields_ = [n for n, f in self._fields.items() if not n.startswith("gs_") and (f.store or n == "id")]
        return [f for f in fields_ if not f.startswith("gs_")]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            for key in GS_DEFAULTS.get(self._name, {}):
                if not vals.get(key):
                    vals.pop(key, None)
        return super().create(vals_list)

    def write(self, vals):
        for key in GS_DEFAULTS.get(self._name, {}):
            if key in vals and not vals[key] and not self.env.context.get("gs_kds"):
                vals = {k: v for k, v in vals.items() if k != key}
        return super().write(vals)

    # ------------------------------------------------------------- screen API
    @api.model
    def gs_kds_tickets(self, station_id=False, hours=12):
        """Tickets for the kitchen screen, oldest first; served ones only the last 10."""
        self.env["gs.license"]._check("شاشة المطبخ")
        station = self.env["gs.kitchen.station"].browse(station_id).exists() if station_id else False
        since = fields.Datetime.now() - timedelta(hours=hours)
        domain = [("create_date", ">=", since), ("pos_order_id", "!=", False)]
        if station and station.config_ids:
            domain.append(("pos_order_id.config_id", "in", station.config_ids.ids))
        active = self.search(domain + [("gs_state", "!=", "served")], order="create_date asc, id asc")
        served = self.search(domain + [("gs_state", "=", "served")], order="gs_state_date desc", limit=10)
        categ_ids = set(station.pos_category_ids.ids) if station and station.pos_category_ids else None
        now = fields.Datetime.now()
        result = []
        for prep in active | served:
            lines = []
            for pl in prep.prep_line_ids.filtered(lambda l: not l.combo_parent_id):
                product = pl.product_id.with_context(display_default_code=False)  # no "[104] " in the kitchen
                if categ_ids is not None and not (set(product.pos_categ_ids.ids) & categ_ids):
                    continue
                pol = pl.pos_order_line_id
                lines.append({
                    "id": pl.id,
                    "name": product.display_name,
                    "qty": pl.quantity - pl.cancelled,
                    "cancelled": pl.cancelled,
                    "note": (pol.note or "") if pol.exists() else "",
                    "attributes": ", ".join(pl.attribute_value_ids.mapped("name")),
                    "combo": [c.product_id.with_context(display_default_code=False).display_name for c in pl.combo_line_ids],
                    "done": pl.gs_done,
                })
            if not lines:
                continue
            order = prep.pos_order_id
            table = order.table_id
            result.append({
                "id": prep.id,
                "state": prep.gs_state or "new",
                "order": order.tracking_number or order.name,
                "table": table.table_number if table else False,
                "floor": table.floor_id.name if table else "",
                "takeaway": bool(getattr(order, "preset_id", False) and not table),
                "preset": order.preset_id.name if "preset_id" in order._fields and order.preset_id else "",
                "waiter": (order.employee_id.name if "employee_id" in order._fields and order.employee_id
                           else order.user_id.name),
                "guests": order.customer_count if "customer_count" in order._fields else 0,
                "note": order.internal_note or "",
                "minutes": int((now - prep.create_date).total_seconds() // 60),
                "lines": lines,
                "all_cancelled": all(l["qty"] <= 0 for l in lines),
            })
        return result

    def gs_kds_next(self):
        for prep in self:
            nxt = NEXT.get(prep.gs_state or "new")
            if nxt:
                prep.write({"gs_state": nxt, "gs_state_date": fields.Datetime.now()})
        return True

    def gs_kds_recall(self):
        self.write({"gs_state": "preparing", "gs_state_date": fields.Datetime.now()})
        return True


class PosPrepLine(models.Model):
    _inherit = "pos.prep.line"

    gs_done = fields.Boolean(string="منتهي")

    # The register loads and syncs these records. Keep the kitchen fields out of what it loads,
    # so it never sends them back empty, and never let an empty value overwrite them.
    @api.model
    def _load_pos_data_fields(self, config):
        fields_ = super()._load_pos_data_fields(config)
        if not fields_:
            fields_ = [n for n, f in self._fields.items() if not n.startswith("gs_") and (f.store or n == "id")]
        return [f for f in fields_ if not f.startswith("gs_")]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            for key in GS_DEFAULTS.get(self._name, {}):
                if not vals.get(key):
                    vals.pop(key, None)
        return super().create(vals_list)

    def write(self, vals):
        for key in GS_DEFAULTS.get(self._name, {}):
            if key in vals and not vals[key] and not self.env.context.get("gs_kds"):
                vals = {k: v for k, v in vals.items() if k != key}
        return super().write(vals)

    def gs_kds_toggle(self):
        for line in self.with_context(gs_kds=True):
            line.gs_done = not line.gs_done
        return True


class PosConfigKds(models.Model):
    _inherit = "pos.config"

    def _gs_kds_category_ids(self):
        """Menu sections whose dishes go to a kitchen screen of this register.
        Odoo shows the register's "Send" button only for sections that have a kitchen printer;
        with a kitchen screen and no printer the waiter could not send anything."""
        self.ensure_one()
        stations = self.env["gs.kitchen.station"].sudo().search([]).filtered(
            lambda s: not s.config_ids or self in s.config_ids)
        if not stations:
            return []
        if any(not s.pos_category_ids for s in stations):
            return self.env["pos.category"].sudo().search([]).ids
        return stations.pos_category_ids.ids

    def _load_pos_data_read(self, records, config):
        read = super()._load_pos_data_read(records, config)
        for rec in read:
            rec["_gs_kds_categ_ids"] = self.browse(rec["id"])._gs_kds_category_ids()
        return read
