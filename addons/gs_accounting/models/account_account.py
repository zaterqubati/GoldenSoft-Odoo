from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

DEBIT_TYPES = ("asset_receivable", "asset_cash", "asset_current", "asset_non_current", "asset_prepayments",
               "asset_fixed", "expense", "expense_other", "expense_depreciation", "expense_direct_cost", "off_balance")


class AccountAccount(models.Model):
    _inherit = "account.account"

    gs_level = fields.Integer("المستوى", compute="_compute_gs_level",
                              help="1 للحساب الرئيسي الأعلى، ثم يزيد مع كل مستوى تحته.")
    gs_nature = fields.Selection([("debit", "مدين"), ("credit", "دائن")], "طبيعة الحساب",
                                 compute="_compute_gs_nature", store=True, readonly=False, precompute=True,
                                 help="الجهة التي يزيد بها رصيد الحساب عادةً. تُقترح من نوع الحساب ويمكن تغييرها.")
    gs_allow_posting = fields.Boolean("يقبل الحركة", default=True,
                                      help="الحساب الرئيسي (التجميعي) لا يقبل قيوداً مباشرة؛ تُسجَّل على حساباته الفرعية.")
    gs_child_ids = fields.One2many("account.account", "parent_id", "الحسابات الفرعية")

    @api.depends("parent_path")
    def _compute_gs_level(self):
        for account in self:
            account.gs_level = len([p for p in (account.parent_path or "").split("/") if p]) or 1

    @api.depends("account_type")
    def _compute_gs_nature(self):
        for account in self:
            account.gs_nature = "debit" if account.account_type in DEBIT_TYPES else "credit"

    @api.constrains("gs_allow_posting")
    def _check_gs_allow_posting(self):
        """An account that already has entries keeps accepting them; making it a heading would leave
        those entries on a heading account."""
        for account in self.filtered(lambda a: not a.gs_allow_posting):
            if self.env["account.move.line"].sudo().search_count([("account_id", "=", account.id)], limit=1):
                raise ValidationError(_("الحساب «%s» عليه قيود، فلا يمكن جعله حساباً لا يقبل الحركة. "
                                        "أنشئ حساباً رئيسياً جديداً واجعل هذا الحساب فرعاً منه.", account.display_name))

    def action_gs_open_children(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "res_model": "account.account", "name": self.display_name,
                "view_mode": "list,form", "domain": [("id", "child_of", self.id), ("id", "!=", self.id)]}
