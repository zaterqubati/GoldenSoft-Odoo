/**
 * GOLDEN ERP - the user makes the whole system bigger or smaller (letters and boxes together),
 * from the buttons in the top bar. The choice is kept in this browser.
 */
import { Component, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";

const KEY = "gs_zoom";
const STEPS = [80, 85, 90, 95, 100, 105, 110, 115, 120, 130, 140];

function readZoom() {
    try {
        const v = parseInt(window.localStorage.getItem(KEY) || "100", 10);
        return STEPS.includes(v) ? v : 100;
    } catch {
        return 100;
    }
}

export function applyZoom(v) {
    document.documentElement.style.fontSize = v === 100 ? "" : `${(16 * v) / 100}px`;
}

applyZoom(readZoom());

export class GsZoom extends Component {
    static template = "gs_home.Zoom";
    static props = {};

    setup() {
        this.state = useState({ value: readZoom() });
    }

    set(v) {
        this.state.value = v;
        try {
            window.localStorage.setItem(KEY, String(v));
        } catch {
            // private browsing: the size lasts until the page is closed
        }
        applyZoom(v);
    }

    smaller() {
        const i = STEPS.indexOf(this.state.value);
        if (i > 0) {
            this.set(STEPS[i - 1]);
        }
    }

    bigger() {
        const i = STEPS.indexOf(this.state.value);
        if (i < STEPS.length - 1) {
            this.set(STEPS[i + 1]);
        }
    }

    reset() {
        this.set(100);
    }
}

registry.category("systray").add("gs_zoom", { Component: GsZoom }, { sequence: 1 });
