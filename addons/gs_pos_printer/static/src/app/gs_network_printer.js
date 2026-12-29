/** GOLDEN ERP - ESC/POS network printer: the ticket image goes through the Odoo server. */
import { patch } from "@web/core/utils/patch";
import { _t } from "@web/core/l10n/translation";
import { BasePrinter } from "@point_of_sale/app/utils/printer/base_printer";
import { PosTicketPrinterPlugin } from "@point_of_sale/app/plugins/pos_ticket_printer_plugin";

export class GsNetworkPrinter extends BasePrinter {
    setup({ printer, data }) {
        super.setup(...arguments);
        this.data = data;
    }

    async sendPrintingJob(img) {
        const canvas = img instanceof HTMLCanvasElement ? img : null;
        if (!canvas) {
            return { result: false, canRetry: false, errorCode: "unsupported" };
        }
        const image = canvas.toDataURL("image/png").split(",")[1];
        const res = await this.data.call("pos.printer", "gs_print_image", [[this.id], image]);
        this.lastError = res.error;
        return { result: res.result, canRetry: true, errorCode: res.error };
    }

    async openCashbox() {
        return this.data.call("pos.printer", "gs_open_cashbox", [[this.id]]);
    }

    getResultsError(printResult) {
        return {
            successful: false,
            canRetry: true,
            message: {
                title: _t("Printing failed"),
                body: (printResult && printResult.errorCode) || this.lastError || _t("The printer did not answer."),
            },
        };
    }
}

patch(PosTicketPrinterPlugin.prototype, {
    async createPrinterInstance(printer) {
        if (printer.printer_type === "gs_escpos" || printer.printer_type === "gs_windows") {
            return new GsNetworkPrinter({ printer, data: this.data });
        }
        return super.createPrinterInstance(...arguments);
    },
});
