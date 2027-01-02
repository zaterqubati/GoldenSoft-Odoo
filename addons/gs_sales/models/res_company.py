from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    gs_invoice_stock = fields.Boolean(
        "فواتير المبيعات تحرك المخزون", default=True,
        help="فاتورة العميل المرحّلة من الحسابات تُخرج أصنافها المخزنية من المستودع، والإشعار الدائن يعيدها. "
             "مبيعات الكاشير تحرك المخزون بنفسها ولا تتأثر بهذا الخيار.")
    gs_warehouse_id = fields.Many2one(
        "stock.warehouse", "المستودع الافتراضي", domain="[('company_id', '=', id)]",
        help="المستودع الذي تُصرف منه أصناف فواتير المبيعات في هذا الفرع إن لم يُختر غيره في الفاتورة.")
