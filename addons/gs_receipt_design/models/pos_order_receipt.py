# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import models
from odoo.tools.misc import formatLang

# every other number on the receipt is written 0-9
LATIN_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


class PosOrderReceipt(models.AbstractModel):
    _inherit = "pos.order.receipt"

    def order_receipt_generate_data(self, basic_receipt=False):
        data = super().order_receipt_generate_data(basic_receipt)
        design = self.config_id.sudo().gs_receipt_design_id
        data["gs"] = self._gs_receipt_data(design, data, basic_receipt) if design else False
        return data

    def _gs_receipt_data(self, design, data, basic):
        """The values printed by the design. The register computes the same ones in
        static/src/app/receipt_data.js; keep the two alike."""
        self.ensure_one()
        cur = self.currency_id
        settings = design._gs_settings()
        labels = settings["labels"]
        sign = -1 if self.is_refund_or_negative() else 1

        def money(amount):
            return formatLang(self.env, cur.round(amount) + 0.0, digits=cur.decimal_places)

        def before_discount(line):
            return sign * line.tax_ids_after_fiscal_position.compute_all(
                line.price_unit, cur, line.qty, product=line.product_id, partner=self.partner_id)["total_included"]

        def after_discount(line):
            return sign * line.price_subtotal_incl

        lines, discount, service = [], 0.0, 0.0
        for line, row in zip(self.lines, data["lines"]):
            reward = "is_reward_line" in line._fields and line.is_reward_line and after_discount(line) < 0
            if reward:
                discount -= after_discount(line)
                continue
            if row["is_service_fee_line"]:
                service += after_discount(line)
                continue
            parts = line.combo_line_ids or line
            amount = sum(before_discount(p) for p in parts)
            if not line.combo_parent_id:
                discount += amount - sum(after_discount(p) for p in parts)
            qty = sign * line.qty
            lines.append({
                "name": row["product_data"]["display_name"], "unit": row["product_uom_name"],
                "qty": int(qty) if float(qty).is_integer() else qty,
                "price": money(amount / qty) if qty else money(0), "amount": money(amount),
                "note": line.customer_note or "", "child": bool(line.combo_parent_id),
                "weight": "" if line.combo_parent_id else "b",
            })
        total = sign * self.amount_total
        paid = sign * sum(self.payment_ids.filtered(lambda p: not p.is_change).mapped("amount"))
        change = abs(sum(self.payment_ids.filtered("is_change").mapped("amount")))
        real = self.payment_ids.filtered(lambda p: not p.is_change)
        foreign = any(p.foreign_currency_id and p.foreign_currency_id != cur for p in real)
        table = self.table_id
        partner = self.partner_id
        extra = data["extra_data"]
        cashier = (self.employee_id.sudo().name if self.employee_id else self.user_id.name) or ""
        waiter = self.gs_waiter_name or ""
        # Odoo fills the order name with its number when nobody typed one
        named = self.floating_order_name if self.floating_order_name not in (
            self.tracking_number, self.pos_reference) else ""
        return {
            **settings,
            "basic": bool(basic), "draft": self.state == "draft",
            "logo": data["image"]["logo"] if self.config_id._gs_has_logo() else False, "company": self.company_id.name,
            "address": self.config_id.receipt_address or "", "phone": self.config_id.phone or "",
            "vat": self.company_id.vat or "",
            "header": self.config_id.receipt_header or "", "footer": self.config_id.receipt_footer or "",
            "type": self.preset_id.name or (labels["dine_in"] if table else labels["takeaway"]),
            "payment": "، ".join(dict.fromkeys(real.payment_method_id.mapped("name"))),
            "number": self.pos_reference or self.name or "", "queue": self.tracking_number or "",
            "date": extra["formated_date_order"].translate(LATIN_DIGITS),
            "floor": table.floor_id.name or "", "table": str(table.table_number) if table else "",
            "guests": self.customer_count or 0,
            "note": self.general_customer_note or "",
            "lines": lines,
            "taxes": [{"name": tax["name"], "amount": money(tax["value"])} for tax in self._gs_receipt_taxes(sign)],
            "gross": money(total - service + discount), "count": extra["total_item_count"],
            "discount": money(discount), "has_discount": not cur.is_zero(discount),
            "final": money(total - service),
            "service": money(service), "has_service": not cur.is_zero(service),
            "rounding": extra["prices"]["rounding_amount"] or False,
            "paid": money(paid), "change": money(change), "has_change": not cur.is_zero(change),
            "net": money(total), "symbol": cur.symbol,
            "payments": [{"name": p["payment_method_data"]["name"], "amount": p["amount"]} for p in data["payments"]]
                        if foreign or len(real) > 1 else [],
            "waiter": waiter if waiter != cashier else "", "cashier": cashier,
            "customer": partner.name or named or "",
            "customer_phone": self.mobile or partner.phone or "",
            "loyalties": [{"name": f"{l['name']} {l['type']}", "points": l["points"]} for l in extra.get("loyalties") or []],
            "coupons": extra.get("new_coupons") or [],
            "qr": data["image"]["invoice_qr_code"] if data["conditions"]["use_self_invoicing"] else False,
            "qr_code": self.ticket_code or "",
        }

    def _gs_receipt_taxes(self, sign):
        totals = self._get_order_tax_totals()
        groups = totals["subtotals"][0]["tax_groups"] if totals["subtotals"] else []
        return [{"name": g["group_name"], "value": sign * g["tax_amount"]} for g in groups]
