/**
 * GOLDEN ERP - the main systems, each holding everything that belongs to it
 * (الحسابات: accounting and invoicing; الموارد البشرية: employees, time off, attendance,
 * payroll; المطاعم: registers, kitchen, recipes, delivery ...). Odoo's own apps stay as they
 * are; they are only shown under their system.
 */
export const SYSTEMS = [
    { key: "accounts", name: "الحسابات", modules: ["account", "gs_accounting", "account_payment", "analytic"] },
    { key: "stock", name: "المخازن", modules: ["stock", "stock_account"] },
    { key: "purchase", name: "المشتريات", modules: ["purchase", "gs_purchase", "purchase_requisition"] },
    { key: "restaurant", name: "إدارة المطاعم", modules: ["point_of_sale", "pos_restaurant", "mrp", "gs_restaurant", "gs_waiter", "gs_pos_kds", "gs_pos_recipes", "gs_pos_reservation", "gs_pos_delivery_api", "gs_promotions", "gs_receipt_design", "gs_pos_printer"], prefixes: ["pos_", "gs_pos_"] },
    { key: "hr", name: "الموارد البشرية", modules: ["hr", "gs_hr", "gs_payroll", "hr_attendance", "hr_holidays", "hr_work_entry", "hr_contract"], prefixes: ["hr_"] },
    { key: "admin", name: "إدارة النظام", modules: ["base", "gs_access", "gs_license", "base_setup"] },
    { key: "tools", name: "الأدوات", modules: ["mail", "calendar", "spreadsheet_dashboard", "contacts", "utm"] },
];
const BY_KEY = Object.fromEntries(SYSTEMS.map((s, i) => [s.key, i]));

export function systemOf(app) {
    const module = (app.xmlid || "").split(".")[0];
    for (const sys of SYSTEMS) {
        if (sys.modules.includes(module) || (sys.prefixes || []).some((p) => module.startsWith(p))) {
            return sys.key;
        }
    }
    return null;
}

/** [{ key, name, apps }] in the systems' order; an app of no known system is a system of its own */
export function groupApps(apps) {
    const groups = new Map();
    const order = [];
    for (const app of apps) {
        const key = systemOf(app) || `app:${app.id}`;
        if (!groups.has(key)) {
            const known = SYSTEMS[BY_KEY[key]];
            groups.set(key, { key, id: `gs-system-${key}`, name: known ? known.name : app.name, apps: [] });
            order.push(key);
        }
        groups.get(key).apps.push(app);
    }
    const rank = (key) => (key in BY_KEY ? BY_KEY[key] : SYSTEMS.length);
    return order.sort((a, b) => rank(a) - rank(b) || order.indexOf(a) - order.indexOf(b)).map((k) => groups.get(k));
}

const LAST = ["التقارير", "التهيئة", "الإعدادات"];

/**
 * The sections of a system as tabs. Sections of the same name in several apps of the system
 * (each app has its own "التقارير" and "التهيئة") become one tab, with the app's name above
 * its screens. An app's screen with no sub-menu is a button of its own.
 */
export function systemSections(group, getTree) {
    const tabs = new Map();
    const direct = [];
    const multi = group.apps.length > 1;
    for (const app of group.apps) {
        const tree = getTree(app.id);
        const children = tree.childrenTree || [];
        if (!children.length && tree.actionID) {
            direct.push(tree);
            continue;
        }
        // in a system of several apps, an app's own screens become a tab named after the app
        const loose = children.filter((c) => !(c.childrenTree && c.childrenTree.length) && c.actionID);
        if (multi && loose.length) {
            const name = (app.name || "").trim();
            if (!tabs.has(name)) {
                tabs.set(name, { id: `gs-tab-${group.key}-${name}`, name, parts: [] });
            }
            tabs.get(name).parts.push({ app, section: { id: `loose-${app.id}`, name, childrenTree: loose } });
        }
        for (const sec of children) {
            if (multi && loose.includes(sec)) {
                continue;
            }
            if (sec.childrenTree && sec.childrenTree.length) {
                const name = (sec.name || "").trim();
                if (!tabs.has(name)) {
                    tabs.set(name, { id: `gs-tab-${group.key}-${name}`, name, parts: [] });
                }
                tabs.get(name).parts.push({ app, section: sec });
            } else if (sec.actionID) {
                direct.push(sec);
            }
        }
    }
    const list = [...tabs.values()];
    list.forEach((t) => (t.showApps = multi && t.parts.length > 1));
    const late = (t) => (LAST.includes(t.name) ? 1 + LAST.indexOf(t.name) : 0);
    list.sort((a, b) => late(a) - late(b));
    return { tabs: list, direct };
}
