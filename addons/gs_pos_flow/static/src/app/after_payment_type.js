/**
 * GOLDEN ERP - after a payment the register goes back to the cashier's sale type:
 * dine in (محلي) -> the tables; takeaway (سفري) or delivery (توصيل) -> a new order of that type.
 * The type is the cashier's own when the administrator set one for him, else the register's default.
 */
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

patch(PosStore.prototype, {
    gsDefaultPreset() {
        if (!this.config.use_presets) {
            return null;
        }
        // Odoo 20 keeps the signed-in employee in the access-right plugin
        const cashier = this.accessRight?.loggedCashier || this.accessRight?.cashier || this.cashier;
        let own = this.config.module_pos_hr ? cashier?.gs_pos_preset_id : null;
        if (own && typeof own !== "object") {
            // the employee is read as plain data: the type comes as its id
            own = this.models["pos.preset"].get(Array.isArray(own) ? own[0] : own) || null;
        }
        const preset = own || this.config.default_preset_id;
        if (!preset) {
            return null;
        }
        const allowed = this.config.available_preset_ids || [];
        return !allowed.length || allowed.some((p) => p.id === preset.id) || preset.id === this.config.default_preset_id?.id
            ? preset
            : this.config.default_preset_id;
    },
    orderDone(order) {
        const preset = this.gsDefaultPreset();
        if (!this.config.module_pos_restaurant || !preset) {
            return super.orderDone(...arguments);
        }
        order.setScreenData({ name: "" });
        this.searchProductWord = "";
        if ((preset.gs_kind || "dine_in") === "dine_in" && this.config.default_screen === "tables") {
            this.navigate("FloorScreen", {});
            return;
        }
        // the order is made with its type, so Odoo does not ask «نوع الطلب» after every payment
        const next = this.getEmptyOrder({ preset_id: preset });
        if (next.preset_id?.id !== preset.id) {
            next.setPreset(preset);
        }
        this.setOrder?.(next);
        this.navigate("ProductScreen", { orderUuid: next.uuid });
    },
});
