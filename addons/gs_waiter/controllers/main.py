# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""The waiter app's three calls.

POST /gs/waiter/pair    {"code": "123456"}           -> {"login", "token", "device", "restaurant", "config_id"}
POST /gs/waiter/check   {"login", "token"}            -> {"ok": true, "restaurant", "device"} or 403
POST /gs/waiter/start   form: login, token            -> signs the session in, then the register
"""
import json
import time
from collections import defaultdict, deque

from odoo import SUPERUSER_ID, http
from odoo.exceptions import AccessDenied
from odoo.http import request

try:                                    # Odoo 20: the session functions live in odoo.http.session
    from odoo.http.session import authenticate as _session_authenticate
except ImportError:                     # older versions: a method of the session
    def _session_authenticate(session, env, credential):
        return session.authenticate(env, credential)

WINDOW = 600            # seconds
PER_IP = 10             # wrong codes from one address in the window
OVERALL = 50            # wrong codes from everywhere in the window
_fails = defaultdict(deque)


def _limited(ip):
    now = time.monotonic()
    for key in (ip, "*"):
        q = _fails[key]
        while q and now - q[0] > WINDOW:
            q.popleft()
    return len(_fails[ip]) >= PER_IP or len(_fails["*"]) >= OVERALL


def _failed(ip):
    now = time.monotonic()
    _fails[ip].append(now)
    _fails["*"].append(now)


def _json(data, status=200):
    return request.make_json_response(data, status=status)


def _guard(func):
    """Public calls of the phone: too many wrong codes or secrets from one place are refused for a while."""
    def wrapper(*args, **kwargs):
        ip = request.httprequest.remote_addr or "?"
        if _limited(ip):
            return _json({"error": "too_many_attempts"}, 429)
        try:
            return func(*args, **kwargs)
        except AccessDenied:
            _failed(ip)
            return _json({"error": "denied"}, 403)
    wrapper.__name__ = func.__name__
    return wrapper


def _body():
    try:
        return json.loads(request.httprequest.get_data() or b"{}")
    except ValueError:
        return {}


class GsWaiter(http.Controller):

    @http.route("/gs/waiter/pair", type="http", auth="none", methods=["POST"], csrf=False, readonly=False)
    @_guard
    def pair(self, **_kw):
        return _json(request.env(user=SUPERUSER_ID)["gs.waiter.device"]._gs_pair(_body().get("code")))

    @http.route("/gs/waiter/check", type="http", auth="none", methods=["POST"], csrf=False, readonly=True)
    @_guard
    def check(self, **_kw):
        data = _body()
        device = request.env(user=SUPERUSER_ID)["gs.waiter.device"]._gs_device(data.get("login"), data.get("token"))
        if not device or not device.active:
            raise AccessDenied()
        return _json({"ok": True, "restaurant": device.config_id.company_id.name, "device": device.name})

    @http.route("/gs/waiter/start", type="http", auth="none", methods=["POST"], csrf=False, readonly=False)
    @_guard
    def start(self, login=None, token=None, **_kw):
        credential = {"type": "gs_waiter", "login": login or "", "token": token or ""}
        try:
            _session_authenticate(request.session, request.env, credential)
        except AccessDenied:
            _failed(request.httprequest.remote_addr or "?")
            return request.make_response(
                "<html dir='rtl'><body style='font-family:sans-serif;text-align:center;padding:40px'>"
                "<h2>هذا الجهاز غير مربوط</h2><p>اطلب من المدير رمز ربط جديد.</p></body></html>",
                headers=[("Content-Type", "text/html; charset=utf-8")], status=403)
        device = request.env(user=SUPERUSER_ID)["gs.waiter.device"].search([("user_id.login", "=", login)], limit=1)
        return request.redirect(f"/pos/ui?config_id={device.config_id.id}", local=True)
