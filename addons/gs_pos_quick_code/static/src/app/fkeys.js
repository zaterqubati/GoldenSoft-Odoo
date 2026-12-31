/**
 * GOLDEN ERP - function keys at the register.
 * F2 item number box, F3 remove the chosen item, F4 one more of the chosen item, F5 cancel the order,
 * F6 print the last paid invoice again, F7 print the bill, F8 tables, F9 pay
 * (on the payment screen F9 confirms the payment). Each key does what its button does,
 * with the same permissions and the same questions.
 */
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

export const GS_KEYS = ["F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9"];

patch(PosStore.prototype, {
    async setup() {
        const result = await super.setup(...arguments);
        if (!window.__gsFKeys) {
            window.__gsFKeys = true;
            window.addEventListener("keydown", (ev) => this.gsOnFKey(ev), true);
        }
        return result;
    },

    gsOnFKey(ev) {
        if (!GS_KEYS.includes(ev.key) || ev.ctrlKey || ev.altKey || ev.metaKey) {
            return;
        }
        // a question or a window is open: leave the keys to it
        if (document.querySelector(".modal.show, .modal-dialog, .o_dialog")) {
            return;
        }
        const onProducts = document.querySelector(".pos .product-screen");
        const onPayment = document.querySelector(".pos .payment-screen");
        if (!onProducts && !onPayment) {
            return;
        }
        ev.preventDefault();
        ev.stopPropagation();
        if (onPayment) {
            if (ev.key === "F9") {
                document.querySelector(".payment-screen .validation-button:not([disabled])")?.click();
            }
            return;
        }
        this.gsProductKey(ev.key);
    },

    async gsProductKey(key) {
        const order = this.getOrder();
        const line = order?.getSelectedOrderline?.();
        switch (key) {
            case "F2": {
                const box = document.querySelector(".gs-quick-code-input");
                box?.focus();
                box?.select();
                return;
            }
            case "F3": {
                if (!line) {
                    return;
                }
                if (this.disallowLineQuantityChange?.()) {
                    // not allowed to lower it here: Odoo's own question (manager) decides
                    this.numpadMode = "quantity";
                    document.querySelector(".product-screen .numpad-button[value='⌫']")?.click();
                    return;
                }
                order.removeOrderline(line);
                const last = order.getLastOrderline?.();
                if (last) {
                    this.selectOrderLine?.(order, last);
                }
                return;
            }
            case "F4": {
                if (line && !line.isTipLine?.()) {
                    line.setQuantity(line.getQuantity() + 1);
                }
                return;
            }
            case "F5": {
                if (order) {
                    await this.onDeleteOrder(order);
                }
                return;
            }
            case "F6": {
                const paid = this.models["pos.order"]
                    .filter((o) => o.finalized && o.config_id?.id === this.config.id)
                    .sort((a, b) => String(a.date_order).localeCompare(String(b.date_order)) || a.id - b.id);
                const last = paid.at(-1);
                if (!last) {
                    this.notification.add("لا توجد فاتورة مدفوعة بعد لإعادة طباعتها.", { type: "warning" });
                    return;
                }
                await this.ticketPrinter.printOrderReceipt({ order: last });
                return;
            }
            case "F7": {
                if (!order || order.isEmpty()) {
                    return;
                }
                this.addPendingOrder([order.id]);
                await this.syncAllOrders();
                await this.ticketPrinter.printOrderReceipt({ order: this.getOrder(), printBillActionTriggered: true });
                return;
            }
            case "F8": {
                if (this.config.module_pos_restaurant) {
                    this.navigate("FloorScreen", {});
                }
                return;
            }
            case "F9": {
                if (order && !order.isEmpty()) {
                    await this.pay();
                }
                return;
            }
        }
    },
});
