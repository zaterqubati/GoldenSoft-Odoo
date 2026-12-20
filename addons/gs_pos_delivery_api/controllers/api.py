# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""REST API for the delivery app.  Authorization: Bearer <key from POS > Configuration > Delivery app>.

GET  /gs/api/v1/menu                      categories and products with Odoo prices
POST /gs/api/v1/orders                    {"external_ref", "customer": {"name","phone","address"},
                                           "lines": [{"product_id","qty","note"}], "note"}
GET  /gs/api/v1/orders/<external_ref>     status: state (open/paid/cancelled), kitchen (received/preparing/ready/picked_up)
POST /gs/api/v1/orders/<external_ref>/cancel
"""
import json
import logging

from odoo import SUPERUSER_ID, http
from odoo.exceptions import UserError, ValidationError
from odoo.http import request

_logger = logging.getLogger(__name__)


def _orders():
    """API calls come without a logged-in user: run them as the system user."""
    return request.env(user=SUPERUSER_ID)["pos.order"]


def _json(data, status=200):
    return request.make_json_response(data, status=status)


def _authorized():
    header = request.httprequest.headers.get("Authorization", "")
    token = header[7:].strip() if header.lower().startswith("bearer ") else ""
    return _orders()._gs_api_check_token(token)


def _guard(func):
    def wrapper(*args, **kwargs):
        if not _authorized():
            return _json({"error": "unauthorized"}, 401)
        try:
            return func(*args, **kwargs)
        except (ValidationError, ValueError, KeyError) as e:     # ValidationError is a UserError: first
            return _json({"error": "bad_request", "detail": str(e)}, 400)
        except UserError as e:
            msg = str(e)
            code = 409 if msg in ("register_closed", "not_cancellable") else 403
            return _json({"error": msg}, code)
    wrapper.__name__ = func.__name__
    return wrapper


class GsDeliveryApi(http.Controller):

    @http.route("/gs/api/v1/menu", type="http", auth="none", methods=["GET"], csrf=False, readonly=True)
    @_guard
    def menu(self, **_kw):
        return _json(_orders()._gs_api_menu())

    @http.route("/gs/api/v1/orders", type="http", auth="none", methods=["POST"], csrf=False, readonly=False)
    @_guard
    def create_order(self, **_kw):
        data = json.loads(request.httprequest.get_data() or b"{}")
        return _json(_orders()._gs_api_create(data), 201)

    @http.route("/gs/api/v1/orders/<string:ref>", type="http", auth="none", methods=["GET"], csrf=False, readonly=True)
    @_guard
    def get_order(self, ref, **_kw):
        res = _orders()._gs_api_get(ref)
        return _json(res) if res else _json({"error": "not_found"}, 404)

    @http.route("/gs/api/v1/orders/<string:ref>/cancel", type="http", auth="none", methods=["POST"], csrf=False, readonly=False)
    @_guard
    def cancel_order(self, ref, **_kw):
        res = _orders()._gs_api_cancel(ref)
        return _json(res) if res else _json({"error": "not_found"}, 404)
