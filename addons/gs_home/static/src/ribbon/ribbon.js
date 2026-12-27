/**
 * GOLDEN ERP - the systems as tabs across the top (like the desktop accounting systems):
 * a tab per system, under it the system's screens as buttons, and a row with the screens opened.
 */
import { patch } from "@web/core/utils/patch";
import { useBus, useService } from "@web/core/utils/hooks";
import { WebClient } from "@web/webclient/webclient";
import { Component, onMounted, onWillUnmount, proxy } from "@odoo/owl";

const SCREENS_KEY = "gs_open_screens";
const HIDDEN = new Set(["gs_home.menu_gs_home"]);
const MAX_SCREENS = 12;

function readScreens() {
    try {
        return JSON.parse(window.sessionStorage.getItem(SCREENS_KEY) || "[]");
    } catch {
        return [];
    }
}
// shared with the main screen's tree, so a screen opened there shows here too
export const openScreens = proxy({ list: readScreens(), current: null });

function saveScreens() {
    try {
        window.sessionStorage.setItem(SCREENS_KEY, JSON.stringify(openScreens.list));
    } catch {
        // private mode: the row lasts until the page is reloaded
    }
}

export function rememberScreen(menu, appName) {
    if (!menu || !menu.actionID) {
        return;
    }
    const list = openScreens.list.filter((s) => s.id !== menu.id);
    list.push({ id: menu.id, name: menu.name, app: appName || "" });
    openScreens.list = list.slice(-MAX_SCREENS);
    openScreens.current = menu.id;
    saveScreens();
}

export class GsRibbon extends Component {
    static template = "gs_home.Ribbon";

    setup() {
        this.menu = useService("menu");
        this.action = useService("action");
        this.screens = openScreens;
        this.state = proxy({ app: null, open: null });
        useBus(this.env.bus, "MENUS:APP-CHANGED", () => {
            this.state.app = null;
        });
        const close = (ev) => {
            if (this.state.open && !ev.target.closest(".gs-ribbon-drop")) {
                this.state.open = null;
            }
        };
        onMounted(() => window.addEventListener("click", close, true));
        onWillUnmount(() => window.removeEventListener("click", close, true));
    }

    get apps() {
        return this.menu.getApps().filter((app) => !HIDDEN.has(app.xmlid));
    }
    get activeApp() {
        const id = this.state.app || (this.menu.getCurrentApp() && this.menu.getCurrentApp().id);
        return this.apps.find((a) => a.id === id) || this.apps[0];
    }
    get sections() {
        const app = this.activeApp;
        return app ? this.menu.getMenuAsTree(app.id).childrenTree : [];
    }
    // the screens under a section, with the sub-groups' names as headers
    leaves(section) {
        const rows = [];
        const walk = (node, depth) => {
            for (const child of node.childrenTree || []) {
                if (child.childrenTree && child.childrenTree.length) {
                    rows.push({ id: child.id, name: child.name, header: true, depth });
                    walk(child, depth + 1);
                } else if (child.actionID) {
                    rows.push({ id: child.id, name: child.name, menu: child, depth });
                }
            }
        };
        walk(section, 0);
        return rows;
    }

    showApp(app) {
        this.state.app = app.id;
        this.state.open = null;
    }
    toggle(id) {
        this.state.open = this.state.open === id ? null : id;
    }
    async open(menu) {
        this.state.open = null;
        rememberScreen(menu, this.activeApp && this.activeApp.name);
        await this.menu.selectMenu(menu);
    }
    async openScreen(screen) {
        openScreens.current = screen.id;
        await this.menu.selectMenu(screen.id);
    }
    closeScreen(screen) {
        openScreens.list = openScreens.list.filter((s) => s.id !== screen.id);
        saveScreens();
        if (openScreens.current === screen.id) {
            const last = openScreens.list[openScreens.list.length - 1];
            if (last) {
                this.openScreen(last);
            } else {
                openScreens.current = null;
                this.goHome();
            }
        }
    }
    goHome() {
        this.state.open = null;
        openScreens.current = null;
        return this.action.doAction("gs_home.action_gs_home", { clearBreadcrumbs: true });
    }
}

WebClient.components = { ...WebClient.components, GsRibbon };

