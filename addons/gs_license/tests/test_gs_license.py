# Copyright GOLDEN ERP. Proprietary module.
import base64
import json
from datetime import timedelta
from unittest.mock import patch

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from odoo.addons.gs_license.models.gs_license import GsLicense, set_param


def b64e(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


@tagged("post_install", "-at_install", "gs")
class TestGsLicense(TransactionCase):
    """Uses a throw-away key pair: the real private key never leaves GOLDEN ERP."""

    def setUp(self):
        super().setUp()
        self.private = Ed25519PrivateKey.generate()
        patcher = patch.object(GsLicense, "_public_key", lambda _self: self.private.public_key())
        patcher.start()
        self.addCleanup(patcher.stop)
        self.lic = self.env["gs.license"].with_context(gs_license_real=True)
        set_param(self.env, "gs_license.key", False)
        self.today = fields.Date.today()

    def _key(self, **over):
        payload = {"customer": "مطعم الاختبار", "db_uuid": self.lic._db_uuid(),
                   "expires": str(self.today + timedelta(days=365)), "terminals": 2, **over}
        body = "GS1." + b64e(json.dumps(payload).encode())
        return body + "." + b64e(self.private.sign(body.encode()))

    def test_no_free_trial(self):
        """Without a key nothing works, from the first day."""
        self.assertEqual(self.lic._status()["state"], "unlicensed")
        self.assertFalse(self.lic._is_usable())
        with self.assertRaises(UserError):
            self.lic._check("فتح الكاشير")
        status = self.lic.gs_web_status()
        self.assertFalse(status["ok"])
        self.assertTrue(status["request_code"].startswith("GSREQ1."))

    def test_key_opens_the_system(self):
        self.lic.gs_web_activate(self._key())
        self.assertTrue(self.lic._is_usable())
        self.assertEqual(self.lic.gs_web_status(), {"ok": True})

    def test_only_admin_activates(self):
        user = self.env["res.users"].create({"name": "كاشير", "login": "gs_lic_cashier",
                                             "group_ids": [(6, 0, [self.env.ref("base.group_user").id])]})
        with self.assertRaises(UserError):
            self.lic.with_user(user).gs_web_activate(self._key())

    def test_other_modules_run_in_tests(self):
        """Odoo's test runner may use the other modules without a key; real use may not."""
        self.assertTrue(self.env["gs.license"]._is_usable())

    def test_db_created_is_real(self):
        self.assertLessEqual(self.lic._db_created(), self.today)

    def test_key_bound_to_company(self):
        company = self.lic._company_name()
        self.lic._set_key(self._key(company=company))
        self.assertEqual(self.lic._check()["state"], "valid")
        with self.assertRaises(UserError):
            self.lic._set_key(self._key(company="مطعم آخر"))
        # a copied key stops working when the company is not the one it was issued for
        set_param(self.env, "gs_license.key", self._key(company="مطعم آخر"))
        self.assertEqual(self.lic._status()["state"], "other_company")
        with self.assertRaises(UserError):
            self.lic._check()
        # spacing and letter case do not matter
        self.lic._set_key(self._key(company="  " + company.upper() + " "))

    def test_request_code(self):
        code = self.lic._request_code()
        head, body = code.split(".")
        self.assertEqual(head, "GSREQ1")
        data = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
        self.assertEqual(data, {"u": self.lic._db_uuid(), "c": self.lic._company_name()})
        self.assertEqual(self.env["gs.license.wizard"].create({}).request_code, code)

    def test_valid_key_and_terminals(self):
        self.lic._set_key(self._key())
        self.assertEqual(self.lic._check(terminals_in_use=2)["state"], "valid")
        with self.assertRaises(UserError):
            self.lic._check(terminals_in_use=3)

    def test_other_database_refused(self):
        with self.assertRaises(UserError):
            self.lic._set_key(self._key(db_uuid="another-db"))

    def test_tampered_key_refused(self):
        key = self._key()
        head, body, sig = key.split(".")
        payload = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
        payload["terminals"] = 50
        forged = f"{head}.{b64e(json.dumps(payload).encode())}.{sig}"
        with self.assertRaises(UserError):
            self.lic._set_key(forged)

    def test_expiry_grace_then_blocked(self):
        set_param(self.env, "gs_license.key", self._key(expires=str(self.today - timedelta(days=3))))
        self.assertEqual(self.lic._check()["state"], "grace")
        set_param(self.env, "gs_license.key", self._key(expires=str(self.today - timedelta(days=10))))
        with self.assertRaises(UserError):
            self.lic._check()

    def test_wizard(self):
        wiz = self.env["gs.license.wizard"].with_context(gs_license_real=True).create({"key": self._key()})
        wiz.action_apply()
        wiz = self.env["gs.license.wizard"].with_context(gs_license_real=True).create({})
        self.assertEqual(wiz.state, "ساري")
        self.assertEqual(wiz.terminals, 2)
