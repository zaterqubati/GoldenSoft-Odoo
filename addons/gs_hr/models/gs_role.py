from odoo import api, models
from odoo.fields import Command

# what the ready roles get from HR: (Odoo groups, operations on permissions, custody and violations)
RIGHTS = {
    "company_manager": (["hr_holidays.group_hr_holidays_manager"], ["view", "create", "update", "delete", "approve", "print", "export"]),
    "hr_manager": (["hr_holidays.group_hr_holidays_manager"], ["view", "create", "update", "delete", "approve", "print", "export"]),
    "hr_officer": (["hr_holidays.group_hr_holidays_user"], ["view", "create", "update", "print"]),
    "branch_manager": ([], ["view", "approve", "print"]),
    "auditor": ([], ["view", "print", "export"]),
}
MODELS = ("gs_hr_permission", "gs_hr_custody", "gs_hr_violation", "gs_hr_settlement", "gs_hr_training", "gs_hr_appraisal")


class GsRole(models.Model):
    _inherit = "gs.role"

    @api.model
    def _gs_hr_rights(self):
        """Give the ready roles their HR rights; runs at every update, after gs_access rewrote its roles."""
        roles = self.sudo().with_context(install_mode=True, active_test=False)
        for code, (groups, ops) in RIGHTS.items():
            role = roles.search([("code", "=", code), ("is_template", "=", True)], limit=1)
            if not role:
                continue
            vals = {}
            links = [Command.link(g.id) for g in (self.env.ref(x, raise_if_not_found=False) for x in groups)
                     if g and g not in role.implied_group_ids]
            if links:
                vals["implied_group_ids"] = links
            have = role.permission_line_ids.permission_id
            new = []
            for model in MODELS:
                for op in ops:
                    perm = self.env.ref(f"gs_hr.perm_{model}_{op}", raise_if_not_found=False)
                    if perm and perm not in have:
                        new.append(Command.create({"permission_id": perm.id}))
            if new:
                vals["permission_line_ids"] = new
            if vals:
                role.write(vals)
        return True
