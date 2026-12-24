# Copyright Golden Soft. Proprietary module.
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install", "gs")
class TestGsQuickCode(TransactionCase):

    def test_menu_items_have_numbers(self):
        items = self.env["product.template"].search([("available_in_pos", "=", True), ("pos_categ_ids", "!=", False)])
        self.assertTrue(items)
        codes = [p.default_code for p in items if p.default_code]
        self.assertEqual(len(codes), len(items), "every restaurant item has a number")
        self.assertEqual(len(codes), len(set(codes)), "no number is used twice")
        first = self.env["pos.category"].search([], order="sequence, id", limit=1)
        firsts = items.filtered(lambda p: p.pos_categ_ids[:1] == first)
        self.assertTrue(all(p.default_code.startswith("1") and len(p.default_code) == 3 for p in firsts))

    def test_numbering_keeps_given_numbers(self):
        categ = self.env["pos.category"].search([], order="sequence, id", limit=1)
        kept = self.env["product.template"].create({"name": "صنف مرقم", "available_in_pos": True,
                                                     "default_code": "777", "pos_categ_ids": [(6, 0, categ.ids)]})
        new = self.env["product.template"].create({"name": "صنف جديد", "available_in_pos": True,
                                                    "pos_categ_ids": [(6, 0, categ.ids)]})
        done = self.env["product.template"].gs_number_pos_products(kept | new)
        self.assertEqual(done, 1)
        self.assertEqual(kept.default_code, "777")
        self.assertTrue(new.default_code)
        others = self.env["product.template"].search([("default_code", "=", new.default_code)])
        self.assertEqual(others, new)

    def test_button_in_items_list(self):
        action = self.env.ref("gs_pos_quick_code.action_number_pos_products")
        self.assertEqual(action.binding_model_id.model, "product.template")
        res = self.env["product.template"].browse().action_gs_number_pos_products()
        self.assertEqual(res["tag"], "display_notification")
