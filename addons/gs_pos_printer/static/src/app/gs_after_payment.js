/**
 * GOLDEN ERP - after the payment the paid screen shows for a moment (the change in big type) and
 * the register goes back by itself to the sale screen, whether or not a receipt printer is linked:
 * 1.5 s, or 3 s when there is change to give back. A tap on the screen keeps it (to print a copy),
 * and «استمرار» goes back at once.
 */
import { patch } from "@web/core/utils/patch";
import { FeedbackScreen } from "@point_of_sale/app/screens/feedback_screen/feedback_screen";
import { PaymentScreenStatus } from "@point_of_sale/app/screens/payment_screen/payment_status/payment_status";

patch(FeedbackScreen.prototype, {
    get isAutoSkip() {
        return Boolean(this.currentOrder?.payment_ids?.length);
    },
    async _afterWaitFinished() {
        this.loading.set(false);
        if (this.isAutoSkip && !this.ignoreTimeout) {
            const delay = this.gsChange ? 3000 : 1500;
            this.timeout.set(setTimeout(() => this.goNext(), delay));
        }
    },
    // the change to give back, shown big on the paid screen
    get gsChange() {
        const order = this.currentOrder;
        const change = order ? Math.abs(order.change || 0) : 0;
        return change ? this.pos.formatCurrency(change, order.orderCurrency?.id) : "";
    },
});

// Odoo 20 shows the change with a minus sign («الباقي -36,300»): the cashier reads the amount to give
patch(PaymentScreenStatus.prototype, {
    get amountText() {
        return this.pos.formatCurrency(Math.abs(this.order.remainingDueAmount), this.order.orderCurrency.id);
    },
});
