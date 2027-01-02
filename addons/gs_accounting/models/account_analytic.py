from odoo import api, fields, models
from odoo.exceptions import ValidationError


class AccountAnalyticAccount(models.Model):
    _inherit = "account.analytic.account"

    gs_parent_id = fields.Many2one("account.analytic.account", "المركز الرئيسي", index="btree_not_null",
                                   domain="[('id', '!=', id), ('plan_id', '=', plan_id)]")
    gs_child_ids = fields.One2many("account.analytic.account", "gs_parent_id", "المراكز الفرعية")
    gs_branch_id = fields.Many2one("res.company", "الفرع")
    gs_cc_type = fields.Selection([("revenue", "إيرادي (صالة، توصيل، فرع)"), ("production", "إنتاجي (مطبخ، تحضير)"),
                                   ("service", "خدمي (صيانة، نظافة)"), ("admin", "إداري")], "نوع المركز")
    gs_level = fields.Integer("المستوى", compute="_compute_gs_level", recursive=True)

    @api.depends("gs_parent_id", "gs_parent_id.gs_level")
    def _compute_gs_level(self):
        for acc in self:
            level, seen, node = 1, set(), acc.gs_parent_id
            while node and node.id not in seen:
                seen.add(node.id)
                level += 1
                node = node.gs_parent_id
            acc.gs_level = level

    @api.constrains("gs_parent_id")
    def _check_gs_parent(self):
        for acc in self:
            seen, node = {acc.id}, acc.gs_parent_id
            while node:
                if node.id in seen:
                    raise ValidationError("لا يمكن أن يكون المركز تابعاً لنفسه أو لأحد مراكزه الفرعية.")
                seen.add(node.id)
                node = node.gs_parent_id
