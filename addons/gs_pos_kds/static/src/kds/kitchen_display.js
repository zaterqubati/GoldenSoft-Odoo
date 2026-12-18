/** Golden Soft - kitchen display (KDS). Polls the server every few seconds. */
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardActionServiceProps } from "@web/webclient/actions/action_plugin";
import { Component, onMounted, onWillStart, onWillUnmount, proxy, useProps } from "@odoo/owl";

const REFRESH_MS = 5000;

export class GsKitchenDisplay extends Component {
    static template = "gs_pos_kds.KitchenDisplay";
    props = useProps(standardActionServiceProps);

    setup() {
        this.orm = useService("orm");
        this.notification = useService("notification");
        this.state = proxy({
            tickets: [],
            stations: [],
            stationId: false,
            showServed: false,
            error: "",
            clock: this.clockText(),
        });
        this.knownIds = new Set();
        onWillStart(async () => {
            this.state.stations = await this.orm.searchRead("gs.kitchen.station", [], ["name"]);
            try {
                const saved = parseInt(window.localStorage.getItem("gs_kds_station") || "0");
                if (this.state.stations.some((s) => s.id === saved)) {
                    this.state.stationId = saved;
                }
            } catch {
                // storage unavailable: start on all stations
            }
            await this.load(true);
        });
        onMounted(() => {
            this.timer = setInterval(() => this.load(), REFRESH_MS);
            this.clockTimer = setInterval(() => (this.state.clock = this.clockText()), 15000);
        });
        onWillUnmount(() => {
            clearInterval(this.timer);
            clearInterval(this.clockTimer);
        });
    }

    clockText() {
        return new Date().toLocaleTimeString("ar", { hour: "2-digit", minute: "2-digit" });
    }

    async load(first = false) {
        try {
            const tickets = await this.orm.call("pos.prep.order", "gs_kds_tickets", [], {
                station_id: this.state.stationId || false,
            });
            const fresh = tickets.filter((t) => t.state === "new" && !this.knownIds.has(t.id));
            if (!first && fresh.length) {
                this.beep();
            }
            tickets.forEach((t) => this.knownIds.add(t.id));
            this.state.tickets = tickets;
            this.state.error = "";
        } catch (e) {
            this.state.error = e?.data?.message || e?.message || String(e);
        }
    }

    beep() {
        try {
            const ctx = new (window.AudioContext || window.webkitAudioContext)();
            const osc = ctx.createOscillator();
            osc.frequency.value = 880;
            osc.connect(ctx.destination);
            osc.start();
            osc.stop(ctx.currentTime + 0.25);
        } catch {
            // no audio on this device
        }
    }

    get activeTickets() {
        return this.state.tickets.filter((t) => t.state !== "served");
    }
    get servedTickets() {
        return this.state.tickets.filter((t) => t.state === "served");
    }
    count(state) {
        return this.state.tickets.filter((t) => t.state === state).length;
    }

    ageClass(ticket) {
        if (ticket.state === "ready") {
            return "gs-kds-ready";
        }
        if (ticket.minutes >= 20) {
            return "gs-kds-late";
        }
        if (ticket.minutes >= 10) {
            return "gs-kds-warn";
        }
        return "gs-kds-ok";
    }

    buttonLabel(ticket) {
        return { new: "بدء التحضير", preparing: "جاهز ✓", ready: "تم التقديم" }[ticket.state];
    }
    stateLabel(ticket) {
        return { new: "جديد", preparing: "قيد التحضير", ready: "جاهز", served: "تم التقديم" }[ticket.state];
    }

    async onNext(ticket) {
        await this.orm.call("pos.prep.order", "gs_kds_next", [[ticket.id]]);
        await this.load();
    }
    async onRecall(ticket) {
        await this.orm.call("pos.prep.order", "gs_kds_recall", [[ticket.id]]);
        await this.load();
    }
    async onToggleLine(line) {
        await this.orm.call("pos.prep.line", "gs_kds_toggle", [[line.id]]);
        line.done = !line.done;
    }
    async onStation(ev) {
        this.state.stationId = parseInt(ev.target.value) || false;
        try {
            window.localStorage.setItem("gs_kds_station", String(this.state.stationId || 0));
        } catch {
            // storage unavailable
        }
        await this.load(true);
    }
    toggleServed() {
        this.state.showServed = !this.state.showServed;
    }
    fullscreen() {
        const el = document.documentElement;
        if (!document.fullscreenElement && el.requestFullscreen) {
            el.requestFullscreen();
        } else if (document.exitFullscreen) {
            document.exitFullscreen();
        }
    }
    qty(q) {
        return Number.isInteger(q) ? q : q.toFixed(2);
    }
}

registry.category("actions").add("gs_kds", GsKitchenDisplay);
