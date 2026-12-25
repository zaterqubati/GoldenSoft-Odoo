# Copyright Golden Soft. Proprietary module.
from lxml import etree

from odoo.tests import TransactionCase, tagged
from odoo.tools.safe_eval import safe_eval


@tagged("post_install", "-at_install", "gs")
class TestGsNoUpgrade(TransactionCase):

    def _hidden(self, node):
        return any(n.get("invisible") in ("1", "True") for n in [node, *node.iterancestors()])

    def test_settings_hide_paid_switches(self):
        arch = self.env["res.config.settings"].get_views([(False, "form")])["views"]["form"]["arch"]
        root = etree.fromstring(arch)
        paid = [f for f in root.iter("field") if f.get("widget") == "upgrade_boolean"]
        self.assertTrue(paid, "Odoo's settings still carry paid switches to hide")
        shown = [f.get("name") for f in paid if not self._hidden(f)]
        self.assertFalse(shown, "paid switches still shown: %s" % shown)
        # Free settings of ours stay where they are.
        free = [f for f in root.iter("field") if f.get("name", "").startswith("module_")
                and f.get("widget") != "upgrade_boolean" and not self._hidden(f)]
        self.assertTrue(free, "free settings must stay visible")

    def test_apps_screen_lists_no_paid_app(self):
        action = self.env.ref("base.open_module_tree")
        domain = safe_eval(action.domain or "[]")
        Module = self.env["ir.module.module"]
        self.assertTrue(Module.search_count([("to_buy", "=", True)]), "Odoo lists paid apps")
        self.assertFalse(Module.search_count(domain + [("to_buy", "=", True)]))
        self.assertTrue(Module.search_count(domain + [("name", "=", "point_of_sale")]))

    def test_online_store_links_hidden(self):
        for xmlid in ("base.menu_theme_store", "base.menu_third_party"):
            self.assertFalse(self.env.ref(xmlid).with_context(active_test=False).active, xmlid)
