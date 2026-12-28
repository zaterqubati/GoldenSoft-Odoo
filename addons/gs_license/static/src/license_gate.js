/** GOLDEN ERP - without a valid key the web client shows only the license screen. */
import { patch } from "@web/core/utils/patch";
import { useService } from "@web/core/utils/hooks";
import { WebClient } from "@web/webclient/webclient";
import { Component, onWillStart, proxy, t, useProps } from "@odoo/owl";

export class GsLicenseGate extends Component {
    static template = "gs_license.Gate";
    props = useProps({ status: t.object() });

    setup() {
        this.orm = useService("orm");
        this.state = proxy({ key: "", error: "", done: null, busy: false, copied: false });
    }
    setKey(ev) {
        this.state.key = ev.target.value;
    }
    get status() {
        return this.props.status;
    }
    async copy() {
        try {
            await navigator.clipboard.writeText(this.status.request_code);
            this.state.copied = true;
        } catch {
            this.state.copied = false;
        }
    }
    async activate() {
        this.state.busy = true;
        this.state.error = "";
        try {
            this.state.done = await this.orm.call("gs.license", "gs_web_activate", [this.state.key]);
            setTimeout(() => window.location.reload(), 1500);
        } catch (e) {
            this.state.error = (e.data && e.data.message) || e.message || String(e);
        } finally {
            this.state.busy = false;
        }
    }
}

WebClient.components = { ...WebClient.components, GsLicenseGate };

patch(WebClient.prototype, {
    setup() {
        super.setup(...arguments);
        this.gsGate = null;
        const orm = useService("orm");
        onWillStart(async () => {
            try {
                const status = await orm.call("gs.license", "gs_web_status", []);
                if (!status.ok) {
                    this.gsGate = status;
                    document.body.classList.add("gs-unlicensed");
                }
            } catch {
                // the server decides anyway
            }
        });
    },
});
