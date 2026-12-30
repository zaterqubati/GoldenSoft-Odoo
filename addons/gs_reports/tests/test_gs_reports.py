from datetime import date, timedelta

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import TransactionCase, tagged

from odoo.addons.gs_reports.models.gs_report import REPORTS


@tagged("post_install", "-at_install", "gs")
class TestGsReports(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.today = fields.Date.context_today(cls.env.user)

    def _report(self, kind, **vals):
        vals.setdefault("date_from", self.today - timedelta(days=30))
        vals.setdefault("date_to", self.today)
        rep = self.env["gs.report"].create(dict(report_type=kind, **vals))
        action = rep.action_compute()
        self.assertEqual(action["res_model"], "gs.report.line")
        return rep

    def rows(self, rep):
        return rep.line_ids.filtered(lambda l: l.line_type == "row")

    def total(self, rep):
        return rep.line_ids.filtered(lambda l: l.line_type == "total")

    def test_every_report_runs_and_prints(self):
        account = self.env["account.account"].search([("company_ids", "in", self.company.id)], limit=1)
        product = self.env["product.product"].create({"name": "صنف التقارير", "is_storable": True})
        for kind in REPORTS:
            extra = {"account_id": account.id} if kind == "ledger" else {"product_id": product.id} if kind == "product_card" else {}
            rep = self._report(kind, **extra)
            self.assertTrue(self.total(rep), kind)
            self.assertTrue(self.env.ref(f"gs_reports.view_line_list_{kind}"))
            self.assertTrue(self.env.ref(f"gs_reports.menu_gs_report_{kind}"))
            html, _ = self.env["ir.actions.report"]._render_qweb_html("gs_reports.action_report_gs", rep.ids)
            self.assertIn(REPORTS[kind]["title"].encode(), html, kind)

    def test_required_filters(self):
        with self.assertRaises(UserError):
            self._report("ledger")
        with self.assertRaises(UserError):
            self._report("product_card")
        with self.assertRaises(UserError):
            self._report("sales_daily", date_from=self.today, date_to=self.today - timedelta(days=1))

    def test_ledger_running_balance(self):
        journal = self.env["account.journal"].search([("type", "=", "general"), ("company_id", "=", self.company.id)], limit=1)
        accounts = self.env["account.account"].search([("company_ids", "in", self.company.id),
                                                       ("account_type", "=", "asset_current")], limit=2)
        a, b = accounts[0], accounts[1]
        for day, amount in ((self.today - timedelta(days=40), 100.0), (self.today - timedelta(days=2), 30.0),
                            (self.today - timedelta(days=1), -10.0)):
            move = self.env["account.move"].create({"move_type": "entry", "journal_id": journal.id, "date": day, "line_ids": [
                (0, 0, {"account_id": a.id, "debit": max(amount, 0), "credit": max(-amount, 0)}),
                (0, 0, {"account_id": b.id, "debit": max(-amount, 0), "credit": max(amount, 0)})]})
            move.action_post()
        before = sum(self.env["account.move.line"].search([("account_id", "=", a.id), ("parent_state", "=", "posted"),
                                                           ("date", "<", self.today - timedelta(days=30))]).mapped("balance"))
        rep = self._report("ledger", account_id=a.id)
        opening = rep.line_ids.filtered(lambda l: l.line_type == "subtotal")
        self.assertAlmostEqual(opening.amt3, before)
        self.assertAlmostEqual(self.total(rep).amt3, self.rows(rep)[-1].amt3)
        self.assertAlmostEqual(self.rows(rep)[-1].amt3 - opening.amt3,
                               sum(self.rows(rep).mapped("amt1")) - sum(self.rows(rep).mapped("amt2")))

    def test_stock_balance_and_card(self):
        wh = self.env["stock.warehouse"].search([("company_id", "=", self.company.id)], limit=1)
        product = self.env["product.product"].create({"name": "أرز الفحص", "is_storable": True, "standard_price": 5000})
        self.env["stock.quant"].with_context(inventory_mode=True).create({
            "product_id": product.id, "location_id": wh.lot_stock_id.id, "inventory_quantity": 12}).action_apply_inventory()
        rep = self._report("stock_balance", warehouse_id=wh.id)
        row = self.rows(rep).filtered(lambda l: l.name == "أرز الفحص")
        self.assertEqual(row.qty, 12)
        self.assertEqual(row.amt1, 60000)
        card = self._report("product_card", product_id=product.id, warehouse_id=wh.id)
        self.assertEqual(sum(self.rows(card).mapped("qty_in")), 12)
        self.assertEqual(self.total(card).qty, 12)
        yesterday = self._report("stock_balance", warehouse_id=wh.id, date_to=self.today - timedelta(days=1))
        self.assertFalse(self.rows(yesterday).filtered(lambda l: l.name == "أرز الفحص"), "nothing before the count")

    def test_purchase_reports(self):
        partner = self.env["res.partner"].create({"name": "مورد التقارير"})
        product = self.env["product.product"].create({"name": "زيت الفحص", "purchase_ok": True})
        po = self.env["purchase.order"].create({"partner_id": partner.id, "order_line": [
            (0, 0, {"product_id": product.id, "product_qty": 4, "price_unit": 2500})]})
        po.button_confirm()
        rep = self._report("purchase_product")
        row = self.rows(rep).filtered(lambda l: l.name == "زيت الفحص")
        self.assertEqual((row.qty, row.amt1, row.price), (4, 10000, 2500))
        sup = self._report("purchase_supplier")
        self.assertIn("مورد التقارير", self.rows(sup).mapped("name"))

    def test_payroll_sheet(self):
        self.company.gs_payroll_setup_accounts()
        emp = self.env["hr.employee"].create({"name": "موظف التقرير"})
        emp.version_id.wage = 100000
        slip = self.env["gs.payslip"].create({"employee_id": emp.id, "date_from": self.today.replace(day=1),
                                              "date_to": self.today})
        slip.action_confirm()
        rep = self._report("payroll", date_from=self.today.replace(day=1))
        row = self.rows(rep).filtered(lambda l: l.name == "موظف التقرير")
        self.assertEqual(row.amt1, 100000)
        self.assertAlmostEqual(row.amt5, slip.net)

    def test_first_print_has_a_layout(self):
        """The first print of an administrator is a print, not the layout window."""
        self.assertTrue(self.company.external_report_layout_id)
        other = self.env["res.company"].create({"name": "فرع الفحص"})
        self.assertEqual(other.external_report_layout_id, self.env.ref("web.external_layout_standard"))
        self.company.external_report_layout_id = False
        self.env["res.company"]._gs_default_layout()
        self.assertTrue(self.company.external_report_layout_id)
        rep = self.env["gs.report"].create({"report_type": "sales_daily"})
        action = rep.action_print()
        self.assertEqual(action["type"], "ir.actions.report", "no layout window before printing")
