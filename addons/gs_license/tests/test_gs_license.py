# Copyright Golden Soft. Proprietary module.
import base64
import json
from datetime import timedelta
from unittest.mock import patch

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from odoo.addons.gs_license.models.gs_license import GsLicense


def b64e(data):
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


@tagged("post_install", "-at_install", "gs")
class TestGsLicense(TransactionCase):
    """Uses a throw-away key pair: the real private key never leaves Golden Soft."""

    def setUp(self):
        super().setUp()
        self.private = Ed25519PrivateKey.generate()
        patcher = patch.object(GsLicense, "_public_key", lambda _self: self.private.public_key())
        patcher.start()
        self.addCleanup(patcher.stop)
        self.lic = self.env["gs.license"]
        self.params = self.env["ir.config_parameter"].sudo()
        self.params.set_param("gs_license.key", False)
        self.today = fields.Date.today()

    def _key(self, **over):
        payload = {"customer": "مطعم الاختبار", "db_uuid": self.lic._db_uuid(),
                   "expires": str(self.today + timedelta(days=365)), "terminals": 2, **over}
        body = "GS1." + b64e(json.dumps(payload).encode())
        return body + "." + b64e(self.private.sign(body.encode()))

    def test_trial(self):
        self.params.set_param("gs_license.trial_start", str(self.today))
        self.assertEqual(self.lic._check()["state"], "trial")
        self.params.set_param("gs_license.trial_start", str(self.today - timedelta(days=30)))
        with self.assertRaises(UserError):
            self.lic._check("فتح الكاشير")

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
        self.params.set_param("gs_license.key", self._key(expires=str(self.today - timedelta(days=3))))
        self.assertEqual(self.lic._check()["state"], "grace")
        self.params.set_param("gs_license.key", self._key(expires=str(self.today - timedelta(days=10))))
        with self.assertRaises(UserError):
            self.lic._check()

    def test_wizard(self):
        wiz = self.env["gs.license.wizard"].create({"key": self._key()})
        wiz.action_apply()
        wiz = self.env["gs.license.wizard"].create({})
        self.assertEqual(wiz.state, "ساري")
        self.assertEqual(wiz.terminals, 2)
