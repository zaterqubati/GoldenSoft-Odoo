/** Golden Soft - who may take payment at the register (the server checks it too). */
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

const NO_PAY = "لا تملك صلاحية القبض. أرسل الطلب للمطبخ، والكاشير يقبضه.";

patch(PosStore.prototype, {
    get gsCanPay() {
        if (!this.config?.module_pos_hr) {
            return true;
        }
        const cashier = this.accessRight?.loggedCashier || this.cashier;
        return !cashier || cashier._gs_can_pay !== false;
    },
    gsNoPay() {
        this.notification.add(NO_PAY, { type: "warning" });
    },
    navigate(name, ...args) {
        if (name === "PaymentScreen" && !this.gsCanPay) {
            this.gsNoPay();
            return;
        }
        return super.navigate(name, ...args);
    },
    async pay() {
        if (!this.gsCanPay) {
            return this.gsNoPay();
        }
        return super.pay(...arguments);
    },
    async validateOrderFast() {
        if (!this.gsCanPay) {
            return this.gsNoPay();
        }
        return super.validateOrderFast(...arguments);
    },
    get showCashMoveButton() {
        return super.showCashMoveButton && this.gsCanPay;
    },
});
