"""Lists what still shows in English in the Arabic interface: menus and screen titles."""
import json, re, urllib.request
from http.cookiejar import CookieJar

base = "http://localhost:8069"
jar = CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def call(url, params):
    req = urllib.request.Request(base + url, json.dumps({"jsonrpc": "2.0", "method": "call", "params": params}).encode(),
                                 {"Content-Type": "application/json"})
    return json.loads(op.open(req, timeout=120).read())


import os
r = call("/web/session/authenticate", {"db": "shot", "login": "admin", "password": "admin"})
print("login:", "error" not in r)
ctx = {"lang": "ar_001"}
latin = re.compile(r"[A-Za-z]{2,}")


def kw(model, method, args, **k):
    k.setdefault("context", ctx)
    r = call("/web/dataset/call_kw", {"model": model, "method": method, "args": args, "kwargs": k})
    if "error" in r:
        print("ERR", model, method, r["error"]["data"]["message"][:200])
        return []
    return r["result"]


langs = kw("res.lang", "search_read", [[["active", "=", True]]], fields=["code"])
print("langs:", [l["code"] for l in langs])
if not any(l["code"] == "ar_001" for l in langs):
    ctx["lang"] = next((l["code"] for l in langs if l["code"].startswith("ar")), "ar_001")
menus = kw("ir.ui.menu", "search_read", [[]], fields=["complete_name", "name", "action"])
xml = {r["res_id"]: r["complete_name"] for r in kw("ir.model.data", "search_read", [[["model", "=", "ir.ui.menu"]]], fields=["res_id", "complete_name"], context={})}
n = 0
for m in menus:
    if latin.search(m["name"]):
        n += 1
        print(f"MENU|{xml.get(m['id'], '')}|{m['name']}|{m['complete_name']}")
acts = kw("ir.actions.act_window", "search_read", [[]], fields=["name", "res_model"])
axml = {r["res_id"]: r["complete_name"] for r in kw("ir.model.data", "search_read", [[["model", "=", "ir.actions.act_window"]]], fields=["res_id", "complete_name"], context={})}
used = {int(m["action"].split(",")[1]) for m in menus if m.get("action") and m["action"].startswith("ir.actions.act_window,")}
for a in acts:
    if a["id"] in used and latin.search(a["name"]):
        n += 1
        print(f"ACTION|{axml.get(a['id'], '')}|{a['name']}|{a['res_model']}")
print("ENGLISH", n)
