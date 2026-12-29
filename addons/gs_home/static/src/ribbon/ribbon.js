/**
 * GOLDEN ERP - the systems as tabs across the top (like the desktop accounting systems):
 * a tab per system, under it the system's sections as tabs, under them the section's screens
 * as buttons (no drop-down lists), and a row with the screens opened.
 */
import { patch } from "@web/core/utils/patch";
import { useBus, useService } from "@web/core/utils/hooks";
import { WebClient } from "@web/webclient/webclient";
import { Component, proxy } from "@odoo/owl";
import { groupApps, systemSections } from "./systems";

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
        this.state = proxy({ app: null, section: {} });
        useBus(this.env.bus, "MENUS:APP-CHANGED", () => {
            this.state.app = null;
        });
    }

    get apps() {
        return this.menu.getApps().filter((app) => !HIDDEN.has(app.xmlid));
    }
    // the main systems (الحسابات، المخازن، إدارة المطاعم، الموارد البشرية ...), each with its apps
    get systems() {
        return groupApps(this.apps);
    }
    get activeSystem() {
        const systems = this.systems;
        if (this.state.app) {
            const chosen = systems.find((s) => s.key === this.state.app);
            if (chosen) {
                return chosen;
            }
        }
        const current = this.menu.getCurrentApp();
        return (current && systems.find((s) => s.apps.some((a) => a.id === current.id))) || systems[0];
    }
    // kept for the main screen and older callers: the app on display
    get activeApp() {
        const sys = this.activeSystem;
        return sys && sys.apps[0];
    }
    get layout() {
        const sys = this.activeSystem;
        return sys ? systemSections(sys, (id) => this.menu.getMenuAsTree(id)) : { tabs: [], direct: [] };
    }
    get groups() {
        return this.layout.tabs;
    }
    get direct() {
        return this.layout.direct;
    }
    get activeSection() {
        const sys = this.activeSystem;
        const groups = this.groups;
        if (!sys || !groups.length) {
            return null;
        }
        const chosen = this.state.section[sys.key];
        if (chosen) {
            const found = groups.find((g) => g.id === chosen);
            if (found) {
                return found;
            }
        }
        // the tab of the screen on display
        const current = openScreens.current;
        if (current) {
            const has = (node) => node.id === current || (node.childrenTree || []).some(has);
            const found = groups.find((g) => g.parts.some((p) => has(p.section)));
            if (found) {
                return found;
            }
        }
        return groups[0];
    }
    showSection(sec) {
        this.state.section = { ...this.state.section, [this.activeSystem.key]: sec.id };
    }
    // the screens of a tab, with the apps' and sub-groups' names as headers
    leaves(tab) {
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
        for (const part of tab.parts) {
            if (tab.showApps) {
                rows.push({ id: `app-${part.app.id}-${part.section.id}`, name: part.app.name, header: true, depth: 0 });
            }
            walk(part.section, tab.showApps ? 1 : 0);
        }
        return rows;
    }

    showApp(sys) {
        this.state.app = sys.key;
    }
    async open(menu) {
        rememberScreen(menu, this.activeSystem && this.activeSystem.name);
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
        openScreens.current = null;
        return this.action.doAction("gs_home.action_gs_home", { clearBreadcrumbs: true });
    }
}

WebClient.components = { ...WebClient.components, GsRibbon };

