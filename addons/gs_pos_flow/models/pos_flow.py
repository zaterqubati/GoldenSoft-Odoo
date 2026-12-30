# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""The sale type each register and each cashier starts from, and returns to after a payment."""
from odoo import api, fields, models

KINDS = [("dine_in", "محلي (الصالة)"), ("takeaway", "سفري"), ("delivery", "توصيل")]


class PosPreset(models.Model):
    _inherit = "pos.preset"

    gs_kind = fields.Selection(KINDS, string="نوع البيع", default="dine_in",
                               help="بعد الدفع: «محلي» يعود إلى الطاولات، و«سفري» و«توصيل» يفتحان طلباً جديداً من النوع نفسه.")

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["gs_kind"]

    def _gs_guess_kind(self):
        """Odoo's ready types and ours get their kind; a type the company named keeps what it has."""
        refs = {"pos_restaurant.pos_takein_preset": "dine_in", "pos_restaurant.pos_takeout_preset": "takeaway",
                "pos_restaurant.pos_delivery_preset": "delivery"}
        for xmlid, kind in refs.items():
            rec = self.env.ref(xmlid, raise_if_not_found=False)
            if rec and rec in self:
                rec.gs_kind = kind
        for rec in self:
            if rec.identification == "address":
                rec.gs_kind = "delivery"
            elif rec.identification == "name" and rec.gs_kind == "dine_in" and rec.use_timing:
                rec.gs_kind = "takeaway"


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    gs_pos_preset_id = fields.Many2one("pos.preset", string="نوع البيع الافتراضي في الكاشير",
                                       help="يبدأ منه هذا الكاشير ويعود إليه بعد كل دفع. اتركه فارغاً ليأخذ نوع البيع الافتراضي لنقطة البيع.")

    @api.model
    def _load_pos_data_fields(self, config):
        return super()._load_pos_data_fields(config) + ["gs_pos_preset_id"]


class HrEmployeePublic(models.Model):
    _inherit = "hr.employee.public"

    gs_pos_preset_id = fields.Many2one("pos.preset", string="نوع البيع الافتراضي في الكاشير", readonly=True)
