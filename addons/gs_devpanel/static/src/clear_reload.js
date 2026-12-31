/**
 * GOLDEN ERP - after a screen is changed or brought back: the browser forgets the screens it
 * keeps (Odoo shows the kept copy first), then the page reloads, so the change shows at once.
 */
import { registry } from "@web/core/registry";
import { rpcBus } from "@web/core/network/rpc";

function gsDevClearReload(env, action) {
    rpcBus.trigger("CLEAR-CACHES", "get_views");
    const message = action.params?.message;
    if (message) {
        env.services.notification.add(message, { type: "success" });
    }
    env.services.action.doAction("soft_reload");
}

registry.category("actions").add("gs_dev_clear_reload", gsDevClearReload);
