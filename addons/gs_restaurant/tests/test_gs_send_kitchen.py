# Copyright Golden Soft. Proprietary module.
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsSendToKitchen(TransactionCase):

    def test_register_knows_kitchen_screen_sections(self):
        config = self.env["pos.config"].search([("name", "=", "كاشير المطعم")], limit=1)
        if not config:
            self.skipTest("restaurant register not installed")
        ids = config._gs_kds_category_ids()
        self.assertTrue(ids, "with kitchen screens and no printer the Send button needs these sections")
        read = config._load_pos_data_read(config, config)
        self.assertEqual(sorted(read[0]["_gs_kds_categ_ids"]), sorted(ids))
