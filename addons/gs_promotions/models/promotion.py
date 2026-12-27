# Copyright GOLDEN ERP. Proprietary module.
"""Offers that work only on some days and hours (happy hour).

Odoo's own offers have a first and a last day. GOLDEN ERP adds the days of the week and the
hours, checked in the register (offer shown or not) and on the server (points, and any reward
line sent outside its hours is refused)."""
from datetime import datetime

import pytz

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

# Python's weekday(): Monday = 0
DAYS = [("gs_mon", "الاثنين"), ("gs_tue", "الثلاثاء"), ("gs_wed", "الأربعاء"), ("gs_thu", "الخميس"),
        ("gs_fri", "الجمعة"), ("gs_sat", "السبت"), ("gs_sun", "الأحد")]
GS_FIELDS = ["gs_hours", "gs_hour_from", "gs_hour_to"] + [d for d, _ in DAYS]


class LoyaltyProgram(models.Model):
    _inherit = "loyalty.program"

    gs_hours = fields.Boolean("في أيام وساعات محددة",
                              help="مثلاً كل خميس وجمعة من 3 إلى 6 عصراً. خارجها لا يظهر العرض في الكاشير.")
    gs_hour_from = fields.Float("من الساعة", default=15.0)
    gs_hour_to = fields.Float("إلى الساعة", default=18.0,
                              help="إذا كانت أصغر من «من الساعة» فالعرض يمتد بعد منتصف الليل (مثلاً 22 إلى 2).")
    gs_mon = fields.Boolean("الاثنين", default=True)
    gs_tue = fields.Boolean("الثلاثاء", default=True)
    gs_wed = fields.Boolean("الأربعاء", default=True)
    gs_thu = fields.Boolean("الخميس", default=True)
    gs_fri = fields.Boolean("الجمعة", default=True)
    gs_sat = fields.Boolean("السبت", default=True)
    gs_sun = fields.Boolean("الأحد", default=True)

    @api.constrains("gs_hours", "gs_hour_from", "gs_hour_to", *[d for d, _ in DAYS])
    def _gs_check_hours(self):
        for program in self.filtered("gs_hours"):
            if not (0 <= program.gs_hour_from < 24 and 0 <= program.gs_hour_to <= 24):
                raise ValidationError("الساعات بين 0 و24.")
            if program.gs_hour_from == program.gs_hour_to:
                raise ValidationError("ساعة البداية والنهاية متساويتان: العرض لن يعمل أبداً.")
            if not any(program[d] for d, _ in DAYS):
                raise ValidationError("اختر يوماً واحداً على الأقل للعرض.")

    def _gs_valid_at(self, local_dt):
        """Is the offer on at this local time? (offers without hours: always)"""
        self.ensure_one()
        if not self.gs_hours:
            return True
        hour = local_dt.hour + local_dt.minute / 60.0
        start, end = self.gs_hour_from, self.gs_hour_to
        day = local_dt.weekday()
        if start < end:
            return self[DAYS[day][0]] and start <= hour < end
        # past midnight: the evening part on its day, the morning part belongs to the day before
        if hour >= start:
            return self[DAYS[day][0]]
        return hour < end and self[DAYS[(day - 1) % 7][0]]

    @api.model
    def _load_pos_data_fields(self, config):
        fields_ = super()._load_pos_data_fields(config)
        return fields_ + [f for f in GS_FIELDS if f not in fields_] if fields_ else fields_


class PosOrder(models.Model):
    _inherit = "pos.order"

    def _gs_local_time(self, when=None):
        # the restaurant's clock, not the one of whoever signed in: a user left on another country's
        # time had the offers of the hour refused when the customer paid
        company = self.company_id or self.env.company
        tz = self._gs_country_tz(company) or company.sudo().partner_id.tz or self.env.user.tz or "Asia/Aden"
        when = when or self.date_order or fields.Datetime.now()
        return pytz.utc.localize(when).astimezone(pytz.timezone(tz)).replace(tzinfo=None)

    @api.model
    def _gs_country_tz(self, company):
        """The country's time zone when it has only one (Yemen: Asia/Aden)."""
        zones = pytz.country_timezones.get((company.country_id.code or "").upper(), [])
        return zones[0] if len(zones) == 1 else False

    def _is_program_pricelist_valid(self, program):
        return super()._is_program_pricelist_valid(program) and program._gs_valid_at(self._gs_local_time())

    def _gs_check_register(self, order, existing):
        super()._gs_check_register(order, existing)
        self._gs_check_reward_hours(order, existing)

    def _gs_check_reward_hours(self, order, existing=None):
        """A reward line of an offer outside its days and hours is refused. An offer already on the
        saved order stays: the guest ordered in its hours and may pay after them."""
        reward_ids = set()
        for cmd in order.get("lines") or []:
            if isinstance(cmd, (list, tuple)) and len(cmd) > 2 and isinstance(cmd[2], dict):
                if cmd[0] == 0 and cmd[2].get("is_reward_line") and cmd[2].get("reward_id"):
                    reward_ids.add(cmd[2]["reward_id"])
        if existing:
            reward_ids -= set(existing.lines.reward_id.ids)
        if not reward_ids:
            return
        when = fields.Datetime.to_datetime(order.get("date_order")) if order.get("date_order") else None
        local = self._gs_local_time(when)
        for reward in self.env["loyalty.reward"].sudo().browse(sorted(reward_ids)).exists():
            if not reward.program_id._gs_valid_at(local):
                raise UserError(f"عرض «{reward.program_id.name}» لا يعمل في هذا الوقت.")
