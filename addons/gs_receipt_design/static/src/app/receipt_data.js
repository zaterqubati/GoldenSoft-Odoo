/** GOLDEN ERP - the values printed by the receipt design. The server computes the same ones in
 * models/pos_order_receipt.py; keep the two alike. */
import { patch } from "@web/core/utils/patch";
import { formatCurrency } from "@web/core/currency";
import { GeneratePrinterData } from "@point_of_sale/app/utils/printer/generate_printer_data";

patch(GeneratePrinterData.prototype, {
    generateReceiptData() {
        const data = super.generateReceiptData(...arguments);
        const design = this.config._gs_receipt;
        data.gs = design ? this._gsReceiptData(design, data) : false;
        return data;
    },

    _gsReceiptData(design, data) {
        const order = this.order;
        const cur = this.currency;
        const labels = design.labels;
        const money = (amount) => formatCurrency(cur.round(amount) + 0, cur.id, { noSymbol: true });
        const sum = (list, get) => list.reduce((total, item) => total + get(item), 0);
        const before = (line) => line.priceInclNoDiscount;
        const after = (line) => line.priceIncl;
        const sign = order.orderSign || 1;

        const lines = [];
        let discount = 0;
        let service = 0;
        for (const line of order.lines) {
            if (line.is_reward_line && after(line) < 0) {
                discount -= after(line);
                continue;
            }
            if (line.isServiceFeeLine()) {
                service += after(line);
                continue;
            }
            const parts = line.combo_line_ids?.length ? [...line.combo_line_ids] : [line];
            const amount = sum(parts, before);
            if (!line.combo_parent_id) {
                discount += amount - sum(parts, after);
            }
            const qty = sign * line.qty;
            lines.push({
                name: line.getFullProductName(),
                unit: line.product_id.uom_id?.name || "",
                qty,
                price: money(qty ? amount / qty : 0),
                amount: money(amount),
                note: line.customer_note || "",
                child: Boolean(line.combo_parent_id),
                weight: line.combo_parent_id ? "" : "b",
            });
        }
        const total = sign * order.priceIncl;
        const real = order.payment_ids.filter((p) => !p.is_change);
        const change = Math.abs(order.change);
        const foreign = real.some((p) => p.isDifferentCurrency);
        const table = order.table_id;
        const partner = order.partner_id;
        const extra = data.extra_data;
        const cashier = order.employee_id?.name || order.user_id?.name || "";
        const waiter = order.gs_waiter_name || "";
        // Odoo fills the order name with its number when nobody typed one
        const named = ![String(order.tracking_number), order.pos_reference].includes(order.floating_order_name);
        const taxes = order._constructPriceData().taxDetails.subtotals[0]?.tax_groups || [];
        return {
            ...design,
            basic: Boolean(this.basicReceipt),
            draft: order.state === "draft",
            logo: design.has_logo ? data.image.logo : false,
            company: this.company.name,
            address: this.config.receipt_address || "",
            phone: this.config.phone || "",
            vat: this.company.vat || "",
            header: this.config.receipt_header || "",
            footer: this.config.receipt_footer || "",
            type: order.preset_id?.name || (table ? labels.dine_in : labels.takeaway),
            payment: [...new Set(real.map((p) => p.payment_method_id?.name).filter(Boolean))].join("، "),
            number: order.pos_reference || order.name || "",
            queue: order.tracking_number || "",
            // every other number on the receipt is written 0-9
            date: (extra.formated_date_order || "").replace(/[\u0660-\u0669]/g, (d) => d.charCodeAt(0) - 0x0660),
            floor: table?.floor_id?.name || "",
            table: table ? String(table.table_number) : "",
            guests: order.customer_count || 0,
            note: order.general_customer_note || "",
            lines,
            taxes: taxes.map((tax) => ({ name: tax.group_name, amount: money(sign * tax.tax_amount) })),
            gross: money(total - service + discount),
            count: extra.total_item_count,
            discount: money(discount),
            has_discount: !cur.isZero(discount),
            final: money(total - service),
            service: money(service),
            has_service: !cur.isZero(service),
            rounding: extra.prices.rounding_amount || false,
            paid: money(sign * sum(real, (p) => p.amount)),
            change: money(change),
            has_change: !cur.isZero(change),
            net: money(total),
            symbol: cur.symbol,
            payments:
                foreign || real.length > 1
                    ? data.payments.map((p) => ({ name: p.payment_method_data.name, amount: p.amount }))
                    : [],
            waiter: waiter !== cashier ? waiter : "",
            cashier,
            customer: partner?.name || (named ? order.floating_order_name : "") || "",
            customer_phone: order.mobile || partner?.phone || "",
            loyalties: (extra.loyalties || []).map((l) => ({ name: `${l.name} ${l.type}`, points: l.points })),
            coupons: extra.new_coupons || [],
            qr: data.conditions.use_self_invoicing ? data.image.invoice_qr_code : false,
            qr_code: order.ticket_code || "",
        };
    },
});
