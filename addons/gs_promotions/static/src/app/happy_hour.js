/** Golden Soft - offers limited to days and hours (checked again on the server). */
import { patch } from "@web/core/utils/patch";
import { PosOrder } from "@point_of_sale/app/models/pos_order";

// JavaScript's getDay(): Sunday = 0
const DAYS = ["gs_sun", "gs_mon", "gs_tue", "gs_wed", "gs_thu", "gs_fri", "gs_sat"];

export function gsOfferOnAt(program, when) {
    if (!program?.gs_hours) {
        return true;
    }
    const hour = when.getHours() + when.getMinutes() / 60;
    const start = program.gs_hour_from;
    const end = program.gs_hour_to;
    const day = when.getDay();
    if (start < end) {
        return Boolean(program[DAYS[day]]) && hour >= start && hour < end;
    }
    if (hour >= start) {
        return Boolean(program[DAYS[day]]);
    }
    return hour < end && Boolean(program[DAYS[(day + 6) % 7]]);
}

patch(PosOrder.prototype, {
    isProgramPricelistValid(program) {
        return super.isProgramPricelistValid(program) && gsOfferOnAt(program, new Date());
    },
});
