from odoo import api, models
from odoo.fields import Command

# what the ready roles of GOLDEN ERP get from purchases: (Odoo group, purchase-order operations)
RIGHTS = {
    "company_manager": ("purchase.group_purchase_manager",
                        ["view", "create", "update", "delete", "approve", "cancel", "print", "export"]),
    "branch_manager": ("purchase.group_purchase_user", ["view", "create", "update", "approve", "cancel", "print"]),
    "storekeeper": ("purchase.group_purchase_user", ["view", "print"]),
    "accountant": ("purchase.group_purchase_user", ["view", "print", "export"]),
    "auditor": (None, ["view", "print", "export"]),
}


class GsRole(models.Model):
    _inherit = "gs.role"

    @api.model
    def _gs_purchase_rights(self):
        """Give the ready roles their purchase rights. Runs at every update of this module, after
        gs_access has rewritten its roles, so the rights come back if gs_access is updated alone too."""
        roles = self.sudo().with_context(install_mode=True, active_test=False)
        for code, (group_xmlid, ops) in RIGHTS.items():
            role = roles.search([("code", "=", code), ("is_template", "=", True)], limit=1)
            if not role:
                continue
            vals = {}
            group = group_xmlid and self.env.ref(group_xmlid, raise_if_not_found=False)
            if group and group not in role.implied_group_ids:
                vals["implied_group_ids"] = [Command.link(group.id)]
            have = role.permission_line_ids.permission_id
            new = []
            for op in ops:
                perm = self.env.ref(f"gs_purchase.perm_purchase_order_{op}", raise_if_not_found=False)
                if perm and perm not in have:
                    new.append(Command.create({"permission_id": perm.id}))
            if new:
                vals["permission_line_ids"] = new
            if vals:
                role.write(vals)
        return True
