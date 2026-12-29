/**
 * GOLDEN ERP - entry screens in the style of the accounting systems our customers know (Onyx Pro):
 * a fixed toolbar on top of every form, function keys, Enter goes to the next field,
 * and a status bar at the bottom (record n of m, mode, user, keys).
 */
import { _t } from "@web/core/l10n/translation";
import { user } from "@web/core/user";
import { patch } from "@web/core/utils/patch";
import { render } from "@web/owl2/utils";
import { FormController } from "@web/views/form/form_controller";
import { onMounted, onWillUnmount, proxy } from "@odoo/owl";

const SIDE_KEY = "gs_side_list";
function sidePref() {
    try {
        return window.localStorage.getItem(SIDE_KEY) !== "0";
    } catch {
        return true;
    }
}

// the keys; F5, F6, F7, F11 and F12 belong to the browser, so they are left alone
export const GS_KEYS = {
    save: (ev) => ev.key === "F10" || ((ev.ctrlKey || ev.metaKey) && !ev.altKey && ev.key.toLowerCase() === "s"),
    create: (ev) => ev.key === "F2",
    edit: (ev) => ev.key === "F4",
    search: (ev) => ev.key === "F8",
    remove: (ev) => (ev.ctrlKey || ev.metaKey) && ev.key === "Delete",
    print: (ev) => (ev.ctrlKey || ev.metaKey) && !ev.altKey && ev.key.toLowerCase() === "p",
};

const SKIP_ENTER = ".o_field_x2many_list, .o_list_renderer, .o_field_html, .o-autocomplete--dropdown-menu, .o_datetime_picker, .note-editable, .odoo-editor-editable";

patch(FormController.prototype, {
    // a saved record opens locked, as in the desktop systems: the user presses تعديل (F4) to change it
    get modelParams() {
        const params = super.modelParams;
        if (!this.env.inDialog && params.config.resId && params.config.mode === "edit") {
            params.config.mode = "readonly";
        }
        return params;
    },

    setup() {
        super.setup(...arguments);
        // not on the settings screens: they have their own حفظ / تراجع
        this.gsBar = !this.env.inDialog && this.props.resModel !== "res.config.settings";
        this.gsPrintOpen = false;
        this.gsUserName = user.name;
        if (!this.gsBar) {
            return;
        }
        // the records of the screen in a list beside the form, with a search by name or number
        this.gsSide = proxy({ open: sidePref() && window.innerWidth >= 992, query: "", rows: [], loadedFor: "" });
        this.gsSearchTimer = null;
        const onKey = (ev) => this.gsOnKeydown(ev);
        onMounted(() => window.addEventListener("keydown", onKey, true));
        onWillUnmount(() => window.removeEventListener("keydown", onKey, true));
    },

    // ---- what the bar shows
    get gsRecord() {
        return this.model.root;
    },
    get gsPosition() {
        const root = this.model.root;
        if (root.isNew) {
            return { index: 0, total: root.resIds.length };
        }
        return { index: root.resIds.indexOf(root.resId) + 1, total: root.resIds.length };
    },
    get gsMode() {
        const root = this.model.root;
        if (root.isNew) {
            return _t("Adding");
        }
        return root.isInEdition ? _t("Editing") : _t("Viewing");
    },
    get gsEditing() {
        return this.model.root.isNew || this.model.root.isInEdition;
    },
    // the screen's name (العملاء, فاتورة مبيعات...), as on the desktop systems' title strip
    get gsTitle() {
        const crumbs = this.env.config.breadcrumbs || [];
        if (crumbs.length > 1 && crumbs[0].name) {
            return crumbs[0].name;
        }
        return (this.env.config.getDisplayName && this.env.config.getDisplayName()) || "";
    },
    get gsCanDelete() {
        return Boolean(this.archInfo.activeActions.delete) && !this.model.root.isNew;
    },
    get gsPrintItems() {
        return (this.props.info.actionMenus && this.props.info.actionMenus.print) || [];
    },
    get gsCanSearch() {
        const entries = this.env.config.viewSwitcherEntries || [];
        return entries.some((v) => v.type === "list" || v.type === "kanban") || (this.env.config.breadcrumbs || []).length > 1;
    },

    // ---- the list beside the form
    get gsSideRows() {
        const ids = this.model.root.resIds.slice(0, 300);
        const key = this.gsSide.query ? "q:" + this.gsSide.query : "ids:" + ids.join(",");
        if (this.gsSide.open && this.gsSide.loadedFor !== key) {
            this.gsSide.loadedFor = key;
            this.gsLoadSide(ids);
        }
        return this.gsSide.rows;
    },
    async gsLoadSide(ids) {
        const model = this.props.resModel;
        let rows = [];
        try {
            if (this.gsSide.query) {
                const found = await this.orm.call(model, "name_search", [], { name: this.gsSide.query, limit: 80 });
                rows = found.map(([id, name]) => ({ id, name }));
            } else if (ids.length) {
                const recs = await this.orm.read(model, ids, ["display_name"]);
                const byId = Object.fromEntries(recs.map((r) => [r.id, r.display_name]));
                rows = ids.filter((id) => id in byId).map((id) => ({ id, name: byId[id] }));
            }
        } catch {
            rows = [];
        }
        this.gsSide.rows = rows;
    },
    gsToggleSide() {
        this.gsSide.open = !this.gsSide.open;
        try {
            window.localStorage.setItem(SIDE_KEY, this.gsSide.open ? "1" : "0");
        } catch {
            // private mode
        }
    },
    gsSideSearch(ev) {
        const value = ev.target.value.trim();
        clearTimeout(this.gsSearchTimer);
        this.gsSearchTimer = setTimeout(() => {
            this.gsSide.query = value;
        }, 300);
    },
    async gsOpenRow(row) {
        const root = this.model.root;
        if (row.id === root.resId) {
            return;
        }
        const resIds = root.resIds;
        const offset = resIds.indexOf(row.id);
        if (offset >= 0) {
            await this.onPagerUpdate({ offset, resIds });
        } else {
            await this.model.load({ resId: row.id, resIds: [...resIds, row.id] });
        }
        if (!this.model.root.isNew && this.model.root.isInEdition) {
            await this.model.root.switchMode("readonly");
        }
    },

    // ---- the buttons
    async gsNew() {
        await this.create();
        if (!this.model.root.isInEdition) {
            await this.model.root.switchMode("edit");
        }
        this.gsFocusFirst();
    },
    async gsEdit() {
        if (!this.canEdit || this.model.root.isNew || this.model.root.isInEdition) {
            return;
        }
        await this.model.root.switchMode("edit");
        this.gsFocusFirst();
    },
    async gsSave() {
        const saved = await this.saveButtonClicked();
        if (saved !== false && !this.model.root.isNew && this.model.root.isInEdition) {
            await this.model.root.switchMode("readonly");
        }
        return saved;
    },
    async gsUndo() {
        await this.discard();
        if (!this.model.root.isNew && this.model.root.isInEdition) {
            await this.model.root.switchMode("readonly");
        }
    },
    async gsView() {
        const entries = this.env.config.viewSwitcherEntries || [];
        const target = entries.find((v) => v.type === "list") || entries.find((v) => v.type === "kanban");
        if (target) {
            await this.actionService.switchView(target.type);
        } else {
            this.env.config.historyBack();
        }
    },
    async gsDelete() {
        if (this.gsCanDelete) {
            return this.deleteRecord();
        }
    },
    async gsSearch() {
        const entries = this.env.config.viewSwitcherEntries || [];
        const target = entries.find((v) => v.type === "list") || entries.find((v) => v.type === "kanban");
        if (target) {
            await this.actionService.switchView(target.type);
            setTimeout(() => document.querySelector(".o_searchview_input")?.focus(), 150);
        } else {
            this.env.config.historyBack();
        }
    },
    async gsMove(step) {
        const root = this.model.root;
        if (root.isNew) {
            return;
        }
        const resIds = root.resIds;
        const here = resIds.indexOf(root.resId);
        // step: -1 / +1 one record, "first" / "last" the ends
        const offset = step === "first" ? 0 : step === "last" ? resIds.length - 1 : here + step;
        if (offset < 0 || offset >= resIds.length || offset === here) {
            return;
        }
        await this.onPagerUpdate({ offset, resIds });
        if (!this.model.root.isNew && this.model.root.isInEdition) {
            await this.model.root.switchMode("readonly");
        }
    },
    async gsPrint(item) {
        const items = this.gsPrintItems;
        if (!item) {
            if (!items.length) {
                this.env.services.notification.add(_t("This screen has no print form."), { type: "warning" });
                return;
            }
            if (items.length > 1) {
                this.gsPrintOpen = !this.gsPrintOpen;
                render(this);
                return;
            }
            item = items[0];
        }
        this.gsPrintOpen = false;
        render(this);
        const saved = await this.model.root.save();
        if (saved === false || !this.model.root.resId) {
            return;
        }
        const resId = this.model.root.resId;
        return this.actionService.doAction(item.id, {
            additionalContext: { active_id: resId, active_ids: [resId], active_model: this.props.resModel },
        });
    },
    gsExit() {
        return this.actionService.doAction("gs_home.action_gs_home", { clearBreadcrumbs: true });
    },

    // ---- keyboard
    gsIsActive() {
        const el = this.rootRef();
        return el && el.isConnected && this.ui.activeElement === document && !document.querySelector(".modal");
    },
    gsOnKeydown(ev) {
        if (!this.gsIsActive() || ev.defaultPrevented) {
            return;
        }
        let action = null;
        if (GS_KEYS.save(ev)) {
            action = () => this.gsSave();
        } else if (GS_KEYS.edit(ev) && this.canEdit) {
            action = () => this.gsEdit();
        } else if (GS_KEYS.create(ev) && this.canCreate) {
            action = () => this.gsNew();
        } else if (GS_KEYS.search(ev) && this.gsCanSearch) {
            action = () => this.gsSearch();
        } else if (GS_KEYS.remove(ev) && this.gsCanDelete) {
            action = () => this.gsDelete();
        } else if (GS_KEYS.print(ev)) {
            action = () => this.gsPrint();
        } else if (ev.key === "Enter" && !ev.shiftKey && !ev.ctrlKey && !ev.altKey && !ev.metaKey) {
            if (this.gsNextField(ev.target)) {
                ev.preventDefault();
                ev.stopPropagation();
            }
            return;
        }
        if (action) {
            ev.preventDefault();
            ev.stopPropagation();
            action();
        }
    },
    gsFields() {
        const root = this.rootRef();
        if (!root) {
            return [];
        }
        const sheet = root.querySelector(".o_form_sheet") || root;
        return [...sheet.querySelectorAll("input, select, textarea")].filter(
            (el) =>
                !el.disabled &&
                !el.readOnly &&
                el.type !== "hidden" &&
                el.type !== "file" &&
                el.offsetParent !== null &&
                !el.closest(SKIP_ENTER)
        );
    },
    gsNextField(target) {
        if (!(target instanceof HTMLInputElement || target instanceof HTMLSelectElement)) {
            return false; // a long text keeps Enter for a new line
        }
        if (target.closest(SKIP_ENTER) || document.querySelector(".o-autocomplete--dropdown-menu, .o_datetime_picker")) {
            return false; // a list of choices is open: Enter picks from it
        }
        const fields = this.gsFields();
        const i = fields.indexOf(target);
        if (i < 0) {
            return false;
        }
        const next = fields[i + 1];
        if (!next) {
            return false;
        }
        next.focus();
        if (next.select && next.type !== "checkbox" && next.type !== "radio") {
            next.select();
        }
        return true;
    },
    gsFocusFirst() {
        setTimeout(() => {
            const first = this.gsFields()[0];
            first?.focus();
        }, 50);
    },
});
