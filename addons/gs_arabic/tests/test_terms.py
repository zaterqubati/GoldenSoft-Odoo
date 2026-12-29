from odoo.tests import TransactionCase, tagged

from .. import glossary, terms


@tagged("post_install", "-at_install")
class TestArabicTerms(TransactionCase):

    def test_dictionary(self):
        cases = [
            ("point_of_sale", "Session", "الجلسة", "وردية الصندوق"),
            ("point_of_sale", "Sessions", "للجلسة", "لوردية الصندوق"),
            ("product", "Product", "للمنتج", "للصنف"),
            ("mrp", "Bill of Materials", "بقائمة المواد", "بمقادير الطبق"),
            ("pos_restaurant", "Floor", "الطابق", "الصالة"),
            ("base", "Discard", "إهمال", "إلغاء"),
            ("base", "Edit", "تحرير", "تعديل"),
            ("mrp", "Manufacturing", "التصنيع", "الإنتاج"),
            ("point_of_sale", "Presets", "الإعدادات المعدة مسبقاً", "أنواع الطلب"),
            ("stock", "Warehouses", "المستودعات", "المخازن"),
            ("stock", "Receipts", "الإيصالات", "سندات الاستلام"),
            ("mrp", "Scrap Location", "موقع مخلفات التصنيع", "موقع التالف"),
            ("account", "Journal Item", "عنصر اليومية", "حركة القيد"),
            ("account", "Bank Partner", "الشريك البنكي", "الشريك البنكي"),
            ("point_of_sale", "Automatic Receipt Printing", "طباعة الإيصالات تلقائيًا", "طباعة الفاتورة تلقائياً"),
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

    def test_menu_names(self):
        """The same English word is two different screens: the menu's own name decides."""
        self.env["res.lang"]._activate_lang("ar_001")
        self.env["ir.module.module"].search([("name", "in", ("account", "stock"))])._update_translations(
            ["ar_001"], overwrite=True)
        for xmlid, name in glossary.MENUS.items():
            menu = self.env.ref(xmlid, raise_if_not_found=False)
            if menu:
                self.assertEqual(menu.with_context(lang="ar_001").name, name, xmlid)

    def test_loaded_in_database(self):
        lang = self.env["res.lang"]._activate_lang("ar_001")
        self.assertTrue(lang)
        menu = self.env.ref("base.menu_administration").with_context(lang="ar_001")
        self.assertTrue(menu.name)

    def test_english_left_by_odoo(self):
        for src, ar in [("Days Off", "أيام الإجازة"), ("Company Holidays", "العطلات الرسمية"), ("Requests", "الطلبات"),
                        ("Calendars", "التقاويم"), ("Automatic Rules", "القواعد التلقائية")]:
            self.assertEqual(glossary.fix(src, "", "hr_holidays", "ar_001"), ar)
        # a module's own wording still comes first
        self.assertEqual(glossary.fix("Automatic Rules", "", "hr_attendance", "ar_001"), "قواعد الاحتساب التلقائي")
