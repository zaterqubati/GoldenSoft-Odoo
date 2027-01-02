from odoo import _, api, fields, models
from odoo.exceptions import UserError


# currency names in Arabic when Odoo's are left in English (Rial, Dollar...)
AR_UNITS = {
    "YER": ("ريال", "فلس"), "SAR": ("ريال", "هللة"), "USD": ("دولار", "سنت"), "EUR": ("يورو", "سنت"),
    "AED": ("درهم", "فلس"), "OMR": ("ريال", "بيسة"), "KWD": ("دينار", "فلس"), "EGP": ("جنيه", "قرش"),
}


def amount_in_words(currency, amount, lang):
    """The amount written out in Arabic, as at the bottom of the desktop systems' invoices:
    «ألف وخمسمائة ريال فقط لا غير». Empty when the words library is missing."""
    if not currency:
        return ""
    env = currency.env
    if not lang or not env["res.lang"].sudo().search_count([("code", "=", lang), ("active", "=", True)]):
        lang = env.user.lang or "en_US"
    words = currency.with_context(lang=lang).amount_to_text(abs(amount or 0))
    if words and lang.startswith("ar") and currency.name in AR_UNITS:
        unit, sub = AR_UNITS[currency.name]
        if currency.currency_unit_label:
            words = words.replace(currency.currency_unit_label, unit)
        if currency.currency_subunit_label:
            words = words.replace(currency.currency_subunit_label, sub)
        words = words.replace(" and ", " و")
    return f"{words} فقط لا غير" if words else ""


class AccountMove(models.Model):
    _inherit = "account.move"

    # shown in the coloured boxes at the bottom of an invoice; computed, nothing stored
    gs_total_qty = fields.Float("إجمالي الكميات", compute="_compute_gs_totals")
    gs_total_discount = fields.Monetary("إجمالي الخصم", compute="_compute_gs_totals", currency_field="currency_id")
    gs_amount_words = fields.Char("المبلغ كتابةً", compute="_compute_gs_totals")

    @api.depends("invoice_line_ids.quantity", "invoice_line_ids.price_unit", "invoice_line_ids.discount",
                 "amount_total", "currency_id")
    def _compute_gs_totals(self):
        lang = self.env.context.get("lang") or self.env.user.lang
        for move in self:
            lines = move.invoice_line_ids.filtered(lambda l: l.display_type == "product")
            move.gs_total_qty = sum(lines.mapped("quantity"))
            move.gs_total_discount = sum(l.price_unit * l.quantity * (l.discount or 0) / 100 for l in lines)
            move.gs_amount_words = amount_in_words(move.currency_id, move.amount_total, lang) if move.is_invoice(True) else ""

    def _post(self, soft=True):
        """Refuse to post in a suspended branch, or on a heading account that takes no entries."""
        for move in self:
            if move.company_id.gs_state == "suspended":
                raise UserError(_("الفرع «%s» موقوف، فلا تُرحَّل فيه قيود ولا فواتير. أعد تفعيله من شاشة الفروع.",
                                  move.company_id.name))
            heading = move.line_ids.account_id.filtered(lambda a: not a.gs_allow_posting)
            if heading:
                raise UserError(_("لا يمكن الترحيل على الحساب الرئيسي «%s» لأنه لا يقبل الحركة. اختر أحد حساباته الفرعية.",
                                  heading[0].display_name))
        return super()._post(soft=soft)
