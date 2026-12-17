# Copyright Golden Soft. Proprietary module, see LICENSE.
from odoo import Command, fields
from odoo.exceptions import UserError
from odoo.tests import tagged

from odoo.addons.point_of_sale.tests.test_pos_accounting import TestPosAccounting


class GsPosCase(TestPosAccounting):
    """Reuses Odoo's POS accounting fixtures (company, taxes, cash/bank methods, product_6 at
    10 + 6% tax = 10.60) without re-running Odoo's own test methods."""


# do not collect the inherited Odoo test methods in this module
for _name in [n for n in dir(TestPosAccounting) if n.startswith("test")]:
    setattr(GsPosCase, _name, None)


@tagged("post_install", "-at_install", "gs")
class TestGsMultiCurrency(GsPosCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # 1 company currency = 2.0 SAR in the test fixtures
        cls.fx = cls.setup_other_currency("SAR")
        cls.base = cls.pos_config.currency_id
        cls.cash_pm.currency_ids = [Command.set([cls.base.id, cls.fx.id])]

    # ---------- helpers ----------
    def _paid_order(self, payments, amount_return=0.0):
        """Send a paid order like the POS UI does. payments: list of (amount_base, fx_amount or None)."""
        session = self.get_pos_session()
        p = self.product_6
        total = 10.6
        payment_cmds = []
        for amount, fx_amount in payments:
            vals = {"payment_method_id": self.cash_pm.id, "amount": amount}
            if fx_amount is not None:
                vals.update(foreign_currency_id=self.fx.id, amount_currency=fx_amount)
            payment_cmds.append(Command.create(vals))
        order = {
            "amount_total": total,
            "amount_tax": 0.6,
            "amount_paid": sum(a for a, _ in payments) + amount_return,
            "amount_return": amount_return,
            "state": "paid",
            "date_order": fields.Datetime.to_string(fields.Datetime.now()),
            "company_id": self.env.company.id,
            "session_id": session.id,
            "lines": [Command.create({
                "qty": 1, "product_id": p.id, "price_unit": p.lst_price,
                "price_subtotal": 10.0, "price_subtotal_incl": total,
                "tax_ids": [Command.set(p.taxes_id.ids)],
            })],
            "payment_ids": payment_cmds,
        }
        data = self.env["pos.order"].sync_from_ui([order])
        return self.env["pos.order"].browse(data["pos.order"][0]["id"])

    # ---------- change ----------
    def test_change_in_base_currency(self):
        self.open_pos_session()
        # customer pays 20 SAR (= 10.00) + 5.00 in base currency for 10.60: change 4.40
        order = self._paid_order([(10.0, 20.0), (5.0, None)], amount_return=-4.4)
        change = order.payment_ids.filtered("is_change")
        self.assertEqual(len(change), 1)
        self.assertEqual(change.foreign_currency_id, self.base, "change must be in the base currency")
        self.assertAlmostEqual(abs(change.amount_currency), abs(change.amount))

    def test_change_follows_first_payment_when_disabled(self):
        self.pos_config.gs_change_in_base_currency = False
        self.open_pos_session()
        order = self._paid_order([(10.0, 20.0), (5.0, None)], amount_return=-4.4)
        change = order.payment_ids.filtered("is_change")
        self.assertEqual(change.foreign_currency_id, self.fx, "standard Odoo behaviour is kept when disabled")

    # ---------- mixed order accounting ----------
    def test_mixed_currency_order_closes_balanced(self):
        session = self.open_pos_session()
        self._paid_order([(10.0, 20.0), (0.6, None)])
        self.close_session()
        move = session.move_ids
        self.assertTrue(move, "a closing entry is created")
        self.assertAlmostEqual(sum(move.line_ids.mapped("debit")), sum(move.line_ids.mapped("credit")))
        self.assertEqual(move.amount_residual, 0.0)

    # ---------- cash count per currency ----------
    def test_currency_cash_details_and_counts(self):
        session = self.open_pos_session()
        self._paid_order([(10.6, 21.2)])          # fully in SAR
        self._paid_order([(10.6, None)])          # fully in base currency
        details = {d["currency_id"]: d for d in session.gs_get_currency_cash_details()}
        self.assertAlmostEqual(details[self.base.id]["expected"], 10.6)
        self.assertAlmostEqual(details[self.fx.id]["expected"], 21.2)
        self.assertIn("gs_currency_details", session.get_closing_control_data())

        total = session.gs_save_currency_counts({self.base.id: 10.6, self.fx.id: 21.0})
        self.assertAlmostEqual(total, 10.6 + 21.0 / 2.0)
        fx_line = session.gs_cash_count_ids.filtered(lambda c: c.currency_id == self.fx)
        self.assertAlmostEqual(fx_line.difference, -0.2)
        session.close_session_from_ui({self.cash_pm.id: total})
        self.assertEqual(session.state, "closed")

    def test_unknown_currency_count_refused(self):
        session = self.open_pos_session()
        self._paid_order([(10.6, None)])
        usd = self.env.ref("base.EUR") if self.base.name != "EUR" else self.env.ref("base.GBP")
        with self.assertRaises(UserError):
            session.gs_save_currency_counts({usd.id: 5.0})
