from odoo.tests import TransactionCase, tagged

from .. import glossary, terms


@tagged("post_install", "-at_install")
class TestArabicTerms(TransactionCase):

    def test_dictionary(self):
        cases = [
            ("point_of_sale", "Session", "الجلسة", "جلسة الكاشير"),
            ("point_of_sale", "Sessions", "للجلسة", "لجلسة الكاشير"),
            ("product", "Product", "للمنتج", "للصنف"),
            ("mrp", "Bill of Materials", "بقائمة المواد", "بالوصفة"),
            ("pos_restaurant", "Floor", "الطابق", "الدور"),
            ("base", "Discard", "إهمال", "إلغاء"),
            ("base", "Edit", "تحرير", "تعديل"),
            ("mrp", "Manufacturing", "التصنيع", "الإنتاج"),
            ("base", "Desk Manufacturers", "مُصنّعي المكتب", "مُصنّعي المكتب"),
        ]
        for module, src, value, want in cases:
            self.assertEqual(glossary.fix(src, value, module, "ar_001"), want, value)

    def test_harakat_kept(self):
        self.assertEqual(terms._DIAC.sub("", terms.apply("Product", "المُنتَج", "product")), "الصنف")
        self.assertIn("ِ", terms.apply("Product", "إلغاءِ المُنتَج", "product"))

    def test_po_entries(self):
        self.assertEqual(glossary.fix("Restrictive", "", "pos_hr", "ar_001"), "محدود")
        self.assertGreater(len(glossary.EXACT), 800)

    def test_english_untouched(self):
        self.assertEqual(glossary.fix("Discard", "Discard", "base", "en_US"), "Discard")

    def test_loaded_in_database(self):
        lang = self.env["res.lang"]._activate_lang("ar_001")
        self.assertTrue(lang)
        menu = self.env.ref("base.menu_administration").with_context(lang="ar_001")
        self.assertTrue(menu.name)
