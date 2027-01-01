/** GOLDEN ERP - permission matrix: one row per screen, one column per operation, per role. */
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardActionServiceProps } from "@web/webclient/actions/action_plugin";
import { Component, onWillStart, proxy, useProps } from "@odoo/owl";

export class GsPermissionMatrix extends Component {
    static template = "gs_access.PermissionMatrix";
    props = useProps(standardActionServiceProps);

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = proxy({ data: null, dirty: false, saving: false, filter: "" });
        onWillStart(async () => {
            const roleId = this.props.action?.context?.active_id || false;
            await this.load(roleId);
        });
    }

    async load(roleId) {
        this.state.data = await this.orm.call("gs.role", "gs_matrix_data", [roleId || false]);
        this.state.dirty = false;
    }

    get rolesOptions() {
        return this.state.data.roles;
    }

    get visibleUnits() {
        const q = this.state.filter.trim();
        if (!q) {
            return this.state.data.units;
        }
        return this.state.data.units
            .map((u) => ({ ...u, rows: u.rows.filter((r) => r.screen.includes(q) || u.unit.includes(q)) }))
            .filter((u) => u.rows.length);
    }

    async onRole(ev) {
        if (this.state.dirty && !window.confirm("لم تُحفظ التغييرات. الانتقال إلى دور آخر؟")) {
            ev.target.value = this.state.data.role.id;
            return;
        }
        await this.load(parseInt(ev.target.value));
    }

    onFilter(ev) {
        this.state.filter = ev.target.value;
    }

    toggle(cell) {
        if (!this.state.data.editable || !cell) {
            return;
        }
        cell.on = !cell.on;
        this.state.dirty = true;
    }

    toggleRow(row) {
        if (!this.state.data.editable) {
            return;
        }
        const cells = Object.values(row.cells);
        const allOn = cells.every((c) => c.on);
        cells.forEach((c) => (c.on = !allOn));
        this.state.dirty = true;
    }

    toggleColumn(op) {
        if (!this.state.data.editable) {
            return;
        }
        const cells = this.visibleUnits.flatMap((u) => u.rows.map((r) => r.cells[op])).filter(Boolean);
        const allOn = cells.length && cells.every((c) => c.on);
        cells.forEach((c) => (c.on = !allOn));
        this.state.dirty = true;
    }

    toggleUnit(unit) {
        if (!this.state.data.editable) {
            return;
        }
        const cells = unit.rows.flatMap((r) => Object.values(r.cells));
        const allOn = cells.length && cells.every((c) => c.on);
        cells.forEach((c) => (c.on = !allOn));
        this.state.dirty = true;
    }

    async refreshScreens() {
        this.state.data = await this.orm.call("gs.role", "gs_matrix_refresh", [this.state.data.role.id]);
        this.state.dirty = false;
        this.notification.add("أُضيفت شاشات النظام الجديدة إلى المصفوفة.", { type: "success" });
    }

    onScope(row, ev) {
        row.scope = ev.target.value;
        this.state.dirty = true;
    }

    count(row) {
        return Object.values(row.cells).filter((c) => c.on).length;
    }

    async save() {
        const ids = [];
        const scopes = {};
        for (const unit of this.state.data.units) {
            for (const row of unit.rows) {
                for (const cell of Object.values(row.cells)) {
                    if (cell.on) {
                        ids.push(cell.id);
                    }
                }
                scopes[row.model] = row.scope || "";
            }
        }
        this.state.saving = true;
        try {
            this.state.data = await this.orm.call("gs.role", "gs_matrix_save", [this.state.data.role.id, ids, scopes]);
            this.state.dirty = false;
            this.notification.add("حُفظت صلاحيات الدور، وطُبّقت على مستخدميه فوراً.", { type: "success" });
        } catch (e) {
            this.notification.add(e?.data?.message || String(e), { type: "danger", sticky: true });
        } finally {
            this.state.saving = false;
        }
    }

    async copyRole() {
        const action = await this.orm.call("gs.role", "action_copy_role", [[this.state.data.role.id]]);
        await this.load(action.res_id);
        this.notification.add("نُسخ الدور. عدّل النسخة ثم احفظ.", { type: "info" });
    }

    scopeLabel(key) {
        const found = this.state.data.scopes.find((s) => s[0] === key);
        return found ? found[1] : "";
    }
}

registry.category("actions").add("gs_access_matrix", GsPermissionMatrix);
