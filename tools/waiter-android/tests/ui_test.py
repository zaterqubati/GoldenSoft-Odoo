"""The waiter app's own screens in a phone-sized browser, with a stand-in for the Android bridge."""
import os, sys, time
from playwright.sync_api import sync_playwright

assets = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "app/src/main/assets")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out")
os.makedirs(out, exist_ok=True)

BRIDGE = """
window.__calls = [];
const st = JSON.parse(localStorage.getItem('st') || '{"server":"","paired":false}');
const save = () => localStorage.setItem('st', JSON.stringify(st));
window.GsWaiter = {
  saved: () => JSON.stringify(st),
  pair: (server, code) => {
    window.__calls.push(['pair', server, code]);
    if (code === '123456') { st.server = 'http://' + server; st.paired = true; st.restaurant = 'مطعم الريف اليمني'; st.device = 'جوال أحمد'; save();
      return JSON.stringify({status: 200, body: {login: 'x', token: 'y'}}); }
    return JSON.stringify({status: code === '999999' ? 0 : 403, body: {}});
  },
  check: () => JSON.stringify(window.__mode === 'down' ? {status: 0} : window.__mode === 'gone' ? {status: 403}
                               : {status: 200, body: {restaurant: st.restaurant, device: st.device}}),
  open: () => window.__calls.push(['open']),
  forget: () => { st.paired = false; save(); },
};
"""
fails = []

def check(cond, what):
    print(("ok  " if cond else "FAIL") + " " + what, flush=True)
    if not cond:
        fails.append(what)

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_page(viewport={"width": 390, "height": 760}, device_scale_factor=2, locale="ar")
    page.add_init_script(BRIDGE)
    url = "file://" + os.path.join(assets, "index.html")
    page.goto(url); time.sleep(0.5)
    check(page.is_visible("#pair"), "first start asks for the server and the code")
    page.screenshot(path=f"{out}/w1_pair.png")
    page.fill("#server", "192.168.1.10:8069"); page.fill("#code", "111111"); page.click("#pairBtn"); time.sleep(0.5)
    check("غير صحيح" in page.inner_text("#pairErr"), "a wrong code is refused with a clear message")
    page.screenshot(path=f"{out}/w2_wrong_code.png")
    page.fill("#code", "123456"); page.click("#pairBtn"); time.sleep(0.6)
    check(page.evaluate("window.__calls.some(c => c[0] === 'open')"), "a right code opens the register")
    page.goto("about:blank"); page.goto(url + "#menu"); time.sleep(0.5)
    check(page.is_visible("#menu") and "الريف" in page.inner_text("#mRest"), "back from the register: the app's screen")
    page.screenshot(path=f"{out}/w3_paired.png")
    page.evaluate("window.__mode = 'down'"); page.click("#openBtn"); time.sleep(0.5)
    check(page.is_visible("#offline"), "server unreachable: retry screen")
    page.screenshot(path=f"{out}/w4_offline.png")
    page.evaluate("window.__mode = 'gone'"); page.click("#retryBtn"); time.sleep(0.5)
    check(page.is_visible("#unpaired"), "unpaired by the manager: pair again")
    page.screenshot(path=f"{out}/w5_unpaired.png")
    b.close()
print("DONE", "failed:", fails)
sys.exit(1 if fails else 0)
