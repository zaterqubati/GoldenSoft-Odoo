# Copyright GOLDEN ERP. Proprietary module.
from datetime import datetime

from odoo import Command
from odoo.exceptions import UserError, ValidationError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsPromotions(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.config = cls.env["pos.config"].search([], limit=1)
        cls.program = cls.env["loyalty.program"].create({
            "name": "عرض العصر", "program_type": "promotion", "trigger": "auto", "applies_on": "current",
            "pos_ok": True, "pos_config_ids": [Command.set(cls.config.ids)],
            "rule_ids": [Command.create({"minimum_amount": 0})],
            "reward_ids": [Command.create({"reward_type": "discount", "discount": 20, "discount_mode": "percent",
                                           "discount_applicability": "order"})],
            "gs_hours": True, "gs_hour_from": 15, "gs_hour_to": 18,
            "gs_sat": False, "gs_sun": False, "gs_mon": False, "gs_tue": False, "gs_wed": False,
            "gs_thu": True, "gs_fri": True,
        })

    def test_days_and_hours(self):
        thu = datetime(2026, 12, 24, 16, 0)       # Thursday 16:00
        self.assertTrue(self.program._gs_valid_at(thu))
        self.assertFalse(self.program._gs_valid_at(thu.replace(hour=18)))
        self.assertFalse(self.program._gs_valid_at(thu.replace(hour=14, minute=59)))
        self.assertFalse(self.program._gs_valid_at(datetime(2026, 12, 23, 16, 0)))   # Wednesday
        self.program.gs_hours = False
        self.assertTrue(self.program._gs_valid_at(datetime(2026, 12, 23, 3, 0)))

    def test_past_midnight(self):
        self.program.write({"gs_hour_from": 22, "gs_hour_to": 2})
        self.assertTrue(self.program._gs_valid_at(datetime(2026, 12, 24, 23, 0)))   # Thursday night
        self.assertTrue(self.program._gs_valid_at(datetime(2026, 12, 25, 1, 30)))   # still Thursday's night
        self.assertTrue(self.program._gs_valid_at(datetime(2026, 12, 26, 1, 30)))   # Friday's night
        self.assertFalse(self.program._gs_valid_at(datetime(2026, 12, 27, 1, 30)))  # Saturday's night: off
        self.assertFalse(self.program._gs_valid_at(datetime(2026, 12, 24, 3, 0)))

    def test_wrong_settings_refused(self):
        with self.assertRaises(ValidationError):
            self.program.gs_hour_to = 15
        with self.assertRaises(ValidationError):
            self.program.write({"gs_thu": False, "gs_fri": False})

    def test_register_loads_the_hours(self):
        fields_ = self.env["loyalty.program"]._load_pos_data_fields(self.config)
        for name in ("gs_hours", "gs_hour_from", "gs_hour_to", "gs_thu"):
            self.assertIn(name, fields_)

    def test_reward_outside_hours_refused_on_server(self):
        reward = self.program.reward_ids
        self.env.user.tz = "Asia/Aden"

        def order(utc):
            return {"date_order": utc, "lines": [Command.create({"is_reward_line": True, "reward_id": reward.id})]}

        Order = self.env["pos.order"]
        Order._gs_check_reward_hours(order("2026-12-24 13:00:00"))       # Thursday 16:00 in Aden
        with self.assertRaises(UserError):
            Order._gs_check_reward_hours(order("2026-12-23 13:00:00"))   # Wednesday
        with self.assertRaises(UserError):
            Order._gs_check_reward_hours(order("2026-12-24 16:30:00"))   # Thursday 19:30

    def test_restaurant_clock_not_the_users(self):
        """Paying as a user left on another country's time: the offer of the hour still counts."""
        company = self.env.company
        company.partner_id.tz = False
        company.country_id = self.env.ref("base.ye")
        self.env.user.tz = "America/New_York"
        order = {"date_order": "2026-12-24 13:00:00",      # Thursday 16:00 in Aden, 08:00 in New York
                 "lines": [Command.create({"is_reward_line": True, "reward_id": self.program.reward_ids.id})]}
        self.env["pos.order"]._gs_check_reward_hours(order)

    def test_offers_only_managers_edit(self):
        from odoo.exceptions import AccessError
        cashier = self.env["res.users"].create({
            "name": "كاشير العروض", "login": "gs_promo_cashier",
            "group_ids": [Command.set([self.env.ref("point_of_sale.group_pos_user").id])]})
        programs = self.env["loyalty.program"].with_user(cashier)
        programs.check_access("read")
        with self.assertRaises(AccessError):
            programs.check_access("write")
