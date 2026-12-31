"""Real pictures of every screen for the documentation: the list and one record (or a new, unsaved one),
each field, column, tab and button numbered on the picture, with the numbers saved beside it.
Nothing is saved: a new record is left without typing and closed with «تجاهل»."""
import json, os, re, time
from playwright.sync_api import sync_playwright

base = "http://localhost:8069"
os.makedirs("out/docs/img", exist_ok=True)
inv = json.load(open("out/docs/inventory.json"))
SHARD, SHARDS = int(os.environ.get("SHARD", 0)), int(os.environ.get("SHARDS", 1))
OUT = f"out/docs/shots_{SHARD}.json"

MARK = r"""(kind) => {
  document.querySelectorAll('.gsdoc-badge').forEach(b => b.remove());
  const seen = new Set(); const out = [];
  const vis = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
     return r.width > 4 && r.height > 4 && s.visibility !== 'hidden' && s.display !== 'none' && r.top < innerHeight && r.bottom > 0; };
  const add = (el, k, name, text) => {
    if (!el || seen.has(el) || !vis(el) || out.length >= 70) return; seen.add(el);
    const r = el.getBoundingClientRect(); const n = out.length + 1;
    const b = document.createElement('div'); b.className = 'gsdoc-badge'; b.textContent = n;
    b.style.cssText = `position:fixed;z-index:99999;left:${Math.max(0, r.right - 12)}px;top:${Math.max(0, r.top - 9)}px;`
      + 'background:#d62828;color:#fff;font:bold 11px/18px sans-serif;min-width:18px;height:18px;padding:0 3px;'
      + 'border-radius:9px;text-align:center;box-shadow:0 0 0 2px #fff;pointer-events:none';
    document.body.appendChild(b);
    out.push({n, kind: k, name: name || '', text: (text || '').trim().replace(/\s+/g, ' ').slice(0, 80)});
  };
  const txt = el => el ? (el.innerText || el.value || el.title || el.getAttribute('aria-label') || '') : '';
  // buttons of the top bar and the search
  document.querySelectorAll('.o_control_panel_main_buttons button, .o_control_panel .o_list_button_add, .o-kanban-button-new, .o_form_button_save, .o_form_button_cancel').forEach(b => add(b, 'button', b.getAttribute('name') || b.className.split(' ').find(c => c.startsWith('o_')), txt(b)));
  add(document.querySelector('.o_searchview_input'), 'search', 'search', 'بحث');
  add(document.querySelector('.o_searchview_dropdown_toggler, .o_searchview_dropdown_toggler button'), 'search', 'filters', 'الفلاتر والتجميع');
  if (kind === 'list') {
    document.querySelectorAll('.o_list_table thead th[data-name]').forEach(th => add(th, 'column', th.dataset.name, txt(th)));
    document.querySelectorAll('.o_kanban_renderer .o_kanban_record').forEach((r, i) => { if (i < 1) add(r, 'card', 'record', 'بطاقة سجل'); });
  } else if (kind === 'form') {
    document.querySelectorAll('.o_form_statusbar .o_statusbar_buttons button, .o_form_statusbar .o_statusbar_buttons .btn').forEach(b => add(b, 'button', b.getAttribute('name'), txt(b)));
    document.querySelectorAll('.o_form_statusbar .o_statusbar_status').forEach(s => add(s, 'status', 'state', txt(s)));
    document.querySelectorAll('.oe_button_box button, .o-form-buttonbox button').forEach(b => add(b, 'smart', b.getAttribute('name'), txt(b)));
    document.querySelectorAll('.o_notebook .nav-link').forEach(t => add(t, 'tab', '', txt(t)));
    document.querySelectorAll('.o_form_sheet .o_field_widget[name], .o_form_sheet div[name].o_field_widget').forEach(w => {
       if (w.closest('.o_field_x2many .o_list_table tbody, .o_kanban_record')) return;
       const name = w.getAttribute('name');
       const lab = document.querySelector(`.o_form_label[for="${w.querySelector('[id]')?.id}"]`) || w.closest('.o_cell, .o_wrap_field')?.querySelector('.o_form_label');
       add(lab && vis(lab) ? lab : w, 'field', name, txt(lab) || w.querySelector('input')?.placeholder || '');
    });
    document.querySelectorAll('.o_form_sheet button[name]').forEach(b => { if (!b.closest('.o_list_table tbody')) add(b, 'button', b.getAttribute('name'), txt(b)); });
  } else {
    document.querySelectorAll('.o_action button, .o_action .btn, .o_action a.btn').forEach(b => add(b, 'button', b.getAttribute('name'), txt(b)));
  }
  return out;
}"""


def login(page):
    page.goto(base + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_url("**/odoo**", timeout=60000)


def settle(page, t=1.6):
    time.sleep(t)


result = {}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": 1366, "height": 1100}, locale="ar")
    page = ctx.new_page()
    login(page)
    done_actions = set()
    for i, m in enumerate(inv["menus"]):
        if i % SHARDS != SHARD:
            continue
        flt = [w for w in open("ci/docs/filter.txt").read().split("\n") if w.strip()] if os.path.exists("ci/docs/filter.txt") else []
        if flt and not any(w in m["path"] for w in flt):
            continue
        key = f"m{m['id']}"
        aid = m["action_id"]
        entry = {"menu": m["path"], "shots": []}
        try:
            page.goto(f"{base}/odoo/action-{aid}", timeout=60000)
            page.wait_for_selector(".o_action_manager > .o_action, .o_action_manager > div, .modal .modal-content", timeout=30000)
            settle(page)
            if "/odoo" not in page.url:
                entry["note"] = "يغادر الواجهة (شاشة خاصة)"; result[key] = entry; login(page); continue
            if page.locator(".o_error_dialog").count():
                entry["error"] = page.locator(".o_error_dialog").first.inner_text()[:300]
            kind = "list" if page.locator(".o_list_view, .o_kanban_view, .o_list_renderer, .o_kanban_renderer").count() else (
                "form" if page.locator(".o_form_view").count() else "other")
            if aid in done_actions or any(x["action_id"] == aid for x in inv["menus"][:i] if x["id"] != m["id"]):
                entry["same_as"] = aid; result[key] = entry; continue
            done_actions.add(aid)
            marks = page.evaluate(MARK, kind)
            f1 = f"img/{key}_1.jpg"
            page.screenshot(path=f"out/docs/{f1}", type="jpeg", quality=70)
            entry["shots"].append({"file": f1, "kind": kind, "marks": marks})
            if kind == "list" and m.get("model"):
                opened = False
                row = page.locator(".o_data_row td.o_data_cell").first
                card = page.locator(".o_kanban_record:not(.o_kanban_ghost)").first
                if row.count():
                    row.click(); opened = True
                elif card.count():
                    card.click(); opened = True
                else:
                    new = page.locator(".o_list_button_add, .o-kanban-button-new").first
                    if new.count() and new.is_visible():
                        new.click(); opened = True; entry["new_record"] = True
                if opened:
                    try:
                        page.wait_for_selector(".o_form_view", timeout=15000)
                        settle(page, 1.5)
                        marks = page.evaluate(MARK, "form")
                        f2 = f"img/{key}_2.jpg"
                        page.screenshot(path=f"out/docs/{f2}", type="jpeg", quality=70)
                        entry["shots"].append({"file": f2, "kind": "form", "marks": marks, "new": entry.get("new_record", False)})
                        # pictures of the other tabs
                        tabs = page.locator(".o_notebook .nav-link")
                        for t in range(1, min(tabs.count(), 6)):
                            try:
                                tabs.nth(t).click(); time.sleep(0.8)
                                marks = page.evaluate(MARK, "form")
                                f3 = f"img/{key}_2_{t}.jpg"
                                page.screenshot(path=f"out/docs/{f3}", type="jpeg", quality=70)
                                entry["shots"].append({"file": f3, "kind": "form", "tab": tabs.nth(t).inner_text(), "marks": marks})
                            except Exception:
                                pass
                    except Exception as e:
                        entry["form_error"] = str(e)[:150]
                    disc = page.locator(".o_form_button_cancel")
                    if disc.count() and disc.first.is_visible():
                        disc.first.click(); time.sleep(0.5)
        except Exception as e:
            entry["error"] = str(e)[:200]
        page.keyboard.press("Escape")
        result[key] = entry
        if "/odoo" not in page.url or page.locator("input[name=login]").count():
            login(page)
        if len(result) % 5 == 0:
            json.dump(result, open(OUT, "w"), ensure_ascii=False, indent=0)
        print(f"DOCSHOT {i + 1}/{len(inv['menus'])} {m['path']} {len(entry['shots'])} pictures" + (f" ERROR {entry['error'][:80]}" if entry.get('error') else ""), flush=True)
    json.dump(result, open(OUT, "w"), ensure_ascii=False, indent=0)
    b.close()
print(f"DOCSHOTS {sum(len(v['shots']) for v in result.values())} pictures", flush=True)
