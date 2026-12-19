from odoo import SUPERUSER_ID, api, fields, models
from odoo.exceptions import ValidationError


class GsUserRole(models.Model):
    """Which role a user holds, in which branches, and until when (v3: user_access)."""
    _name = "gs.user.role"
    _description = "Golden Soft role assignment"
    _inherit = ["gs.uuid.mixin"]
    _order = "user_id, role_id"
    _rec_name = "role_id"

    user_id = fields.Many2one("res.users", "المستخدم", required=True, ondelete="cascade", index=True,
                              domain=[("share", "=", False)])
    role_id = fields.Many2one("gs.role", "الدور", required=True, ondelete="restrict", index=True)
    company_ids = fields.Many2many("res.company", "gs_user_role_company_rel", "user_role_id", "company_id",
                                   string="الفروع", help="فارغ = الفرع الرئيسي للمستخدم. نطاق «جميع فروع الشركة» يضيف كل فروع الشركة الأم.")
    valid_from = fields.Date("من تاريخ")
    valid_until = fields.Date("حتى تاريخ")
    granted_by_id = fields.Many2one("res.users", "أسنده", readonly=True, default=lambda self: self.env.user)
    granted_at = fields.Datetime("وقت الإسناد", readonly=True, default=fields.Datetime.now)
    active = fields.Boolean(default=True)
    is_effective = fields.Boolean("ساري الآن", compute="_compute_is_effective")

    _user_role_unique = models.Constraint("unique(user_id, role_id)", "هذا الدور مسند لهذا المستخدم من قبل.")
    _gs_uuid_unique = models.Constraint("unique(gs_uuid)", "المعرّف الثابت مكرر.")
    _dates_order = models.Constraint("CHECK(valid_until IS NULL OR valid_from IS NULL OR valid_until >= valid_from)",
                                     "تاريخ النهاية قبل تاريخ البداية.")

    def _effective(self, today=None):
        today = today or fields.Date.context_today(self)
        return self.filtered(lambda a: a.active and a.role_id.active
                             and (not a.valid_from or a.valid_from <= today)
                             and (not a.valid_until or a.valid_until >= today))

    def _compute_is_effective(self):
        effective = self._effective()
        for assignment in self:
            assignment.is_effective = assignment in effective

    # ------------------------------------------------------------------ no self-promotion
    def _check_not_self(self, users):
        if self.env.su or self.env.uid == SUPERUSER_ID or self.env.context.get("install_mode"):
            return
        if self.env.user in users:
            raise ValidationError("لا يستطيع المستخدم تعديل أدواره بنفسه. اطلب ذلك من مدير نظام آخر.")

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        self._check_not_self(records.user_id)
        records.user_id._gs_sync_roles()
        return records

    def write(self, vals):
        users = self.user_id
        self._check_not_self(users)
        res = super().write(vals)
        self._check_not_self(self.user_id)
        (users | self.user_id)._gs_sync_roles()
        return res

    def unlink(self):
        users = self.user_id
        self._check_not_self(users)
        res = super().unlink()
        users._gs_sync_roles()
        return res

    @api.model
    def _cron_sync_dates(self):
        """Daily: roles that start or end today take effect without anyone touching them."""
        self.with_context(active_test=False).search([]).user_id._gs_sync_roles()
