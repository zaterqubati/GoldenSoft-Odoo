# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""The design of the thermal receipt.

One record is one design; each register picks one. The same QWeb template prints it at the register
(converted to JavaScript, as Odoo does with its own receipt), on the server, and in the preview.
"""
from odoo import api, fields, models
from odoo.tools.image import image_data_uri
from odoo.tools.misc import formatLang

# label key: (Arabic, English)
LABELS = {
    "draft": ("فاتورة مبدئية - غير مدفوعة", "Bill - not paid yet"),
    "date": ("التاريخ", "Date"),
    "table": ("طاولة رقم", "Table"),
    "guests": ("الأشخاص", "Guests"),
    "queue": ("رقم الطلب", "Order no."),
    "note": ("ملاحظة", "Note"),
    "item": ("الصنف", "Item"),
    "unit": ("الوحدة", "Unit"),
    "qty": ("الكمية", "Qty"),
    "price": ("السعر", "Price"),
    "amount": ("الإجمالي", "Amount"),
    "gross": ("الإجمالي", "Total"),
    "count": ("عدد الأصناف", "Items"),
    "discount": ("الخصم", "Discount"),
    "final": ("الإجمالي النهائي", "Net total"),
    "service": ("الخدمات", "Service"),
    "rounding": ("فرق التقريب", "Rounding"),
    "paid": ("المبلغ المدفوع", "Paid"),
    "change": ("الباقي", "Change"),
    "net": ("الصافي", "Total due"),
    "waiter": ("النادل", "Waiter"),
    "cashier": ("الكاشير", "Cashier"),
    "customer": ("العميل", "Customer"),
    "phone": ("هاتف", "Tel"),
    "vat": ("الرقم الضريبي", "Tax no."),
    "tax": ("ضريبة", "Tax"),
    "dine_in": ("محلي", "Dine in"),
    "takeaway": ("سفري", "Takeaway"),
}
SCALE = {"small": 0.8, "normal": 0.95, "large": 1.1}
SHOW = ("logo", "company", "phone", "vat", "type", "payment", "number", "number_bottom", "queue", "date", "table",
        "guests", "note", "unit", "price", "taxes", "count", "discount", "service", "paid", "waiter", "cashier",
        "customer", "qr", "zero", "borders")


class GsReceiptDesign(models.Model):
    _name = "gs.receipt.design"
    _description = "تصميم الفاتورة الحرارية"
    _order = "sequence, id"

    name = fields.Char("اسم التصميم", required=True)
    sequence = fields.Integer(default=10)
    active = fields.Boolean(default=True)
    config_ids = fields.One2many("pos.config", "gs_receipt_design_id", "يُطبع في الكاشيرات")
    paper = fields.Selection([("80", "80 مم"), ("58", "58 مم")], "عرض الورق", default="80", required=True)
    size = fields.Selection([("small", "صغير"), ("normal", "متوسط"), ("large", "كبير")], "حجم الخط",
                            default="normal", required=True)
    language = fields.Selection([("ar", "عربي"), ("en", "إنجليزي"), ("both", "عربي وإنجليزي")], "لغة الفاتورة",
                                default="ar", required=True)
    logo_size = fields.Selection([("30", "صغير"), ("50", "متوسط"), ("80", "كبير")], "حجم الشعار",
                                 default="50", required=True)
    top_text = fields.Text("نص أعلى الفاتورة")
    price_note = fields.Char("ملاحظة الأسعار", default="السعر شامل الضريبة")
    footer_text = fields.Text("نص أسفل الفاتورة", default="شكراً لزيارتكم")

    show_logo = fields.Boolean("الشعار", default=True)
    show_company = fields.Boolean("اسم المطعم", default=True)
    show_phone = fields.Boolean("العنوان والهاتف", default=True)
    show_vat = fields.Boolean("الرقم الضريبي", default=False)
    show_type = fields.Boolean("نوع الطلب (محلي، سفري، توصيل)", default=True)
    show_payment = fields.Boolean("طريقة الدفع", default=True)
    show_number = fields.Boolean("رقم الفاتورة في الأعلى", default=True)
    show_number_bottom = fields.Boolean("رقم الفاتورة في الأسفل", default=True)
    show_queue = fields.Boolean("رقم الطلب بخط كبير", default=False)
    show_date = fields.Boolean("التاريخ والوقت", default=True)
    show_table = fields.Boolean("الصالة والطاولة", default=True)
    show_guests = fields.Boolean("عدد الأشخاص", default=False)
    show_note = fields.Boolean("الملاحظات", default=True)
    show_unit = fields.Boolean("عمود الوحدة", default=True)
    show_price = fields.Boolean("عمود السعر", default=True)
    show_taxes = fields.Boolean("الضرائب والرسوم", default=True)
    show_count = fields.Boolean("عدد الأصناف", default=True)
    show_discount = fields.Boolean("الخصم", default=True)
    show_service = fields.Boolean("الخدمات", default=True)
    show_paid = fields.Boolean("المدفوع والباقي", default=True)
    show_waiter = fields.Boolean("اسم النادل", default=True)
    show_cashier = fields.Boolean("اسم الكاشير", default=True)
    show_customer = fields.Boolean("اسم العميل وهاتفه", default=True)
    show_qr = fields.Boolean("رمز QR لطلب الفاتورة عبر الموقع", default=False,
                             help="يحتاج أن يكون النظام متاحاً للعميل عبر الإنترنت.")
    show_zero = fields.Boolean("إظهار البنود الصفرية (خصم 0، خدمات 0)", default=True)
    show_borders = fields.Boolean("إطارات وخطوط", default=True)

    preview = fields.Html("المعاينة", compute="_compute_preview", sanitize=False)

    def _gs_labels(self):
        self.ensure_one()
        if self.language == "both":
            return {k: f"{ar} {en}" for k, (ar, en) in LABELS.items()}
        return {k: v[1 if self.language == "en" else 0] for k, v in LABELS.items()}

    def _gs_settings(self):
        """Everything the template needs from the design, as plain values (also sent to the register)."""
        self.ensure_one()
        scale = SCALE[self.size] * (0.78 if self.paper == "58" else 1)
        return {
            "dir": "ltr" if self.language == "en" else "rtl",
            "font": f"font-size: {scale:.2f}em;",
            "logo_style": f"width: {self.logo_size}%;",
            # plain strings: the server and the register read a class written as a dictionary differently
            "frame": "framed" if self.show_borders else "plain",
            "top_text": self.top_text or "",
            "price_note": self.price_note or "",
            "footer_text": self.footer_text or "",
            "show": {key: bool(self[f"show_{key}"]) for key in SHOW},
            "labels": self._gs_labels(),
        }

    @api.depends("paper", "size", "language", "logo_size", "top_text", "price_note", "footer_text", "config_ids",
                 *[f"show_{key}" for key in SHOW])
    def _compute_preview(self):
        for rec in self:
            rec.preview = self.env["ir.qweb"]._render("gs_receipt_design.preview", {
                "gs": rec._gs_sample(), "paper_width": 360 if rec.paper == "58" else 512})

    def _gs_sample(self):
        """A sale like those of a restaurant, to show the design before any order exists."""
        config = self.config_ids[:1]._origin or self.env["pos.config"].search([], limit=1)
        company = config.company_id or self.env.company
        currency = company.currency_id

        def money(amount):
            return formatLang(self.env, amount, digits=currency.decimal_places)
        english = self.language == "en"
        return {
            **self._gs_settings(),
            "basic": False, "draft": False,
            "logo": image_data_uri(config.logo) if config.logo and config._gs_has_logo() else False,
            "company": company.name, "address": config.receipt_address or "", "phone": config.phone or "",
            "vat": company.vat or "", "header": config.receipt_header or "", "footer": config.receipt_footer or "",
            "type": self._gs_labels()["dine_in"], "payment": "Cash" if english else "نقدي",
            "number": "2612-001-000125", "queue": "125",
            "date": "27/12/2026 09:07 PM",
            "floor": "Main hall" if english else "الصالة الرئيسية", "table": "118", "guests": 4,
            "note": "Extra bread" if english else "زيادة خبز",
            "lines": [
                {"name": "Lamb mandi" if english else "مندي لحم", "unit": "Quarter" if english else "ربع", "qty": 2,
                 "price": money(6500), "amount": money(13000), "note": "", "child": False, "weight": "b"},
                {"name": "Mango juice" if english else "عصير مانجو", "unit": "Glass" if english else "كأس", "qty": 1,
                 "price": money(1200), "amount": money(1200), "note": "No sugar" if english else "بدون سكر", "child": False, "weight": "b"},
            ],
            "taxes": [{"name": "Tourism fee 3%" if english else "رسوم سياحة 3%", "amount": money(396.12)}],
            "gross": money(14200), "count": 3, "discount": money(600), "has_discount": True, "final": money(13600),
            "service": money(0), "has_service": False, "rounding": False,
            "paid": money(14000), "change": money(400), "has_change": True, "net": money(13600), "symbol": currency.symbol,
            "payments": [], "waiter": "Ahmed Saleh" if english else "أحمد صالح", "cashier": "Ali Omar" if english else "علي عمر",
            "customer": "", "customer_phone": "", "loyalties": [], "coupons": [],
            "qr": False, "qr_code": "",
        }
