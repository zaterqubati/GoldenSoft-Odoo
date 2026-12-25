# Copyright Golden Soft. Proprietary module.
import json

from odoo import api, fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    gs_home_favorites = fields.Char("المفضلة في الشاشة الرئيسية", default="[]")

    @property
    def SELF_READABLE_FIELDS(self):
        return super().SELF_READABLE_FIELDS + ["gs_home_favorites"]

    @property
    def SELF_WRITEABLE_FIELDS(self):
        return super().SELF_WRITEABLE_FIELDS + ["gs_home_favorites"]

    @api.model
    def gs_home_data(self):
        user = self.env.user
        try:
            favorites = [int(x) for x in json.loads(user.gs_home_favorites or "[]")]
        except (ValueError, TypeError):
            favorites = []
        return {
            "user": user.name,
            "company": self.env.company.name,
            "favorites": favorites,
        }

    @api.model
    def gs_home_set_favorites(self, menu_ids):
        ids = [int(x) for x in (menu_ids or [])][:40]
        self.env.user.sudo().gs_home_favorites = json.dumps(ids)
        return ids
