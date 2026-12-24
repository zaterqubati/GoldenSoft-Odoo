# Copyright Golden Soft. Proprietary module.
from odoo import api, models


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.model
    def gs_number_pos_products(self, records=None):
        """Give every register item without a number one by its category:
        first category 101, 102 ...; second 201, 202 ... An item that already
        has a number keeps it, and no number is given twice."""
        products = records if records is not None else self.search([("available_in_pos", "=", True)])
        products = products.filtered(lambda p: p.available_in_pos and not p.default_code)
        if not products:
            return 0
        used = set(self.with_context(active_test=False).search([("default_code", "!=", False)]).mapped("default_code"))
        categs = self.env["pos.category"].search([], order="sequence, id")
        rank = {c.id: i for i, c in enumerate(categs, start=1)}
        groups = {}
        for p in products.sorted(lambda p: (p.pos_categ_ids[:1].sequence if p.pos_categ_ids else 10**6, p.id)):
            first = p.pos_categ_ids.sorted(lambda c: (c.sequence, c.id))[:1]
            groups.setdefault(rank.get(first.id, len(categs) + 1), []).append(p)
        done = 0
        for block, items in sorted(groups.items()):
            number = block * 100
            for p in items:
                number += 1
                while str(number) in used:
                    number += 1
                p.default_code = str(number)
                used.add(str(number))
                done += 1
        return done

    def action_gs_number_pos_products(self):
        done = self.gs_number_pos_products(self or None)
        return {
            "type": "ir.actions.client", "tag": "display_notification",
            "params": {"type": "success", "message": "تم ترقيم %s صنفاً. الأصناف التي لها رقم بقيت كما هي." % done},
        }
