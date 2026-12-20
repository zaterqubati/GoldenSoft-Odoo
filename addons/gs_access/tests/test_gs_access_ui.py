from datetime import timedelta

from odoo import Command, fields
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestGsAccessScreens(TransactionCase):

    def test_matrix_of_a_ready_role_is_read_only(self):
        cashier = self.env.ref("gs_access.role_cashier")
        data = self.env["gs.role"].gs_matrix_data(cashier.id)
        self.assertFalse(data["editable"])
        self.assertEqual(len(data["ops"]), 10)
        rows = {r["model"]: r for u in data["units"] for r in u["rows"]}
        self.assertTrue(rows["pos.order"]["cells"]["view"]["on"])
        self.assertFalse(rows["pos.order"]["cells"]["cancel"]["on"])
        self.assertNotIn("approve", rows["pos.order"]["cells"], "approve does not apply to register orders")
        admin = self.env.ref("base.user_admin")      # a person (the superuser bypasses the lock)
        with self.assertRaises(UserError):
            self.env["gs.role"].with_user(admin).gs_matrix_save(cashier.id, [], {})

    def test_matrix_save_on_a_copy(self):
        copy = self.env["gs.role"].browse(self.env.ref("gs_access.role_cashier").action_copy_role()["res_id"])
        data = self.env["gs.role"].gs_matrix_data(copy.id)
        self.assertTrue(data["editable"])
        rows = {r["model"]: r for u in data["units"] for r in u["rows"]}
        wanted = [c["id"] for m, r in rows.items() for op, c in r["cells"].items() if c["on"] and (m, op) != ("pos.order", "update")]
        wanted.append(rows["pos.order"]["cells"]["cancel"]["id"])
        data = self.env["gs.role"].gs_matrix_save(copy.id, wanted, {"pos.order": "own"})
        self.assertFalse(copy._gs_has_permission("pos.order.update"))
        self.assertTrue(copy._gs_has_permission("pos.order.cancel"))
        self.assertEqual(set(copy.permission_line_ids.filtered(lambda l: l.permission_id.model == "pos.order").mapped("scope")), {"own"})
        access = copy.access_ids.filtered(lambda a: a.model_id.model == "pos.order")
        self.assertEqual(access.operation, "cr")

    def test_effective_permissions(self):
        user = self.env["res.users"].with_context(no_reset_password=True).create({"name": "عرض", "login": "gs_eff_user"})
        today = fields.Date.context_today(user)
        self.env["gs.user.role"].create({"user_id": user.id, "role_id": self.env.ref("gs_access.role_cashier").id})
        self.env["gs.user.role"].create({"user_id": user.id, "role_id": self.env.ref("gs_access.role_storekeeper").id,
                                         "valid_until": today - timedelta(days=1)})
        self.env.flush_all()
        rows = self.env["gs.effective.permission"].search([("user_id", "=", user.id)])
        self.assertEqual(rows.role_id, self.env.ref("gs_access.role_cashier"))
        self.assertIn("pos.order.view", rows.permission_id.mapped("code"))
        self.assertEqual(user.action_gs_my_permissions()["domain"], [("user_id", "=", user.id)])
