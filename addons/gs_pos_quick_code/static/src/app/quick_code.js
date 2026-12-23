/** Golden Soft - add an item by typing its number: "12" Enter, or "3*12" for three of item 12. */
import { patch } from "@web/core/utils/patch";
import { ProductScreen } from "@point_of_sale/app/screens/product_screen/product_screen";
import { NumberPopup } from "@point_of_sale/app/components/popups/number_popup/number_popup";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";

const QTY = /^\s*(\d+(?:[.,]\d+)?)\s*[*xX×]\s*(\S+)\s*$/;

export function gsParseQuickCode(text) {
    const value = (text || "").trim();
    if (!value) {
        return null;
    }
    const m = value.match(QTY);
    if (m) {
        return { qty: parseFloat(m[1].replace(",", ".")), code: m[2] };
    }
    return { qty: 1, code: value };
}

patch(ProductScreen.prototype, {
    gsFindByCode(code) {
        const models = this.pos.models;
        const same = (v) => v && String(v).trim().toLowerCase() === code.toLowerCase();
        const templates = models["product.template"].getAll().filter((t) => same(t.default_code));
        if (templates.length) {
            return { template: templates[0], count: templates.length };
        }
        const variants = models["product.product"].getAll().filter((p) => same(p.default_code) || same(p.barcode));
        if (variants.length) {
            return { template: variants[0].product_tmpl_id, variant: variants[0], count: variants.length };
        }
        return null;
    },

    async gsAddByCode(text) {
        const parsed = gsParseQuickCode(text);
        if (!parsed) {
            return false;
        }
        const found = this.gsFindByCode(parsed.code);
        if (!found || !parsed.qty) {
            this.sound?.play("scan-error");
            this.notification.add(`لا يوجد صنف بالرقم ${parsed.code}`, { type: "danger" });
            return false;
        }
        if (found.count > 1) {
            this.notification.add(`أكثر من صنف بالرقم ${parsed.code}، أُضيف أولها. صحّح الأرقام من شاشة الأصناف.`, { type: "warning" });
        }
        if (!(await this.pos.canAddProductToCurrentOrder(found.template))) {
            return false;
        }
        const options = found.variant ? { presetVariant: found.variant } : {};
        const vals = { product_tmpl_id: found.template };
        if (parsed.qty !== 1) {
            vals.qty = parsed.qty;
        }
        const line = await this.pos.addLineToCurrentOrder(vals, options);
        if (line) {
            this.sound?.play("beep");
            this.showOptionalProductPopupIfNeeded(found.template);
        }
        return Boolean(line);
    },

    async gsQuickKeydown(ev) {
        if (ev.key !== "Enter") {
            return;
        }
        ev.preventDefault();
        const input = ev.target;
        const ok = await this.gsAddByCode(input.value);
        if (ok) {
            input.value = "";
        } else {
            input.select();
        }
    },

    async gsQuickPad() {
        const code = await makeAwaitable(this.dialog, NumberPopup, {
            title: "رقم الصنف",
            placeholder: "اكتب الرقم ثم تأكيد",
            confirmButtonLabel: "إضافة",
        });
        if (code) {
            await this.gsAddByCode(String(code));
        }
    },
});
