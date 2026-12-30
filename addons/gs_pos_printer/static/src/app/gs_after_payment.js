/**
 * GOLDEN ERP - after the payment the cashier sees the paid screen (total, change, print)
 * until he presses «طلب جديد»: Odoo goes back to the products by itself after 1.5 s when the
 * receipt prints automatically, before the change can be read or a second copy printed.
 */
import { patch } from "@web/core/utils/patch";
import { FeedbackScreen } from "@point_of_sale/app/screens/feedback_screen/feedback_screen";

patch(FeedbackScreen.prototype, {
    get isAutoSkip() {
        return false;
    },
});
