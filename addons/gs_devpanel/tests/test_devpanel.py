from lxml import etree

from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsDevPanel(TransactionCase):

    def _screen(self, model="res.partner", view_type="form"):
        s = self.env["gs.dev.screen"].create({"model_id": self.env["ir.model"]._get(model).id, "view_type": view_type})
        s.action_load_fields()
        return s

    def _arch(self, s):
        return etree.fromstring(self.env[s.model].get_view(s.base_view_id.id, s.view_type)["arch"])

    def test_hide_and_rename(self):
        s = self._screen()
        self.assertTrue(s.base_view_id)
        lines = {l.field_name: l for l in s.line_ids}
        self.assertIn("email", lines)
        self.assertIn("phone", lines)
        lines["phone"].hidden = True
        lines["email"].label = "البريد الخاص بالعميل"
        s.action_apply()
        self.assertEqual(s.state, "applied")
        arch = self._arch(s)
        phone = arch.xpath("//field[@name='phone']")[0]
        email = arch.xpath("//field[@name='email']")[0]
        self.assertEqual(phone.get("invisible"), "1")
        self.assertEqual(email.get("string"), "البريد الخاص بالعميل")
        s.action_reset()
        self.assertFalse(s.custom_view_id.exists())
        self.assertNotEqual(self._arch(s).xpath("//field[@name='email']")[0].get("string"), "البريد الخاص بالعميل")

    def test_list_column(self):
        s = self._screen(view_type="list")
        line = s.line_ids[:1]
        line.hidden = True
        s.action_apply()
        node = self._arch(s).xpath(f"//field[@name='{line.field_name}']")[0]
        self.assertEqual(node.get("column_invisible"), "1")

    def test_add_field(self):
        s = self._screen()
        after = s.line_ids.filtered(lambda l: l.field_name == "email")
        wiz = self.env["gs.dev.field.wizard"].create({"screen_id": s.id, "label": "رقم البطاقة الضريبية", "ttype": "char",
                                                      "after_line_id": after.id})
        wiz.action_add()
        added = s.line_ids.filtered("added")
        self.assertTrue(added.field_name.startswith("x_gs_f"))
        self.assertIn(added.field_name, self.env["res.partner"]._fields)
        self.assertTrue(self._arch(s).xpath(f"//field[@name='{added.field_name}']"))
        sel = self.env["gs.dev.field.wizard"].create({"screen_id": s.id, "label": "طريقة التعامل", "ttype": "selection",
                                                      "options": "نقدي\nآجل"})
        sel.action_add()
        f = self.env["ir.model.fields"]._get("res.partner", s.line_ids.filtered("added")[-1].field_name)
        self.assertEqual(f.selection_ids.mapped("name"), ["نقدي", "آجل"])
        with self.assertRaises(UserError):
            self.env["gs.dev.field.wizard"].create({"screen_id": s.id, "label": "x", "ttype": "selection"}).action_add()

    def test_broken_change_is_refused(self):
        s = self._screen()
        s.line_ids[:1].field_name = "no_such_field_here"
        s.line_ids[:1].hidden = True
        with self.assertRaises(UserError):
            s.action_apply()
        self.assertFalse(s.custom_view_id)

    def test_panel(self):
        panel = self.env["gs.dev.panel"].create({})
        for method in ("action_screens", "action_receipts", "action_document_layout", "action_reports", "action_views",
                       "action_qweb", "action_fields", "action_new_screen"):
            self.assertIn(getattr(panel, method)()["type"], ("ir.actions.act_window",), method)
        self.assertEqual(panel.action_debug()["url"], "/odoo?debug=1")
        self.assertTrue(self.env.ref("gs_devpanel.menu_gs_dev_panel").active)
