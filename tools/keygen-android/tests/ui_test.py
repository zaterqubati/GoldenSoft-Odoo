"""The app's screens in a real browser, with a throwaway key (the real key never goes to CI)."""
import base64, json, re, subprocess, sys, time, os
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization
from playwright.sync_api import sync_playwright

assets = sys.argv[1]
k = Ed25519PrivateKey.generate()
pem = k.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
pub_raw = k.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
pub = base64.b64encode(pub_raw).decode()
license_js = open(os.path.join(assets, "license.js"), encoding="utf-8").read()
test_license_js = re.sub(r"GS_PUBLIC_KEY_B64 = '[^']+'", f"GS_PUBLIC_KEY_B64 = '{pub}'", license_js)
server = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "-d", assets], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
errors = []
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        page = b.new_page(viewport={"width": 412, "height": 900}, locale="ar")
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.route("**/license.js", lambda r: r.fulfill(body=test_license_js, content_type="application/javascript"))
        page.goto("http://localhost:8765/index.html")
        os.makedirs("out", exist_ok=True)
        page.screenshot(path="out/1_setup.png")
        # a wrong key is refused
        other = Ed25519PrivateKey.generate().private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()).decode()
        page.fill("#suPem", other); page.fill("#suPin", "2468"); page.fill("#suPin2", "2468"); page.click("#suGo"); time.sleep(1.5)
        assert "لا يطابق" in page.inner_text("#suErr"), page.inner_text("#suErr")
        page.fill("#suPem", pem); page.click("#suGo")
        page.wait_for_selector("#app:not(.hidden)", timeout=20000)
        # issue
        req = "GSREQ1." + base64.urlsafe_b64encode(json.dumps({"u": "0f1e2d3c-4b5a-6978-8796-a5b4c3d2e1f0", "c": "مطاعم المراسيم السياحية"}, ensure_ascii=False, separators=(",", ":")).encode()).decode().rstrip("=")
        page.fill("#isDb", req); page.dispatch_event("#isDb", "input"); time.sleep(0.3)
        assert page.input_value("#isDb") == "0f1e2d3c-4b5a-6978-8796-a5b4c3d2e1f0"
        assert page.input_value("#isCustomer") == "مطاعم المراسيم السياحية"
        assert "رمز طلب صحيح" in page.inner_text("#isReq")
        page.click("#isPlus"); page.click("#isPlus")
        page.click("#isGo")
        page.wait_for_selector("#isResult:not(.hidden)", timeout=20000); time.sleep(0.5)
        page.screenshot(path="out/2_issued.png", full_page=True)
        key = page.inner_text("#isKey").strip()
        # history
        page.click('.tabs button[data-t="history"]'); time.sleep(0.5)
        assert "مطاعم المراسيم" in page.inner_text("#hsList")
        page.screenshot(path="out/3_history.png")
        # check a good key and a forged one
        page.click('.tabs button[data-t="check"]')
        page.fill("#ckKey", key); page.click("#ckGo"); time.sleep(1.5)
        assert "مفتاح أصلي" in page.inner_text("#ckOut"), page.inner_text("#ckOut")
        page.screenshot(path="out/4_check.png")
        h, p, s = key.split(".")
        data = json.loads(base64.urlsafe_b64decode(p + "=" * (-len(p) % 4)))
        data["terminals"] = 99
        forged = h + "." + base64.urlsafe_b64encode(json.dumps(data).encode()).decode().rstrip("=") + "." + s
        page.fill("#ckKey", forged); page.click("#ckGo"); time.sleep(1.5)
        assert "مزوّر" in page.inner_text("#ckOut")
        # lock, wrong PIN, right PIN
        page.click("#lockNow"); page.fill("#lkPin", "1111"); page.click("#lkGo"); time.sleep(1.5)
        assert "غير صحيح" in page.inner_text("#lkErr")
        page.screenshot(path="out/5_lock.png")
        page.fill("#lkPin", "2468"); page.click("#lkGo")
        page.wait_for_selector("#app:not(.hidden)", timeout=20000)
        # the stored key is encrypted, never plain
        stored = page.evaluate("localStorage.getItem('gs_seed')")
        assert stored.startswith("GSKS1.") and "BEGIN" not in stored
        b.close()
finally:
    server.terminate()
assert not errors, errors
# the key made in the app is valid for the Odoo module (same check as gs_license._decode)
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
h, p, s = key.split(".")
Ed25519PublicKey.from_public_bytes(pub_raw).verify(base64.urlsafe_b64decode(s + "=" * (-len(s) % 4)), f"{h}.{p}".encode())
issued = json.loads(base64.urlsafe_b64decode(p + "=" * (-len(p) % 4)))
assert issued["company"] == "مطاعم المراسيم السياحية" and issued["db_uuid"] == "0f1e2d3c-4b5a-6978-8796-a5b4c3d2e1f0", issued
print("UI test passed; issued key verified like the Odoo module:", issued)
