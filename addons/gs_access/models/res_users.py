from odoo import Command, api, fields, models
from odoo.exceptions import UserError, ValidationError


class ResUsers(models.Model):
    _inherit = "res.users"

    gs_user_role_ids = fields.One2many("gs.user.role", "user_id", "أدوار Golden Soft")
    gs_role_ids = fields.Many2many("gs.role", string="الأدوار السارية", compute="_compute_gs_role_ids", compute_sudo=True)

    @api.depends("gs_user_role_ids.role_id", "gs_user_role_ids.active", "gs_user_role_ids.valid_until")
    def _compute_gs_role_ids(self):
        for user in self:
            user.gs_role_ids = user.gs_user_role_ids._effective().role_id

    def _gs_role_groups(self):
        return self.env["gs.role"].sudo().with_context(active_test=False).search([]).group_id

    def _gs_sync_roles(self):
        """The groups of a user's roles = exactly the groups of their effective assignments."""
        managed = self._gs_role_groups()
        for user in self.sudo().with_context(active_test=False):
            wanted = user.gs_user_role_ids._effective().role_id.group_id
            current = user.group_ids & managed
            commands = [Command.unlink(g.id) for g in current - wanted] + [Command.link(g.id) for g in wanted - current]
            if commands:
                user.with_context(gs_role_sync=True).write({"group_ids": commands})

    def write(self, vals):
        if "group_ids" in vals and not self.env.context.get("gs_role_sync") and not self.env.context.get("install_mode"):
            managed = self._gs_role_groups()
            before = {user.id: user.group_ids & managed for user in self.sudo()}
            res = super().write(vals)
            for user in self.sudo():
                if user.group_ids & managed != before[user.id]:
                    raise ValidationError("مجموعات أدوار Golden Soft تُسند من شاشة الصلاحيات فقط، لا من صفحة المستخدم.")
            return res
        return super().write(vals)

    @api.ondelete(at_uninstall=False)
    def _unlink_keep_history(self):
        if self.with_context(active_test=False).gs_user_role_ids:
            raise UserError("لا يُحذف حساب موظف له سجل عمليات. عطّله (أرشفه) بدلاً من ذلك ليبقى سجله.")
