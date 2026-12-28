"""Without a valid GOLDEN ERP key the system does not work: only signing in and the license screen.

Checked on the server for every request that does something (the web client's calls that change
data or run actions, the register, reports, exports, external RPC); the web client also shows the
license screen instead of the menus. Reading the screens' structure stays open so that the license
screen itself, the user menu and the notifications can load.
"""
import werkzeug

from odoo import models
from odoo.exceptions import UserError
from odoo.http import request

BLOCKED_PATHS = ("/pos/", "/pos-self/", "/report/", "/web/export/", "/json/2/", "/xmlrpc", "/jsonrpc",
                 "/web/content", "/gs_pos_delivery/", "/gs_waiter/")
CALL_PATHS = ("/web/dataset/call_kw", "/web/dataset/call_button")
# models the license screen, the sign-in, the user menu and the notifications need
OPEN_MODELS = ("gs.license", "res.users", "res.users.settings", "res.lang", "bus.", "mail.", "discuss.",
               "ir.ui.view", "ir.ui.menu", "ir.actions.", "ir.http", "res.company", "web_tour.")
READ_METHODS = {"read", "web_read", "search_read", "web_search_read", "search", "search_count", "name_search",
                "web_name_search", "read_group", "web_read_group", "formatted_read_group", "fields_get",
                "get_views", "load_views", "default_get", "onchange", "has_group", "check_access_rights",
                "has_access", "display_name", "name_get", "read_progress_bar", "get_formview_id"}


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    @classmethod
    def _pre_dispatch(cls, rule, args):
        super()._pre_dispatch(rule, args)
        try:
            cls._gs_license_gate()
        except RuntimeError:
            pass   # outside a request

    @classmethod
    def _gs_call_target(cls, path):
        """(model, method) of a web client call, from the JSON body Odoo will run (the address
        /web/dataset/call_kw/<model>/<method> is only a label and could say something else)."""
        try:
            params = (request.get_json_data() or {}).get("params") or {}
        except Exception:
            params = {}
        model, method = params.get("model") or "", params.get("method") or ""
        if not model:
            parts = path.split("/")
            if len(parts) >= 6:
                model, method = parts[4], parts[5]
        return model, method

    @classmethod
    def _gs_license_gate(cls):
        if not request or not request.env.uid or request.env.user._is_public():
            return
        path = request.httprequest.path
        if path.startswith(CALL_PATHS):
            model, method = cls._gs_call_target(path)
            if model.startswith(OPEN_MODELS) or method in READ_METHODS:
                return
        elif not path.startswith(BLOCKED_PATHS):
            return
        License = request.env["gs.license"].sudo()
        if License._is_usable():
            return
        if request.httprequest.method == "GET" and path.startswith(("/pos/", "/pos-self/")):
            werkzeug.exceptions.abort(request.redirect("/odoo"))
        status = License._status()
        contact = License._gs_contact()
        raise UserError(f"{status.get('message', '')}\nلا يعمل GOLDEN ERP بدون مفتاح ترخيص ساري.\n"
                        f"رمز الطلب: {License._request_code()}\nللتفعيل تواصل مع: {contact}")
