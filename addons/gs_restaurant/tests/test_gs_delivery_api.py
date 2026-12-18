# Copyright Golden Soft. Proprietary module.
import json

from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsDeliveryApi(HttpCase):
    """The delivery app's calls, over HTTP."""

    def setUp(self):
        super().setUp()
        self.config = self.env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
        settings = self.env["gs.delivery.settings"].create({"config_id": self.config.id})
        settings.action_new_token()
        self.token = settings.token
        self.config.open_ui()
        self.config.current_session_id.set_opening_control(0, "")     # the cashier confirms the opening cash
        self.mandi = self.env["product.product"].search([("name", "=", "نص مندي لحم")])

    def _call(self, method, path, body=None, token=None):
        headers = {"Authorization": f"Bearer {token or self.token}", "Content-Type": "application/json"}
        url = f"/gs/api/v1{path}"
        if method == "GET":
            return self.url_open(url, headers=headers)
        return self.url_open(url, data=json.dumps(body or {}), headers=headers)

    def test_wrong_key_refused(self):
        self.assertEqual(self._call("GET", "/menu", token="nope").status_code, 401)

    def test_menu(self):
        res = self._call("GET", "/menu")
        self.assertEqual(res.status_code, 200)
        data = res.json()
        self.assertEqual(data["currency"], "YER")
        names = {p["name"]: p["price"] for p in data["products"]}
        self.assertEqual(names["نص مندي لحم"], 12500)

    def test_order_to_kitchen_status_and_cancel(self):
        body = {"external_ref": "APP-1001", "customer": {"name": "أحمد", "phone": "777000111", "address": "المنصورة"},
                "lines": [{"product_id": self.mandi.id, "qty": 2, "price": 1, "note": "حار"}], "note": "اتصل عند الوصول"}
        res = self._call("POST", "/orders", body)
        self.assertEqual(res.status_code, 201, res.text)
        data = res.json()
        self.assertEqual(data["total"], 25000, "prices come from Odoo, not from the app")
        self.assertEqual((data["state"], data["kitchen"]), ("open", "received"))
        order = self.env["pos.order"].search([("gs_external_ref", "=", "APP-1001")])
        self.assertEqual(order.partner_id.phone, "777000111")
        self.assertTrue(order.prep_order_ids, "sent to the kitchen screen")
        # same reference twice: no duplicate
        self.assertEqual(self._call("POST", "/orders", body).json()["id"], data["id"])
        order.prep_order_ids.gs_kds_next()
        self.assertEqual(self._call("GET", "/orders/APP-1001").json()["kitchen"], "preparing")
        res = self._call("POST", "/orders/APP-1001/cancel")
        self.assertEqual(res.json()["state"], "cancelled")
        self.assertEqual(self._call("GET", "/orders/NOPE").status_code, 404)

    def test_closed_register(self):
        self.config.current_session_id.write({"state": "closing_control"})   # the cashier is closing
        res = self._call("POST", "/orders", {"external_ref": "APP-2", "lines": [{"product_id": self.mandi.id, "qty": 1}]})
        self.assertEqual(res.status_code, 409)
        self.assertEqual(res.json()["error"], "register_closed")
