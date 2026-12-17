/** Golden Soft - count the cash drawer per currency when closing the POS. */
import { patch } from "@web/core/utils/patch";
import { onWillStart, proxy } from "@odoo/owl";
import { ClosePosPopup } from "@point_of_sale/app/components/popups/closing_popup/closing_popup";

patch(ClosePosPopup.prototype, {
    setup() {
        super.setup(...arguments);
        this.gs = proxy({ rows: [] });
        onWillStart(async () => {
            if (!this.pos.config.cash_control) {
                return;
            }
            const rows = await this.pos.data.call("pos.session", "gs_get_currency_cash_details", [
                [this.pos.session.id],
            ]);
            // only useful when the drawer can hold more than one currency
            if (rows.length > 1) {
                this.gs.rows = rows.map((r) => ({ ...r, counted: String(r.expected) }));
                this.gsSyncTotal();
            }
        });
    },
    gsParse(value) {
        const n = parseFloat(String(value).replace(/,/g, ""));
        return isNaN(n) ? 0 : n;
    },
    gsInBase(row) {
        return row.rate ? this.gsParse(row.counted) / row.rate : this.gsParse(row.counted);
    },
    gsDifference(row) {
        return this.gsParse(row.counted) - row.expected;
    },
    gsFormat(amount, row) {
        return this.pos.formatCurrency(amount, row.currency_id);
    },
    /** The standard "Cash Count" field always shows the total of the counts in the base currency. */
    gsSyncTotal() {
        const total = this.gs.rows.reduce((sum, r) => sum + this.gsInBase(r), 0);
        const cashId = this.props.default_cash_details.id;
        this.state.payments[cashId].counted = this.pos.formatCurrency(
            total,
            this.pos.config.currency_id.id,
            { noSymbol: true }
        );
    },
    async closeSession() {
        if (this.gs.rows.length) {
            const counts = Object.fromEntries(
                this.gs.rows.map((r) => [r.currency_id, this.gsParse(r.counted)])
            );
            await this.pos.data.call("pos.session", "gs_save_currency_counts", [
                [this.pos.session.id],
                counts,
            ]);
            this.gsSyncTotal();
        }
        return super.closeSession(...arguments);
    },
});
