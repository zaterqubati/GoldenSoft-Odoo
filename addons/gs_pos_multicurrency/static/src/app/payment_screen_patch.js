/** Golden Soft - allow adding a payment line in another currency than the first one. */
import { patch } from "@web/core/utils/patch";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { _t } from "@web/core/l10n/translation";

patch(PaymentScreen.prototype, {
    async addNewPaymentLine(paymentMethod, args = {}) {
        const currency = args.currency || this.pos.config.currency_id;
        const first = this.paymentLines[0];
        if (!this.pos.config.gs_mixed_currency || !first || first.currency === currency) {
            return super.addNewPaymentLine(...arguments);
        }
        // Standard Odoo refuses a second currency on the same order: add the line ourselves.
        const states = paymentMethod.getPaymentInterfaceStates({ order: this.currentOrder });
        if (!states.status) {
            this.dialog.add(AlertDialog, { title: _t("Payment"), body: states.message });
            return false;
        }
        const result = this.currentOrder.addPaymentline(paymentMethod, args);
        if (!result.status) {
            this.dialog.add(AlertDialog, { title: _t("Payment"), body: result.data, size: result.size });
            return false;
        }
        this.numberBuffer.set(result.data.amount_currency
            ? result.data.amount_currency.toString()
            : result.data.amount.toString());
        return true;
    },
});
