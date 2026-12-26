"""Open every screen of the main menu (every leaf of the main screen's tree) and report the ones that fail."""
import json, sys, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
ERR = ".o_error_dialog, .o_dialog .modal-body .o_error_detail, .o_notification.border-danger, .o_notification_bar.bg-danger"


def login(page, user, pw):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", user); page.fill("input[name=password]", pw)
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)
    page.wait_for_selector(".o_main_navbar", timeout=60000)


def leaves(page):
    menus = page.evaluate("""async () => {
        const r = await fetch('/web/webclient/load_menus', {method: 'GET'});
        return await r.json();
    }""")
    out = []
    def walk(mid, path):
        m = menus.get(str(mid))
        if not m:
            return
        here = path + ([m["name"]] if mid != "root" else [])
        if m.get("children"):
            for c in m["children"]:
                walk(c, here)
        elif m.get("actionID"):
            out.append((" / ".join(here), m["actionID"], m.get("xmlid") or ""))
    walk("root", [])
    return out


OPENED = ".o_action_manager > .o_action, .o_action_manager > div, .modal .o_dialog, .o_dialog .modal-content, .o_notification"


# English left on screen (labels, buttons, headers, menus, placeholders), for the Arabic review
LATIN_JS = r"""() => {
  const out = new Set();
  const sel = 'label, .o_form_label, th, button, .btn, .dropdown-item, .o_menu_sections a, .o_menu_sections button,'
    + ' .breadcrumb-item, .o_last_breadcrumb_item, .nav-link, .o_horizontal_separator, .o_field_widget .badge,'
    + ' .o_statusbar_status button, .o_stat_text, .o_kanban_header, .o_column_title, .o_facet_value, .o_searchview_input,'
    + ' .modal-title, .o_notification_content, .alert, h1, h2, h3, h4, .o_setting_right_pane, .o_list_button, legend';
  document.querySelectorAll(sel).forEach(el => {
    if (el.closest('.o_data_row, .o_kanban_record .o_kanban_record_title, .o_field_char input')) return;
    const t = (el.innerText || el.value || '').trim();
    if (t) out.add(t.slice(0, 120));
  });
  document.querySelectorAll('input[placeholder], textarea[placeholder]').forEach(el => out.add(el.placeholder.slice(0, 120)));
  document.querySelectorAll('[title]').forEach(el => { if (el.title && el.offsetParent) out.add(el.title.slice(0, 120)); });
  return [...out].filter(t => /[A-Za-z]{3,}/.test(t));
}"""
LATIN = {}


def check(page, items, tag, relogin):
    bad = []
    for path, action, xmlid in items:
        errors = []
        handler = lambda e: errors.append("script error: " + str(e)[:200])
        page.on("pageerror", handler)
        try:
            page.goto(f"{base}/odoo/action-{action}", timeout=60000)
            page.wait_for_selector(OPENED, timeout=30000)
            time.sleep(1.5)
            if tag == "admin":
                try:
                    for t in page.evaluate(LATIN_JS):
                        LATIN.setdefault(t, set()).add(path)
                except Exception:
                    pass
            dialog = page.locator(".o_error_dialog")
            if dialog.count() and dialog.first.is_visible():
                errors.append("error dialog: " + dialog.first.inner_text()[:200].replace("\n", " "))
        except Exception as e:
            # a screen that leaves the backend on purpose (attendance kiosk) is not an error
            if "/odoo" not in page.url:
                print(f"left the backend: {page.url}", flush=True)
            else:
                errors.append("did not open: " + repr(e)[:150])
        page.remove_listener("pageerror", handler)
        if errors:
            bad.append((path, xmlid, errors[0]))
            page.screenshot(path=f"out/bad_{tag}_{len(bad)}.png")
        print(("BAD " if errors else "ok  ") + f"[{tag}] {path}" + (f"  -> {errors[0]}" if errors else ""), flush=True)
        # close any dialog, and sign in again if a screen signed out (kiosk mode)
        page.keyboard.press("Escape")
        if "/odoo" not in page.url or page.locator("input[name=login]").count():
            relogin(page)
    return bad


with sync_playwright() as pw:
    b = pw.chromium.launch()
    report = {}
    # what each one must and must not see in the tree (top systems)
    FLOOR = ["الحسابات", "الفوترة", "الرواتب", "الموظفون", "الصلاحيات", "الإعدادات", "التطبيقات", "التصنيع"]
    ADMIN = ["الإعدادات", "التطبيقات"]
    rules = {
        "cashier": {"must": ["نقطة البيع"], "never": FLOOR},
        "supervisor": {"must": ["نقطة البيع"], "never": FLOOR},
        "cook": {"never": FLOOR},
        "storekeeper": {"must": ["المخزون"], "never": ["الحسابات", "الرواتب", "الصلاحيات", "الإعدادات", "التطبيقات", "نقطة البيع"]},
        "accountant": {"must": ["الحسابات"], "never": ["الصلاحيات", "الإعدادات", "التطبيقات", "الموظفون", "نقطة البيع"]},
        "hr": {"must": ["الموظفون"], "never": ["الحسابات", "الصلاحيات", "الإعدادات", "التطبيقات", "نقطة البيع"]},
        "hrm": {"must": ["الموظفون"], "never": ["الحسابات", "الصلاحيات", "الإعدادات", "التطبيقات", "نقطة البيع"]},
        "auditor": {"never": ADMIN},
        "branch": {"must": ["نقطة البيع"], "never": ADMIN},
        "company": {"must": ["نقطة البيع", "الحسابات"], "never": ADMIN},
    }
    LOGIN = {"supervisor": "gs_supervisor"}
    people = [("admin", "admin", "admin")] + [(t, LOGIN.get(t, "gs_" + t), "Check-" + LOGIN.get(t, "gs_" + t)) for t in rules]
    for tag, user, password in people:
        ctx = b.new_context(viewport={"width": 1280, "height": 800}, locale="ar")
        page = ctx.new_page()
        login(page, user, password)
        try:
            page.wait_for_selector(".gs-home-tree", timeout=40000)
            home_ok = True
        except Exception:
            home_ok = False
        page.screenshot(path=f"out/home_{tag}.png")
        items = leaves(page)
        systems = sorted({p.split(" / ")[0] for p, _a, _x in items})
        print(f"SYSTEMS [{tag}] " + " | ".join(systems), flush=True)
        bad = [] if home_ok else [("الشاشة الرئيسية", "", "did not open after signing in")]
        rule = rules.get(tag, {})
        bad += [(m, "", "must be in the tree") for m in rule.get("must", []) if m not in systems]
        bad += [(m, "", "must NOT be in the tree") for m in rule.get("never", []) if m in systems]
        for b_ in bad:
            print(f"BAD [{tag}] {b_[0]} -> {b_[2]}", flush=True)
        bad += check(page, items, tag, lambda p, u=user, w=password: login(p, u, w))
        report[tag] = {"screens": len(items), "bad": bad}
        print(f"SCREENS [{tag}] {len(items)} opened, {len(bad)} failed", flush=True)
        ctx.close()
    json.dump(report, open("out/screens.json", "w"), ensure_ascii=False, indent=1)
    json.dump({t: sorted(p) for t, p in LATIN.items()}, open("out/english_on_screen.json", "w"), ensure_ascii=False, indent=1)
    print(f"ENGLISH ON SCREEN: {len(LATIN)} different texts", flush=True)
    b.close()
total_bad = sum(len(r["bad"]) for r in report.values())
sys.exit(1 if total_bad else 0)
