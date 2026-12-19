# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
from datetime import timedelta

from odoo import api, fields, models
from odoo.exceptions import ValidationError

ACTIVE = ("confirmed", "arrived")


class GsTableReservation(models.Model):
    _name = "gs.table.reservation"
    _description = "Table reservation"
    _order = "date_start"

    name = fields.Char("اسم العميل", required=True)
    phone = fields.Char("الجوال")
    partner_id = fields.Many2one("res.partner", "العميل")
    date_start = fields.Datetime("الموعد", required=True, default=lambda s: fields.Datetime.now().replace(minute=0, second=0) + timedelta(hours=1))
    duration = fields.Float("المدة (ساعات)", default=2.0)
    date_end = fields.Datetime("ينتهي", compute="_compute_end", store=True)
    guests = fields.Integer("عدد الأشخاص", default=2)
    floor_id = fields.Many2one("restaurant.floor", "الصالة")
    table_id = fields.Many2one("restaurant.table", "الطاولة", domain="[('floor_id', '=?', floor_id)]")
    state = fields.Selection([("confirmed", "مؤكد"), ("arrived", "حضر"), ("done", "انتهى"),
                              ("cancelled", "ملغي"), ("no_show", "لم يحضر")], default="confirmed", string="الحالة")
    note = fields.Text("ملاحظات")
    company_id = fields.Many2one("res.company", default=lambda s: s.env.company)
    color = fields.Integer(compute="_compute_color")

    @api.depends("date_start", "duration")
    def _compute_end(self):
        for r in self:
            r.date_end = r.date_start + timedelta(hours=r.duration or 2.0) if r.date_start else False

    def _compute_color(self):
        colors = {"confirmed": 4, "arrived": 10, "done": 0, "cancelled": 1, "no_show": 2}
        for r in self:
            r.color = colors.get(r.state, 0)

    @api.onchange("table_id")
    def _onchange_table(self):
        if self.table_id:
            self.floor_id = self.table_id.floor_id

    @api.onchange("partner_id")
    def _onchange_partner(self):
        if self.partner_id:
            self.name = self.partner_id.name
            self.phone = self.partner_id.phone

    @api.constrains("table_id", "date_start", "duration", "state", "guests")
    def _check_overlap(self):
        for r in self.filtered(lambda r: r.table_id and r.state in ACTIVE):
            clash = self.search([("id", "!=", r.id), ("table_id", "=", r.table_id.id), ("state", "in", ACTIVE),
                                 ("date_start", "<", r.date_end), ("date_end", ">", r.date_start)], limit=1)
            if clash:
                raise ValidationError(f"الطاولة {r.table_id.table_number} محجوزة في هذا الوقت باسم {clash.name} "
                                      f"({fields.Datetime.context_timestamp(self, clash.date_start):%H:%M}).")
            if r.table_id.seats and r.guests > r.table_id.seats * 2:
                raise ValidationError(f"عدد الأشخاص ({r.guests}) كبير على الطاولة {r.table_id.table_number}.")

    def action_arrived(self):
        self.write({"state": "arrived"})

    def action_done(self):
        self.write({"state": "done"})

    def action_cancel(self):
        self.write({"state": "cancelled"})

    def action_no_show(self):
        self.write({"state": "no_show"})

    @api.model
    def gs_pos_upcoming(self, config_id, hours_ahead=3):
        """{table_id: {"time", "name", "guests", "now"}} for reservations happening now or soon."""
        if not self.env["gs.license"]._status()["state"] in ("valid", "grace", "trial"):
            return {}
        config = self.env["pos.config"].browse(config_id).exists()
        now = fields.Datetime.now()
        res = self.search([("state", "in", ACTIVE), ("table_id.floor_id", "in", config.floor_ids.ids),
                           ("date_end", ">", now), ("date_start", "<", now + timedelta(hours=hours_ahead))])
        out = {}
        for r in res:
            local = fields.Datetime.context_timestamp(self, r.date_start)
            out.setdefault(str(r.table_id.id), {"time": local.strftime("%H:%M"), "name": r.name,
                                                "start": fields.Datetime.to_string(r.date_start),   # UTC
                                                "guests": r.guests, "now": r.date_start <= now})
        return out
