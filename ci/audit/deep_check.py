"""Deeper than "the screen opens": in every screen of the menu open the first record (or a new one) and
every view, run every accounting report, and list the labels on screen for the Arabic review."""
import json, sys, time
from playwright.sync_api import sync_playwright
base = "http://localhost:8069"; bad, words = [], {}
MENUS = "async () => (await (await fetch('/web/webclient/load_menus')).json())"
LABELS = """() => [...document.querySelectorAll('label.o_form_label, th[data-name], .o_horizontal_separator, .nav-link, .o_statusbar_buttons button, .o_control_panel button, .o_stat_text, .o_setting_box .o_form_label, .o_setting_right_pane .text-muted, .o_view_nocontent')]
  .filter(e => e.offsetParent).map(e => (e.innerText || '').trim()).filter(Boolean).map(t => t.slice(0, 160))"""
def walk(menus, mid, path, out):
    m = menus.get(str(mid))
    if not m: return
    here = path + ([m["name"]] if mid != "root" else [])
    for c in m.get("children") or []: walk(menus, c, here, out)
    if not m.get("children") and m.get("actionID"): out.append((" / ".join(here), m["actionID"], m.get("xmlid") or ""))
with sync_playwright() as pw:
    b = pw.chromium.launch(); page = b.new_context(viewport={"width": 1440, "height": 900}, locale="ar", timezone_id="Asia/Aden").new_page()
    errors = []; page.on("pageerror", lambda e: errors.append("script: " + str(e)[:200]))
    page.on("response", lambda r: errors.append(f"server {r.status}: {r.url[:120]}") if r.status >= 500 else None)
    def login():
        page.goto(base + "/web/login"); page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
        page.click("button[type=submit]"); page.wait_for_selector(".o_main_navbar", timeout=60000)
    login(); items = []; walk(page.evaluate(MENUS), "root", [], items)
    def note(path, what):
        d = page.locator(".o_error_dialog")
        if d.count() and d.first.is_visible(): errors.append("dialog: " + d.first.inner_text()[:300].replace("\n", " "))
        for t in page.evaluate(LABELS): words.setdefault(t, set()).add(path)
        if errors:
            bad.append((path, what, errors[0])); print(f"BAD {path} [{what}] {errors[0]}", flush=True)
            page.screenshot(path=f"out/deep_bad_{len(bad)}.png"); errors.clear(); page.keyboard.press("Escape")
    n = 0
    for i, (path, action, xmlid) in enumerate(items):
        errors.clear(); url = f"{base}/odoo/action-{action}"
        try:
            page.goto(url, timeout=60000); page.wait_for_selector(".o_action_manager > *, .modal-content", timeout=30000); time.sleep(1.2)
            if "/odoo" not in page.url: login(); continue
            note(path, "open"); page.screenshot(path=f"out/s{i:03d}.jpg", type="jpeg", quality=45)
            for view in page.locator(".o_cp_switch_buttons button.o_switch_view").all()[1:5]:
                try: v = view.get_attribute("class"); view.click(timeout=3000); time.sleep(1); note(path, "view " + (v or "")[-18:])
                except Exception: pass
            page.goto(url); time.sleep(1.3)
            row = page.locator(".o_data_row .o_data_cell:not(.o_list_record_selector), .o_kanban_record:not(.o_kanban_ghost)").first
            if row.count() and row.is_visible() and not page.locator(".o_view_sample_data, .o_view_nocontent").count(): row.click(timeout=4000); what = "record"
            else:
                new = page.locator(".o_list_button_add, .o-kanban-button-new").first
                if not (new.count() and new.is_visible()): continue
                new.click(timeout=4000); what = "new"
            time.sleep(1.6); note(path, what); n += 1
            if page.locator(".o_form_view .gs-onyx-bar").count():
                wide = page.evaluate("() => { const c = document.querySelector('.o_form_view .o_content')?.getBoundingClientRect(); return c ? c.width / innerWidth : 1 }")
                if wide < 0.9: errors.append(f"the form takes only {wide:.0%} of the screen"); note(path, "layout")
            if page.locator(".o_form_view").count(): page.screenshot(path=f"out/s{i:03d}f.jpg", type="jpeg", quality=45)
            for tab in page.locator(".o_notebook .nav-link").all()[:6]:
                try: tab.click(timeout=2000); time.sleep(0.4); note(path, "tab")
                except Exception: pass
        except Exception as e: errors.clear(); bad.append((path, "run", repr(e)[:200])); print("BAD", path, repr(e)[:200], flush=True)
        page.keyboard.press("Escape")
        print(f"s{i:03d} {path}", flush=True)
    for a in ("gs_general_ledger", "gs_trial_balance", "gs_profit_loss", "gs_balance_sheet", "gs_partner_statement", "gs_cash_balances"):
        try:
            errors.clear(); page.goto(f"{base}/odoo/action-gs_accounting.action_{a}"); page.wait_for_selector("button[name=action_compute], .o_list_view", timeout=30000)
            c = page.locator("button[name=action_compute]")
            if c.count(): c.first.click(); time.sleep(3)
            note(a, "report"); page.screenshot(path=f"out/r_{a}.png")
        except Exception as e: bad.append((a, "report", repr(e)[:200])); print("BAD", a, repr(e)[:200], flush=True)
    json.dump({t: sorted(p)[:3] for t, p in sorted(words.items())}, open("out/words.json", "w"), ensure_ascii=False, indent=0)
    json.dump(bad, open("out/deep_bad.json", "w"), ensure_ascii=False, indent=1); b.close()
print(f"DEEP {len(items)} screens, {n} records opened, {len(bad)} problems, {len(words)} labels"); sys.exit(1 if bad else 0)
