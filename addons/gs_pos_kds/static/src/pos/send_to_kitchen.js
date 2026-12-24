/** Golden Soft - the register's "Send" button also for sections served by a kitchen screen. */
import { patch } from "@web/core/utils/patch";
import { PosConfig } from "@point_of_sale/app/models/pos_config";

patch(PosConfig.prototype, {
    get preparationCategories() {
        const set = super.preparationCategories;
        for (const id of this._gs_kds_categ_ids || this.raw?._gs_kds_categ_ids || []) {
            set.add(id);
        }
        return set;
    },
});
