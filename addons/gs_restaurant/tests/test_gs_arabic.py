# Copyright Golden Soft. Proprietary module.
from odoo.tests import TransactionCase, tagged
from odoo.tools.translate import code_translations


@tagged("post_install", "-at_install", "gs")
class TestGsArabic(TransactionCase):

    def _web(self, module):
        msgs = code_translations.get_web_translations(module, "ar_001")["messages"]
        return {m["id"]: m["string"] for m in msgs}

    def test_screen_words(self):
        web = self._web("web")
        self.assertEqual(web.get("Discard"), "إلغاء")
        self.assertEqual(web.get("Edit"), "تعديل")
        self.assertNotIn("إهمال", " ".join(web.values()))
        pos = self._web("point_of_sale")
        self.assertEqual(pos.get("Discard"), "إلغاء")
        self.assertEqual(pos.get("Tip"), "إكرامية")
        rest = self._web("pos_restaurant")
        self.assertEqual(rest.get("Table"), "طاولة")
        self.assertEqual(rest.get("Tables"), "الطاولات")
        hr = self._web("pos_hr")
        self.assertIn("الكاشير", hr.get("Select Cashier", ""))

    def test_other_languages_untouched(self):
        fr = code_translations.get_web_translations("web", "fr_FR")["messages"]
        self.assertFalse([m for m in fr if m["string"] == "إلغاء"])

    def test_names_in_database(self):
        self.env["res.lang"]._activate_lang("ar_001")
        self.env["ir.module.module"].search([("name", "=", "pos_restaurant")])._update_translations("ar_001", overwrite=True)
        field = self.env["ir.model.fields"]._get("pos.order", "table_id")
        label = field.with_context(lang="ar_001").field_description
        self.assertNotIn("جدول", label)

    def test_untranslated_offer_words_filled(self):
        from odoo.addons.gs_arabic import glossary
        self.assertEqual(glossary.fix("Availability Dates", "", "loyalty"), "فترة السريان")
        self.assertEqual(glossary.fix("Availability Dates", "", "web"), "")
        self.assertEqual(glossary.extra("loyalty").get("Type"), "النوع")
