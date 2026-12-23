# Copyright Golden Soft. Proprietary module.
import json
from unittest.mock import patch

from odoo.exceptions import AccessDenied
from odoo.tests import HttpCase, tagged
from odoo.tools import mute_logger


@tagged("post_install", "-at_install", "gs")
class TestGsWaiter(HttpCase):
    """Waiters' phones: pairing, signing in with the device secret, and the 'ready' alert."""

    def setUp(self):
        super().setUp()
        self.config = self.env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
        self.device = self.env["gs.waiter.device"].create({"name": "جوال أحمد", "config_id": self.config.id})

    def _post(self, path, body):
        return self.url_open(path, data=json.dumps(body), headers={"Content-Type": "application/json"})

    def _pair(self):
        res = self._post("/gs/waiter/pair", {"code": self.device.pair_code})
        self.assertEqual(res.status_code, 200, res.text)
        return res.json()

    def test_device_user_is_a_waiter(self):
        user = self.device.user_id
        self.assertTrue(user and user.active)
        self.assertIn(self.env.ref("gs_access.role_waiter"), user.gs_user_role_ids.role_id if "gs_user_role_ids" in user._fields
                      else self.env["gs.user.role"].search([("user_id", "=", user.id)]).role_id)
        self.assertTrue(user.has_group("point_of_sale.group_pos_user"))
        self.assertFalse(user.has_group("point_of_sale.group_pos_manager"), "a waiter's phone is not a manager")
        self.assertRegex(self.device.pair_code, r"^\d{6}$")

    def test_register_loads_for_the_phone(self):
        """The phone's user (waiter role, no HR rights) can load the register: employees and their rights."""
        self.config.open_ui()
        session = self.config.current_session_id
        data = session.with_user(self.device.user_id).load_data({"records": {}, "search_params": {}})
        self.assertIn("hr.employee", data)
        self.assertTrue(data["hr.employee"]["records"], "the waiters to pick from")
        cashier = self.env["res.users"].with_context(no_reset_password=True).create(
            {"name": "كاشير بلا موارد بشرية", "login": "plain-cashier", "password": "Plain-Cashier-1"})
        self.env["gs.user.role"].create({"user_id": cashier.id, "role_id": self.env.ref("gs_access.role_cashier").id})
        self.assertTrue(session.with_user(cashier).load_data({"records": {}, "search_params": {}}))

    def test_pair_check_start(self):
        self.assertEqual(self._post("/gs/waiter/pair", {"code": "000000" if self.device.pair_code != "000000" else "111111"}).status_code, 403)
        data = self._pair()
        self.assertEqual(data["login"], self.device.user_id.login)
        self.assertEqual(data["config_id"], self.config.id)
        self.assertFalse(self.device.pair_code, "a code works once")
        self.assertEqual(self.device.state, "paired")
        self.assertEqual(self._post("/gs/waiter/pair", {"code": data["token"][:6]}).status_code, 403)
        ok = self._post("/gs/waiter/check", {"login": data["login"], "token": data["token"]})
        self.assertEqual(ok.status_code, 200)
        self.assertEqual(self._post("/gs/waiter/check", {"login": data["login"], "token": "nope"}).status_code, 403)
        # signing in with the secret opens the register as the device's user
        res = self.url_open("/gs/waiter/start", data={"login": data["login"], "token": data["token"]}, allow_redirects=False)
        self.assertIn(res.status_code, (302, 303), res.text[:300])
        self.assertIn(f"/pos/ui?config_id={self.config.id}", res.headers.get("Location", ""))
        info = self._post("/web/session/get_session_info", {"jsonrpc": "2.0", "method": "call", "params": {}}).json()
        self.assertEqual(info["result"]["uid"], self.device.user_id.id)
        # the failed sign-in is counted in its own transaction, which waits on this test's row: silence it here
        with mute_logger("odoo.sql_db", "odoo.addons.gs_access.models.gs_security"):
            bad = self.url_open("/gs/waiter/start", data={"login": data["login"], "token": "wrong"}, allow_redirects=False)
        self.assertEqual(bad.status_code, 403)

    def test_new_code_and_archive_stop_the_phone(self):
        data = self._pair()
        Users = self.env["res.users"]
        credential = {"type": "gs_waiter", "login": data["login"], "token": data["token"]}
        self.assertEqual(Users.authenticate(credential, {"interactive": False})["uid"], self.device.user_id.id)
        self.device.action_pair_code()
        with self.assertRaises(AccessDenied):
            Users.authenticate(credential, {"interactive": False})
        self.assertEqual(self._post("/gs/waiter/check", {"login": data["login"], "token": data["token"]}).status_code, 403)
        self.device.active = False
        self.assertFalse(self.device.user_id.active)
        with self.assertRaises(AccessDenied):
            Users.authenticate({"type": "password", "login": data["login"], "password": "x"}, {"interactive": False})

    def test_ready_alert_reaches_the_register(self):
        settings = self.env["gs.delivery.settings"].create({"config_id": self.config.id})
        settings.action_new_token()
        self.config.open_ui()
        self.config.current_session_id.set_opening_control(0, "")
        mandi = self.env["product.product"].search([("name", "=", "نص مندي لحم")], limit=1)
        res = self.env["pos.order"]._gs_api_create({"external_ref": "W-1", "lines": [{"product_id": mandi.id, "qty": 1}]})
        order = self.env["pos.order"].browse(res["id"])
        sent = []
        Config = type(self.env["pos.config"])
        original = Config._notify

        def spy(config, *notifications, **kw):
            sent.append(notifications)
            return original(config, *notifications, **kw)

        with patch.object(Config, "_notify", spy):
            order.prep_order_ids.with_context(gs_kds=True).write({"gs_state": "ready"})
        ready = [n for n in sent if n and n[0] == "GS_KITCHEN_READY"]
        self.assertTrue(ready, sent)
        self.assertEqual(ready[0][1]["order_id"], order.id)
