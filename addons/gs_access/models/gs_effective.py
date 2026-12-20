from odoo import fields, models, tools

from .gs_permission import OPERATIONS, SCOPES


class GsEffectivePermission(models.Model):
    """What each user can do now, and which role gives it (effective assignments only)."""
    _name = "gs.effective.permission"
    _description = "Effective permission"
    _auto = False
    _order = "user_id, unit, permission_id"

    user_id = fields.Many2one("res.users", "المستخدم", readonly=True)
    role_id = fields.Many2one("gs.role", "من الدور", readonly=True)
    permission_id = fields.Many2one("gs.permission", "الصلاحية", readonly=True)
    unit = fields.Char("الوحدة", readonly=True)
    operation = fields.Selection(OPERATIONS, "العملية", readonly=True)
    scope = fields.Selection(SCOPES, "النطاق", readonly=True)
    valid_until = fields.Date("حتى", readonly=True)

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)
        self.env.cr.execute(f"""
            CREATE VIEW {self._table} AS (
                SELECT row_number() OVER () AS id, ur.user_id, ur.role_id, rp.permission_id, p.unit, p.operation,
                       COALESCE(rp.scope, r.default_scope) AS scope, ur.valid_until
                  FROM gs_user_role ur
                  JOIN gs_role r ON r.id = ur.role_id AND r.active
                  JOIN gs_role_permission rp ON rp.role_id = r.id
                  JOIN gs_permission p ON p.id = rp.permission_id
                 WHERE ur.active
                   AND (ur.valid_from IS NULL OR ur.valid_from <= CURRENT_DATE)
                   AND (ur.valid_until IS NULL OR ur.valid_until >= CURRENT_DATE)
            )""")


class ResUsers(models.Model):
    _inherit = "res.users"

    def action_gs_my_permissions(self):
        self.ensure_one()
        return {"type": "ir.actions.act_window", "name": f"صلاحيات {self.name}", "res_model": "gs.effective.permission",
                "view_mode": "list", "domain": [("user_id", "=", self.id)],
                "context": {"search_default_by_unit": 1}}
