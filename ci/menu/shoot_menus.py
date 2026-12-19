"""Screenshots of the restaurant (POS) and accounting menus, plus a drawn tree of each."""
import json, html
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8069"
menus = json.load(open("out/menus.json", encoding="utf-8"))

def tree_html(title, root):
    def ul(nodes, depth):
        if not nodes:
            return ""
        items = []
        for n in nodes:
            cls = "sec" if depth == 0 else "leaf"
            items.append(f'<li><span class="{cls}">{html.escape(n["name"])}</span>{ul(n["children"], depth + 1)}</li>')
        return f'<ul class="d{depth}">' + "".join(items) + "</ul>"
    return f"""<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>
    body {{ margin:0; font-family:'DejaVu Sans',sans-serif; background:#fff; color:#1d1d22; }}
    .wrap {{ display:inline-block; padding:28px 34px 34px; min-width:520px; }}
    .head {{ display:flex; align-items:center; gap:14px; margin-bottom:18px; }}
    .logo {{ width:46px; height:46px; border-radius:11px; background:#1a1a1e; color:#d4af37; border:3px solid #d4af37;
             display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:18px; direction:ltr; }}
    h1 {{ font-size:22px; margin:0; }} .sub {{ color:#8a7a45; font-size:13px; }}
    ul {{ list-style:none; margin:0; padding:0; }}
    ul.d0 > li {{ margin:0 0 14px; border:1px solid #e6dfc8; border-radius:10px; padding:10px 14px; background:#fcfaf3; }}
    .sec {{ display:inline-block; font-weight:bold; font-size:16px; color:#1a1a1e; border-bottom:2px solid #d4af37; padding-bottom:2px; margin-bottom:6px; }}
    ul.d1, ul.d2 {{ padding-right:18px; border-right:2px solid #d4af37; margin-right:6px; }}
    ul.d1 > li, ul.d2 > li {{ position:relative; padding:4px 14px 4px 0; font-size:14px; }}
    ul.d1 > li::before, ul.d2 > li::before {{ content:''; position:absolute; right:-18px; top:15px; width:26px; border-top:2px solid #d4af37; }}
    ul.d2 > li {{ font-size:13px; color:#444; }}
    </style></head><body><div class="wrap"><div class="head"><div class="logo">GS</div>
    <div><h1>{html.escape(title)}</h1><div class="sub">شجرة القوائم · Golden Soft</div></div></div>
    {ul(root["children"], 0)}</div></body></html>"""

def open_app(page, name):
    page.goto(BASE + "/odoo")
    page.wait_for_selector(".o_navbar, .o_home_menu", timeout=60000); page.wait_for_timeout(2000)
    tile = page.locator(".o_app, .o_home_menu .o_app, a.dropdown-item.o_app").filter(has_text=name)
    if tile.count() == 0:
        page.locator(".o_navbar_apps_menu button, .o_navbar_apps_menu .dropdown-toggle").first.click()
        page.wait_for_timeout(600)
        tile = page.locator(".o_app, a.dropdown-item").filter(has_text=name)
    tile.first.click()
    page.wait_for_selector(".o_menu_sections", timeout=60000)
    page.wait_for_timeout(3000)

with sync_playwright() as p:
    b = p.chromium.launch()
    # drawn trees
    tp = b.new_page(viewport={"width": 700, "height": 400}, device_scale_factor=2)
    for key, title in [("pos", "نقطة البيع (المطعم)"), ("acc", "الحسابات")]:
        tp.set_content(tree_html(title, menus[key]))
        tp.locator(".wrap").screenshot(path=f"out/tree-{key}.png")
    # live screens
    ctx = b.new_context(viewport={"width": 1366, "height": 820}, device_scale_factor=2, locale="ar")
    page = ctx.new_page()
    page.goto(BASE + "/web/login")
    page.fill("input[name=login]", "admin"); page.fill("input[name=password]", "admin")
    page.click("button[type=submit]"); page.wait_for_selector(".o_navbar, .o_home_menu", timeout=60000); page.wait_for_timeout(3000)
    page.screenshot(path="out/00-home.png")
    for key, app in [("pos", "نقطة البيع"), ("acc", "الحسابات")]:
        open_app(page, app)
        page.screenshot(path=f"out/{key}-0-app.png")
        toggles = page.locator(".o_menu_sections .dropdown-toggle, .o_menu_sections button.dropdown-toggle")
        n = toggles.count()
        print(app, "dropdowns:", n, [toggles.nth(i).inner_text().strip() for i in range(n)])
        for i in range(n):
            toggles.nth(i).click(); page.wait_for_timeout(700)
            page.screenshot(path=f"out/{key}-{i + 1}-menu.png")
            page.keyboard.press("Escape"); page.wait_for_timeout(300)
    b.close()
print("SHOTS done")
