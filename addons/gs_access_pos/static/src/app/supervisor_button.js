/** Golden Soft - supervisor approval: the server checks the supervisor's PIN and issues a short approval. */
import { patch } from "@web/core/utils/patch";
import { ControlButtons } from "@point_of_sale/app/screens/product_screen/control_buttons/control_buttons";
import { SelectionPopup } from "@point_of_sale/app/components/popups/selection_popup/selection_popup";
import { NumberPopup } from "@point_of_sale/app/components/popups/number_popup/number_popup";
import { AlertDialog } from "@web/core/confirmation_dialog/confirmation_dialog";
import { makeAwaitable } from "@point_of_sale/app/utils/make_awaitable_dialog";

const ACTIONS = [
    { id: 1, label: "خصم أعلى من حدّي", item: "discount" },
    { id: 2, label: "تعديل السعر", item: "price" },
    { id: 3, label: "إلغاء طلب أُرسل للمطبخ", item: "cancel" },
    { id: 4, label: "حذف صنف أُرسل للمطبخ", item: "remove" },
];

patch(ControlButtons.prototype, {
    async gsSupervisorApproval() {
        const order = this.pos.getOrder();
        if (!order) {
            return;
        }
        const action = await makeAwaitable(this.dialog, SelectionPopup, { title: "اعتماد مشرف", list: ACTIONS });
        if (!action) {
            return;
        }
        let value = 0;
        if (action === "discount") {
            const typed = await makeAwaitable(this.dialog, NumberPopup, { title: "نسبة الخصم المطلوبة %" });
            value = parseFloat(typed);
            if (!value) {
                return;
            }
        }
        const pin = await makeAwaitable(this.dialog, NumberPopup, {
            title: "الرقم السري للمشرف",
            formatDisplayedValue: (x) => x.replace(/./g, "•"),
        });
        if (!pin) {
            return;
        }
        try {
            const res = await this.pos.data.call("pos.session", "gs_pos_authorize", [
                [this.pos.session.id], order.uuid, action, pin, value,
            ]);
            this.notification.add(`اعتمدها ${res.supervisor}، صالحة ${res.minutes} دقائق. أكمل العملية الآن.`, {
                type: "success",
            });
        } catch (error) {
            this.dialog.add(AlertDialog, {
                title: "تعذر الاعتماد",
                body: error?.data?.message || "تعذر الاتصال بالخادم.",
            });
        }
    },
});
