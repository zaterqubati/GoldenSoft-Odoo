from odoo import Command, api, fields, models
from odoo.exceptions import UserError, ValidationError

SCOPE_RANK = {"own": 0, "department": 1, "branch": 2, "company": 3, "all": 4}
# whose record it is, for the "own" and "department" scopes; models not listed stay at branch level
OWNER_FIELD = {
    "pos.order": "user_id",
    "pos.session": "user_id",
    "account.move": "create_uid",
    "account.payment": "create_uid",
    "stock.picking": "create_uid",
    "hr.employee": "user_id",
}


class ResUsers(models.Model):
    _inherit = "res.users"

    gs_user_role_ids = fields.One2many("gs.user.role", "user_id", "أدوار Golden Soft")
    gs_role_ids = fields.Many2many("gs.role", string="الأدوار السارية", compute="_compute_gs_role_ids", compute_sudo=True)

    @api.depends("gs_user_role_ids.role_id", "gs_user_role_ids.active", "gs_user_role_ids.valid_until")
    def _compute_gs_role_ids(self):
        for user in self:
            user.gs_role_ids = user.gs_user_role_ids._effective().role_id

    # ------------------------------------------------------------------ data scope
    def _gs_effective_assignments(self):
        self.ensure_one()
        return self.sudo().with_context(active_test=False).gs_user_role_ids._effective()

    def _gs_allowed_companies(self):
        """Companies (branches) the user's effective roles open, or None when no role manages the user."""
        self.ensure_one()
        assignments = self._gs_effective_assignments()
        if not assignments:
            return None
        Company = self.env["res.company"].sudo()
        allowed = Company
        for a in assignments:
            base = a.company_ids or self.sudo().company_id
            scope = a.role_id.default_scope
            if scope == "all":
                allowed |= Company.search([])
            elif scope == "company":
                allowed |= Company.search([("id", "child_of", base.root_id.ids)])
            else:
                allowed |= base
        return allowed

    def _gs_scope_map(self):
        """{model: widest scope rank} over the user's effective roles that grant something on that model."""
        self.ensure_one()
        result = {}
        for a in self._gs_effective_assignments():
            for line in a.role_id.permission_line_ids:
                rank = SCOPE_RANK[line.scope or a.role_id.default_scope]
                model = line.permission_id.model
                result[model] = max(rank, result.get(model, -1))
        return result

    def gs_scope_domain(self, model):
        """Record restriction for the "own" and "department" scopes (used by the generated ir.access
        restrictions).  [] = no extra restriction: no Golden Soft role on that model, or branch and wider
        (branches and companies are enforced by Odoo's own multi-company rules on company_ids)."""
        user = self.sudo()
        if len(user) != 1 or model not in OWNER_FIELD:
            return []
        rank = user._gs_scope_map().get(model)
        if rank is None or rank >= SCOPE_RANK["branch"]:
            return []
        owner = OWNER_FIELD[model]
        own = [(owner, "=", user.id)]
        if rank == SCOPE_RANK["own"]:
            return own
        departments = user.with_context(active_test=False).employee_ids.department_id
        if not departments:
            return own
        dept_ids = self.env["hr.department"].sudo().with_context(active_test=False).search(
            [("id", "child_of", departments.ids)]).ids
        colleague_field = "department_id" if model == "hr.employee" else f"{owner}.employee_ids.department_id"
        return ["|", (colleague_field, "in", dept_ids)] + own

    def _gs_role_groups(self):
        return self.env["gs.role"].sudo().with_context(active_test=False).search([]).group_id

    def _gs_sync_roles(self):
        """The groups of a user's roles = exactly the groups of their effective assignments."""
        managed = self._gs_role_groups()
        for user in self.sudo().with_context(active_test=False):
            wanted = user.gs_user_role_ids._effective().role_id.group_id
            current = user.group_ids & managed
            commands = [Command.unlink(g.id) for g in current - wanted] + [Command.link(g.id) for g in wanted - current]
            vals = {"group_ids": commands} if commands else {}
            allowed = user._gs_allowed_companies()
            if allowed is not None and allowed and set(user.company_ids.ids) != set(allowed.ids):
                vals["company_ids"] = [Command.set(allowed.ids)]
                if user.company_id not in allowed:
                    vals["company_id"] = allowed.sorted("id")[:1].id
            if vals:
                user.with_context(gs_role_sync=True).write(vals)
        self.env["ir.access"]._clear_caches()

    def write(self, vals):
        if self.env.context.get("gs_role_sync") or self.env.context.get("install_mode"):
            return super().write(vals)
        if {"company_ids", "company_id"} & set(vals):
            res = super().write(vals)
            for user in self.sudo():
                allowed = user._gs_allowed_companies()
                if allowed is not None and user.company_ids - allowed:
                    raise ValidationError("فروع المستخدم تحددها أدواره في شاشة الصلاحيات، "
                                          "ولا يمكن فتح فرع خارج نطاق أدواره من صفحة المستخدم.")
            vals = {k: v for k, v in vals.items() if k not in ("company_ids", "company_id")}
            if not vals:
                return res
        if "group_ids" in vals:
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
