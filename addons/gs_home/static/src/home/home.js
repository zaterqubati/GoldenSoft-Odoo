/** GOLDEN ERP - main screen: the systems as a tree on the side, each branch opens its real screen. */
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardActionServiceProps } from "@web/webclient/actions/action_plugin";
import { Component, onWillStart, proxy, useProps } from "@odoo/owl";
import { rememberScreen } from "../ribbon/ribbon";
import { groupApps } from "../ribbon/systems";

const RECENT_KEY = "gs_home_recent";
const HIDDEN = new Set(["gs_home.menu_gs_home"]);

// Arabic search: letters written several ways, and the plural Odoo uses in its menus
function norm(text) {
    return (text || "")
        .toLowerCase()
        .replace(/[\u064B-\u0652\u0640]/g, "")
        .replace(/[أإآ]/g, "ا")
        .replace(/ة/g, "ه")
        .replace(/ى/g, "ي");
}
const PLURALS = {
    فاتوره: ["فواتير"], سند: ["سندات", "مدفوعات", "دفعات"], صنف: ["اصناف", "منتجات", "منتج"],
    عميل: ["عملاء", "زبائن"], مورد: ["موردين", "موردون"], قيد: ["قيود"], موظف: ["موظفين", "موظفون"],
    طلب: ["طلبات", "اوامر"], اعداد: ["اعدادات", "تهيئه"], تقرير: ["تقارير"], حساب: ["حسابات"], مخزن: ["مخازن", "مستودع", "مستودعات"],
    طاوله: ["طاولات", "صالات"], صاله: ["صالات"], كاشير: ["نقطه البيع", "ورديات"], راتب: ["رواتب", "قسائم"],
    جلسه: ["ورديات"], ورديه: ["ورديات"], وصفه: ["مقادير"], مستودع: ["مخازن"], تصنيع: ["الانتاج", "تحضير"], قبض: ["سندات القبض"], صرف: ["سندات الصرف"],
    مشتريات: ["شراء", "مشتريات"], مبيعات: ["بيع", "مبيعات"], جرد: ["تعديلات المخزون", "جرد"],
};
function alternatives(word) {
    const w = norm(word).replace(/^ال/, "");
    return [w, ...(PLURALS[w] || []).map(norm)];
}

function readRecent() {
    try {
        return JSON.parse(window.localStorage.getItem(RECENT_KEY) || "[]");
    } catch {
        return [];
    }
}

export class GsHome extends Component {
    static template = "gs_home.Home";
    props = useProps(standardActionServiceProps);

    setup() {
        this.menu = useService("menu");
        this.orm = useService("orm");
        this.state = proxy({
            open: {},          // menu id -> expanded
            query: "",
            favorites: [],
            recent: readRecent(),
            user: "",
            company: "",
            selected: null,
        });
        onWillStart(async () => {
            try {
                const data = await this.orm.call("res.users", "gs_home_data", []);
                Object.assign(this.state, data);
            } catch {
                // the screen still works without favourites
            }
        });
    }

    // ---------------------------------------------------------------- tree
    get systems() {
        // the main systems (الحسابات، إدارة المطاعم، الموارد البشرية ...), each holding its apps
        if (!this._systems) {
            const root = this.menu.getMenuAsTree("root");
            const apps = root.childrenTree.filter((m) => !HIDDEN.has(m.xmlid));
            this._systems = groupApps(apps).map((g) => {
                if (g.apps.length === 1) {
                    return { ...g.apps[0], name: g.name };
                }
                return { id: g.id, name: g.name, xmlid: "", actionID: false, childrenTree: g.apps };
            });
        }
        return this._systems;
    }

    /** every menu that opens a screen, with its path ("المبيعات / الفواتير") */
    get leaves() {
        if (!this._leaves) {
            const out = [];
            const walk = (node, path) => {
                const here = [...path, node.name];
                if (node.actionID && !node.childrenTree.length) {
                    out.push({ menu: node, path: here.join(" / ") });
                }
                node.childrenTree.forEach((c) => walk(c, here));
            };
            this.systems.forEach((s) => walk(s, []));
            this._leaves = out;
        }
        return this._leaves;
    }

    get found() {
        const words = this.state.query.trim().split(/\s+/).filter(Boolean);
        if (!words.length) {
            return [];
        }
        const options = words.map(alternatives);
        return this.leaves
            .filter((l) => {
                const path = norm(l.path);
                return options.every((alts) => alts.some((a) => path.includes(a)));
            })
            // screens whose own name matches come first
            .map((l) => {
                const name = norm(l.menu.name);
                return { l, score: options.every((alts) => alts.some((a) => name.includes(a))) ? 0 : 1 };
            })
            .sort((a, b) => a.score - b.score)
            .map((x) => x.l)
            .slice(0, 40);
    }

    isOpen(node) {
        return Boolean(this.state.open[node.id]);
    }

    toggle(node) {
        this.state.open[node.id] = !this.state.open[node.id];
        this.state.selected = node.id;
    }

    onNode(node) {
        if (node.childrenTree.length) {
            this.toggle(node);
        } else {
            this.openMenu(node);
        }
    }

    // ---------------------------------------------------------------- open
    async openMenu(node) {
        if (!node?.actionID) {
            return;
        }
        this.remember(node);
        const app = node.appID && this.menu.getMenu(node.appID);
        rememberScreen(node, app && app.name);
        await this.menu.selectMenu(node);
    }

    remember(node) {
        const list = [node.id, ...this.state.recent.filter((id) => id !== node.id)].slice(0, 12);
        this.state.recent = list;
        try {
            window.localStorage.setItem(RECENT_KEY, JSON.stringify(list));
        } catch {
            // storage unavailable: the list lives for this visit only
        }
    }

    menuById(id) {
        try {
            const m = this.menu.getMenu(id);
            return m && m.actionID ? m : null;
        } catch {
            return null;
        }
    }

    get favoriteMenus() {
        return this.state.favorites.map((id) => this.menuById(id)).filter(Boolean);
    }

    get recentMenus() {
        return this.state.recent.map((id) => this.menuById(id)).filter(Boolean);
    }

    isFavorite(node) {
        return this.state.favorites.includes(node.id);
    }

    async toggleFavorite(node, ev) {
        ev?.stopPropagation();
        const list = this.isFavorite(node)
            ? this.state.favorites.filter((id) => id !== node.id)
            : [...this.state.favorites, node.id];
        this.state.favorites = list;
        try {
            await this.orm.call("res.users", "gs_home_set_favorites", [list]);
        } catch {
            // kept on screen; saved next time
        }
    }

    // ---------------------------------------------------------------- keyboard
    onSearchKey(ev) {
        if (ev.key === "Enter" && this.found.length) {
            this.openMenu(this.found[0].menu);
        } else if (ev.key === "Escape") {
            this.state.query = "";
        }
    }

    onQuery(ev) {
        this.state.query = ev.target.value;
    }

    expandAll(open) {
        const walk = (n) => {
            if (n.childrenTree.length) {
                this.state.open[n.id] = open;
                n.childrenTree.forEach(walk);
            }
        };
        this.systems.forEach(walk);
    }
}

registry.category("actions").add("gs_home", GsHome);
