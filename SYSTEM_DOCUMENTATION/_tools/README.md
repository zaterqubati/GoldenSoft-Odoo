# إعادة توليد التوثيق

لا تُحمَّل هذه الأدوات في Odoo، ولا تغيّر شيئاً في النظام.

1. **جمع المعلومات:** `inventory.py` يُشغَّل بـ `odoo shell` على نسخة اختبار، ويكتب `inventory.json`. و`shots.py` (Playwright) يلتقط الصور المرقمة. كلاهما يُشغَّل في GitHub Actions على الفرعين `ci/docs` و`ci/docs-inv`، وتُنشر النتائج في `shots/docs` و`shots/docs-inv`.
2. **كتابة الملفات:** `gen.py <المجلد المجموع> hand <مجلد الإخراج>` يكتب ملفات Markdown. والفصول المكتوبة باليد في `hand/`.
3. **بناء الدليل:** `build_pdf.py <مجلد الإخراج> <مجلد عمل>` يبني الدليل PDF بـ pandoc وChrome.
