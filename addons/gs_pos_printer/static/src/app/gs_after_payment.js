/**
 * GOLDEN ERP - after the payment the cashier sees the paid screen (total, change, print)
 * until he presses «طلب جديد»: Odoo goes back to the products by itself after 1.5 s when the
 * receipt prints automatically, before the change can be read or a second copy printed.
 */
import { patch } from "@web/core/utils/patch";
import { FeedbackScreen } from "@point_of_sale/app/screens/feedback_screen/feedback_screen";
import { PaymentScreenStatus } from "@point_of_sale/app/screens/payment_screen/payment_status/payment_status";

patch(FeedbackScreen.prototype, {
    get isAutoSkip() {
        return false;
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
