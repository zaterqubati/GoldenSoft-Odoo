/** Golden Soft - mixed currencies and change in the base currency (POS frontend). */
import { patch } from "@web/core/utils/patch";
import { PosOrder } from "@point_of_sale/app/models/pos_order";

patch(PosOrder.prototype, {
    /** True when the done payment lines use more than one currency. */
    get gsHasMixedCurrencies() {
        const ids = new Set(this.payment_ids.filter((p) => !p.is_change).map((p) => p.currency.id));
        return ids.size > 1;
    },
    /**
     * Standard Odoo shows remaining/change in the currency of the first payment.
     * Mixed orders, and change when the order is fully paid, are shown in the base currency.
     */
    get orderCurrency() {
        const native = super.orderCurrency;
        if (this.config.gs_mixed_currency && this.gsHasMixedCurrencies) {
            return this.currency;
        }
        if (this.config.gs_change_in_base_currency && this.payment_ids.length && !this.hasRemainingDue) {
            return this.currency;
        }
        return native;
    },
});
