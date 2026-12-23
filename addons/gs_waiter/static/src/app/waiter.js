/** Golden Soft - waiter app: the waiter is told on his phone when his order is ready. */
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

const IN_APP = /GoldenSoftWaiter/.test(navigator.userAgent);

patch(PosStore.prototype, {
    async afterProcessServerData() {
        const res = await super.afterProcessServerData(...arguments);
        if (IN_APP) {
            document.body.classList.add("gs-waiter");
        }
        this.data.connectWebSocket("GS_KITCHEN_READY", (payload) => this.gsKitchenReady(payload));
        return res;
    },
    gsKitchenReady(payload) {
        const cashier = this.accessRight?.loggedCashier || this.getCashier?.();
        // a waiter's phone only hears about his own orders; the register hears about all of them
        if (IN_APP && payload.employee_id && cashier && cashier.id !== payload.employee_id) {
            return;
        }
        const where = payload.table ? `طاولة ${payload.table}` + (payload.floor ? ` · ${payload.floor}` : "") : `الطلب ${payload.order}`;
        const text = `جاهز للتقديم: ${where}`;
        this.notification.add(text, { type: "success", sticky: IN_APP });
        if (window.GsWaiter && window.GsWaiter.notify) {
            window.GsWaiter.notify("الطلب جاهز", where);
        } else if (navigator.vibrate) {
            navigator.vibrate([300, 120, 300]);
        }
    },
});
