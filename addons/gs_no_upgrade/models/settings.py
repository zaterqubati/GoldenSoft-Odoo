# Copyright Golden Soft. Proprietary module.
from lxml import etree

from odoo import models

UPGRADE = "upgrade_boolean"


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    def _get_view(self, view_id=None, view_type="form", **options):
        arch, view = super()._get_view(view_id, view_type, **options)
        if view_type == "form":
            arch = self._gs_hide_upgrades(arch)
        return arch, view

    def _gs_hide_upgrades(self, arch):
        """Hide every setting whose switch only opens the "buy Odoo" dialog.

        The nodes stay in the view (only made invisible), so conditions in
        other settings that read these fields keep working."""
        if isinstance(arch, (str, bytes)):
            arch = etree.fromstring(arch)
        hidden = set()

        def owner(node):
            return next((a for a in node.iterancestors() if a.tag == "setting"), None)

        # A setting whose main (first) switch is a paid app goes entirely.
        for box in arch.iter("setting"):
            main = next((f for f in box.iter("field") if owner(f) is box), None)
            if main is not None and main.get("widget") == UPGRADE:
                box.set("invisible", "1")
                hidden.add(box)
        # A paid option inside a free setting: hide only its own line.
        for field in arch.iter("field"):
            if field.get("widget") != UPGRADE:
                continue
            if any(a in hidden for a in field.iterancestors()):
                continue
            parent = field.getparent()
            node = parent if parent is not None and parent.tag != "setting" else field
            node.set("invisible", "1")
        # A section whose settings are all hidden would be an empty title.
        for block in arch.iter("block"):
            settings = list(block.iter("setting"))
            if settings and all(s in hidden for s in settings):
                block.set("invisible", "1")
        return arch
