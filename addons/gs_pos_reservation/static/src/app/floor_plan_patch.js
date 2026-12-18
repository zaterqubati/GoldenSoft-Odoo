/** Golden Soft - reserved tables on the register's floor plan. */
import { patch } from "@web/core/utils/patch";
import { onMounted, onWillUnmount } from "@odoo/owl";
import { FloorPlan } from "@pos_restaurant/app/screens/floor_screen/floor_plan/floor_plan";

patch(FloorPlan.prototype, {
    setup() {
        super.setup(...arguments);
        this.state.gsReservations = {};
        const load = async () => {
            try {
                this.state.gsReservations = await this.pos.data.call(
                    "gs.table.reservation", "gs_pos_upcoming", [this.pos.config.id]
                );
            } catch {
                // offline: keep the last known reservations
            }
        };
        onMounted(() => {
            load();
            this.gsReservationTimer = setInterval(load, 60000);
        });
        onWillUnmount(() => clearInterval(this.gsReservationTimer));
    },
    gsReservation(tableId) {
        return (this.state.gsReservations || {})[String(tableId)];
    },
});
