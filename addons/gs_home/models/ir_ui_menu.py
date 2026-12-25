# Copyright Golden Soft. Proprietary module.
from odoo import api, models


class IrUiMenu(models.Model):
    _inherit = "ir.ui.menu"

    @api.ormcache("frozenset(self.env.user._get_group_ids())", "debug")
    def _visible_menu_ids(self, debug=False):
        """A menu shows only if every menu above it shows too.

        Odoo also shows a sub-menu whose parent is for other people (the apps list under the
        admins' "Apps", the staff directory under HR...): restricting a parent would then not
        hide what is inside it."""
        visible = super()._visible_menu_ids(debug)
        parents = {m.id: m.parent_id.id for m in self.sudo().browse(visible)}
        keep = set()
        for menu_id in visible:
            node, ok = menu_id, True
            while parents.get(node):
                node = parents[node]
                if node not in visible:
                    ok = False
                    break
            if ok:
                keep.add(menu_id)
        return frozenset(keep)
