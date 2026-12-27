"""Security check: each role tries what it must not do, straight to the server (no screens),
and the entry points open without signing in are probed. Every line must say ok."""
import http.cookiejar, json, sys, time, urllib.error, urllib.request

BASE = "http://localhost:8069"
results = []


def ok(cond, what):
    results.append((bool(cond), what))
    print(("ok  " if cond else "FAIL") + " " + what, flush=True)


class Client:
    def __init__(self):
        self.jar = http.cookiejar.CookieJar()
        self.op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.jar))

    def raw(self, path, data=None, headers=None, method=None):
        req = urllib.request.Request(BASE + path, data=data, headers=headers or {}, method=method)
        try:
            with self.op.open(req, timeout=60) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            return e.code, e.read().decode("utf-8", "replace")

    def json(self, path, params):
        body = json.dumps({"jsonrpc": "2.0", "method": "call", "params": params}).encode()
        status, text = self.raw(path, body, {"Content-Type": "application/json"})
        try:
            return json.loads(text)
        except ValueError:
            return {"error": {"message": f"HTTP {status}: {text[:120]}"}}

    def login(self, login, password):
        r = self.json("/web/session/authenticate", {"db": "shot", "login": login, "password": password})
        return (r.get("result") or {}).get("uid")

    def call(self, model, method, args, kwargs=None):
        return self.json("/web/dataset/call_kw", {"model": model, "method": method, "args": args, "kwargs": kwargs or {}})


def refused(r):
    return "error" in r


admin = Client()
assert admin.login("admin", "admin"), "admin login"
ids = lambda model, dom: admin.call(model, "search", [dom], {"limit": 1}).get("result") or [0]
system_group = admin.call("ir.model.data", "check_object_reference", ["base", "group_system"]).get("result", [0, 0])[1]
role_admin = admin.call("ir.model.data", "check_object_reference", ["gs_access", "role_system_admin"]).get("result", [0, 0])[1]
role_cashier = admin.call("ir.model.data", "check_object_reference", ["gs_access", "role_cashier"]).get("result", [0, 0])[1]
company = ids("res.company", [])[0]
module = ids("ir.module.module", [["state", "=", "uninstalled"]])[0]
audit = ids("gs.audit.log", [])[0]
program = ids("loyalty.program", [])[0]

# --------------------------------------------------------------- every role, straight to the server
ROLES = ["cashier", "supervisor", "cook", "storekeeper", "accountant", "hr", "hrm", "auditor", "branch", "company"]
MAY_READ_ACCOUNTING = {"accountant", "auditor", "branch", "company"}
MAY_READ_PAYROLL = {"hr", "hrm", "company", "accountant", "auditor", "branch"}
MAY_EDIT_OFFERS = {"branch", "company"}
for tag in ROLES:
    c = Client()
    uid = c.login("gs_" + tag, "Check-gs_" + tag)
    ok(uid, f"[{tag}] signs in")
    if not uid:
        continue
    attempts = [
        ("makes himself an administrator", "res.users", "write", [[uid], {"group_ids": [[4, system_group]]}]),
        ("gives himself the administrator role", "gs.user.role", "create", [{"user_id": uid, "role_id": role_admin}]),
        ("changes the rights of a role", "gs.role", "write", [[role_cashier], {"pos_max_discount": 100}]),
        ("reads the server settings", "ir.config_parameter", "search_read", [[]], {"fields": ["key", "value"], "limit": 5}),
        ("installs an app", "ir.module.module", "button_immediate_install", [[module]]),
        ("adds a program to the server", "ir.actions.server", "create", [{"name": "x", "model_id": 1, "state": "code", "code": "1"}]),
        ("adds a scheduled job", "ir.cron", "create", [{"name": "x", "model_id": 1, "state": "code", "code": "1", "interval_number": 1}]),
        ("renames the company", "res.company", "write", [[company], {"name": "hacked"}]),
        ("edits the audit log", "gs.audit.log", "write", [[audit], {"detail": "x"}]),
        ("deletes the audit log", "gs.audit.log", "unlink", [[audit]]),
        ("changes the licence", "gs.license", "create", [{}]),
        ("reads a waiter phone's secret", "gs.waiter.device", "search_read", [[]], {"fields": ["token_hash"]}),
    ]
    for what, model, method, args, *kw in attempts:
        r = c.call(model, method, args, kw[0] if kw else None)
        ok(refused(r), f"[{tag}] cannot: {what}")
    # the register's staff may read only the invoices of register orders (to print them), no other entry
    r = c.call("account.move", "search_read", [[["pos_order_ids", "=", False]]], {"fields": ["name"], "limit": 1})
    if tag in MAY_READ_ACCOUNTING:
        ok(not refused(r), f"[{tag}] accounting entries readable")
    else:
        ok(refused(r) or not r.get("result"), f"[{tag}] no accounting entry outside register invoices ({r.get('result') or 'refused'})")
    r = c.call("gs.payslip", "search_read", [[]], {"fields": ["name"], "limit": 1})
    if tag not in MAY_READ_PAYROLL:
        ok(refused(r), f"[{tag}] payslips refused")
    r = c.call("hr.employee", "search_read", [[]], {"fields": ["name", "private_phone", "private_email"], "limit": 1})
    if tag not in {"hr", "hrm", "company", "branch"}:
        ok(refused(r), f"[{tag}] employees' private details refused")
    if program:
        r = c.call("loyalty.program", "write", [[program], {"name": "x"}])
        ok(refused(r) != (tag in MAY_EDIT_OFFERS), f"[{tag}] offers: {'editable' if tag in MAY_EDIT_OFFERS else 'not editable'}")
    # undo anything a wrongly allowed write changed
    admin.call("loyalty.program", "write", [[program], {"name": "خصم الساعة"}]) if program else None

# --------------------------------------------------------------- not signed in
anon = Client()
r = anon.call("res.partner", "search_read", [[]], {"fields": ["name"], "limit": 1})
ok(refused(r), "not signed in: no data from the server")
st, _ = anon.raw("/gs/api/v1/menu")
ok(st == 401, f"delivery API without a key refused ({st})")
st, _ = anon.raw("/gs/api/v1/menu", headers={"Authorization": "Bearer wrong-key-123"})
ok(st == 401, f"delivery API with a wrong key refused ({st})")
codes = []
for i in range(12):
    st, _ = anon.raw("/gs/waiter/pair", json.dumps({"code": f"{i:06d}"}).encode(), {"Content-Type": "application/json"}, "POST")
    codes.append(st)
ok(all(s in (403, 429) for s in codes) and 429 in codes, f"waiter pairing: wrong codes refused, then slowed down ({codes})")
st, _ = anon.raw("/gs/waiter/start", b"login=gs-waiter-x&token=bad", {"Content-Type": "application/x-www-form-urlencoded"}, "POST")
ok(st in (403, 429), f"waiter start with a wrong token refused ({st})")

# login lockout: 5 wrong passwords lock the account, the right one is then refused too
lk = Client()
for _ in range(5):
    lk.login("gs_lockme", "wrong")
ok(not Client().login("gs_lockme", "Check-gs_lockme"), "5 wrong passwords lock the account (right password refused)")

bad = [w for c_, w in results if not c_]
print("SECURITY", len(results) - len(bad), "ok,", len(bad), "failed")
sys.exit(1 if bad else 0)
