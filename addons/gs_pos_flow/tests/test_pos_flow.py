from odoo.tests import TransactionCase, tagged

from odoo.addons.gs_pos_flow import post_init_hook


@tagged("post_install", "-at_install", "gs")
class TestGsPosFlow(TransactionCase):

    def test_kinds_and_ready_types(self):
        Preset = self.env["pos.preset"]
        post_init_hook(self.env)
        presets = Preset.search([])
        self.assertTrue(presets, "a restaurant has sale types")
        self.assertTrue(all(presets.mapped("gs_kind")))
        delivery = Preset.create({"name": "توصيل خارجي", "identification": "address"})
        delivery._gs_guess_kind()
        self.assertEqual(delivery.gs_kind, "delivery")

    def test_loaded_in_the_register(self):
        config = self.env["pos.config"].search([], limit=1)
        self.assertIn("gs_kind", self.env["pos.preset"]._load_pos_data_fields(config))
        self.assertIn("gs_pos_preset_id", self.env["hr.employee"]._load_pos_data_fields(config))
        takeaway = self.env["pos.preset"].create({"name": "سفري الكاشير", "gs_kind": "takeaway"})
        emp = self.env["hr.employee"].create({"name": "كاشير السفري", "gs_pos_preset_id": takeaway.id})
        self.assertEqual(emp.gs_pos_preset_id.gs_kind, "takeaway")
