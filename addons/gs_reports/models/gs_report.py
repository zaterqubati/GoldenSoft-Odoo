# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""The reports of every system, as in the desktop systems: choose the filters, show, print.

One screen of filters per report, the rows in a list (each report its own columns), and a
printout with the same columns. Data is read with the user's own rights.
"""
from collections import defaultdict
from datetime import datetime, time, timedelta

from odoo import api, fields, models
from odoo.exceptions import UserError

# kind of a column: how it is shown and whether it is summed
#   char, date, int (summed), qty (summed), money (summed), price, pct
REPORTS = {
    "ledger": {
        "title": "كشف حساب تفصيلي", "filters": ["account_id", "date_from", "date_to", "posted_only"],
        "cols": [("date", "التاريخ", "date"), ("ref", "رقم القيد", "char"), ("name", "البيان", "char"),
                 ("partner_name", "الجهة", "char"), ("amt1", "مدين", "money"), ("amt2", "دائن", "money"),
                 ("amt3", "الرصيد", "price")]},
    "aging": {
        "title": "أعمار الديون", "filters": ["account_kind", "date_to"],
        "cols": [("name", "العميل / المورد", "char"), ("amt1", "حتى 30 يوماً", "money"), ("amt2", "31 - 60", "money"),
                 ("amt3", "61 - 90", "money"), ("amt4", "أكثر من 90", "money"), ("amt5", "الإجمالي", "money")]},
    "stock_balance": {
        "title": "أرصدة الأصناف في المخازن", "filters": ["warehouse_id", "categ_id", "date_to", "hide_zero"],
        "cols": [("code", "رقم الصنف", "char"), ("name", "اسم الصنف", "char"), ("group_name", "المجموعة", "char"),
                 ("uom", "الوحدة", "char"), ("qty", "الكمية", "qty"), ("price", "متوسط التكلفة", "price"),
                 ("amt1", "القيمة", "money")]},
    "product_card": {
        "title": "حركة صنف", "filters": ["product_id", "warehouse_id", "date_from", "date_to"],
        "cols": [("date", "التاريخ", "date"), ("ref", "المستند", "char"), ("name", "الحركة", "char"),
                 ("qty_in", "وارد", "qty"), ("qty_out", "صادر", "qty"), ("qty", "الرصيد", "price")]},
    "sales_product": {
        "title": "المبيعات حسب الصنف", "filters": ["date_from", "date_to", "pos_config_id", "categ_id"],
        "cols": [("code", "رقم الصنف", "char"), ("name", "اسم الصنف", "char"), ("group_name", "المجموعة", "char"),
                 ("qty", "الكمية", "qty"), ("amt1", "المبيعات بدون ضريبة", "money"), ("amt2", "المبيعات مع الضريبة", "money"),
                 ("amt3", "التكلفة", "money"), ("amt4", "الربح", "money"), ("percent", "نسبة الربح %", "pct")]},
    "sales_daily": {
        "title": "المبيعات اليومية", "filters": ["date_from", "date_to", "pos_config_id"],
        "cols": [("date", "اليوم", "date"), ("count", "عدد الطلبات", "int"), ("amt1", "بدون ضريبة", "money"),
                 ("amt2", "الضريبة", "money"), ("amt3", "الإجمالي", "money"), ("amt4", "متوسط الطلب", "price")]},
    "sales_cashier": {
        "title": "المبيعات حسب الكاشير ونقطة البيع", "filters": ["date_from", "date_to", "pos_config_id"],
        "cols": [("name", "الكاشير", "char"), ("group_name", "نقطة البيع", "char"), ("count", "عدد الطلبات", "int"),
                 ("amt3", "الإجمالي", "money"), ("amt4", "متوسط الطلب", "price")]},
    "sales_payment": {
        "title": "المقبوضات حسب طريقة الدفع", "filters": ["date_from", "date_to", "pos_config_id"],
        "cols": [("name", "طريقة الدفع", "char"), ("count", "عدد العمليات", "int"), ("amt1", "المبلغ", "money")]},
    "purchase_product": {
        "title": "المشتريات حسب الصنف", "filters": ["date_from", "date_to", "partner_id", "categ_id"],
        "cols": [("code", "رقم الصنف", "char"), ("name", "اسم الصنف", "char"), ("qty", "الكمية المطلوبة", "qty"),
                 ("qty_in", "الكمية المستلمة", "qty"), ("price", "متوسط السعر", "price"),
                 ("amt1", "القيمة بدون ضريبة", "money")]},
    "purchase_supplier": {
        "title": "المشتريات حسب المورد", "filters": ["date_from", "date_to"],
        "cols": [("name", "المورد", "char"), ("count", "عدد الأوامر", "int"), ("amt1", "بدون ضريبة", "money"),
                 ("amt2", "الإجمالي", "money")]},
    "payroll": {
        "title": "كشف الرواتب", "filters": ["date_from", "date_to", "department_id"],
        "cols": [("code", "الرقم", "char"), ("name", "الموظف", "char"), ("group_name", "القسم", "char"),
                 ("amt1", "الأساسي", "money"), ("amt2", "البدلات والإضافي والمكافآت", "money"),
                 ("amt3", "إجمالي الاستحقاق", "money"), ("amt4", "الاستقطاعات", "money"), ("amt5", "الصافي", "money")]},
    "hr_summary": {
        "title": "ملخص شؤون الموظفين", "filters": ["date_from", "date_to", "department_id"],
        "cols": [("code", "الرقم", "char"), ("name", "الموظف", "char"), ("group_name", "القسم", "char"),
                 ("qty", "أيام الإجازات", "qty"), ("qty_in", "ساعات الأذونات", "qty"), ("count", "المخالفات", "int"),
                 ("amt1", "الجزاءات", "money"), ("amt2", "العهد لديه", "money")]},
}
ALL_FILTERS = ["account_id", "account_kind", "warehouse_id", "categ_id", "product_id", "pos_config_id",
               "partner_id", "department_id", "date_from", "date_to", "posted_only", "hide_zero"]
SUMMED = ("int", "qty", "money")


class GsReport(models.TransientModel):
    _name = "gs.report"
    _description = "GOLDEN ERP report"

    report_type = fields.Selection([(k, v["title"]) for k, v in REPORTS.items()], string="التقرير",
                                   required=True, default="sales_daily")
    company_id = fields.Many2one("res.company", string="الشركة", required=True, default=lambda s: s.env.company)
    currency_id = fields.Many2one(related="company_id.currency_id")
    date_from = fields.Date("من تاريخ", required=True, default=lambda s: fields.Date.context_today(s).replace(day=1))
    date_to = fields.Date("إلى تاريخ", required=True, default=fields.Date.context_today)
    account_id = fields.Many2one("account.account", "الحساب")
    account_kind = fields.Selection([("receivable", "العملاء"), ("payable", "الموردون")], "الحسابات", default="receivable")
    warehouse_id = fields.Many2one("stock.warehouse", "المخزن")
    categ_id = fields.Many2one("product.category", "مجموعة الأصناف")
    product_id = fields.Many2one("product.product", "الصنف")
    pos_config_id = fields.Many2one("pos.config", "نقطة البيع")
    partner_id = fields.Many2one("res.partner", "المورد")
    department_id = fields.Many2one("hr.department", "القسم")
    posted_only = fields.Boolean("القيود المرحّلة فقط", default=True)
    hide_zero = fields.Boolean("إخفاء الأصناف الصفرية", default=True)
    line_ids = fields.One2many("gs.report.line", "report_id", "الأسطر")
    title = fields.Char("العنوان", compute="_compute_title")
    show_filter = fields.Char(compute="_compute_show_filter")

    @api.depends("report_type", "date_from", "date_to", "account_id", "product_id", "warehouse_id")
    def _compute_title(self):
        for r in self:
            spec = REPORTS[r.report_type]
            title = spec["title"]
            if r.report_type == "ledger" and r.account_id:
                title += f" {r.account_id.display_name}"
            if r.report_type == "product_card" and r.product_id:
                title += f" {r.product_id.display_name}"
            if r.warehouse_id and "warehouse_id" in spec["filters"]:
                title += f" - {r.warehouse_id.name}"
            if "date_from" in spec["filters"]:
                title += f" من {r.date_from} إلى {r.date_to}"
            else:
                title += f" في {r.date_to}"
            r.title = title

    @api.depends("report_type")
    def _compute_show_filter(self):
        for r in self:
            r.show_filter = "," + ",".join(REPORTS[r.report_type]["filters"]) + ","

    def gs_columns(self):
        return REPORTS[self.report_type]["cols"]

    # ------------------------------------------------------------ helpers
    def _dt_range(self):
        start = datetime.combine(self.date_from, time.min)
        end = datetime.combine(self.date_to + timedelta(days=1), time.min)
        return fields.Datetime.to_string(start), fields.Datetime.to_string(end)

    def _row(self, seq, **vals):
        vals.setdefault("line_type", "row")
        return {"report_id": self.id, "sequence": seq, **vals}

    def _total(self, rows, seq, name="الإجمالي", keep=()):
        spec = self.gs_columns()
        tot = {"name": name}
        for field, _label, kind in spec:
            if kind in SUMMED:
                tot[field] = sum(r.get(field) or 0 for r in rows if r.get("line_type") == "row")
        for field in keep:
            tot[field] = rows[-1].get(field) if rows else 0
        return self._row(seq, line_type="total", **tot)

    def _locations(self):
        Loc = self.env["stock.location"]
        if self.warehouse_id:
            return Loc.search([("id", "child_of", self.warehouse_id.view_location_id.id), ("usage", "=", "internal")])
        return Loc.search([("usage", "=", "internal"), ("company_id", "in", (self.company_id.id, False))])

    def _pos_orders_domain(self):
        start, end = self._dt_range()
        dom = [("company_id", "=", self.company_id.id), ("state", "in", ("paid", "done")),
               ("date_order", ">=", start), ("date_order", "<", end)]
        if self.pos_config_id:
            dom.append(("config_id", "=", self.pos_config_id.id))
        return dom

    # ------------------------------------------------------------ accounts
    def _build_ledger(self):
        if not self.account_id:
            raise UserError("اختر الحساب.")
        ML = self.env["account.move.line"]
        dom = [("company_id", "=", self.company_id.id), ("account_id", "=", self.account_id.id),
               ("parent_state", "=", "posted") if self.posted_only else ("parent_state", "in", ("draft", "posted"))]
        opening = sum(ML.search(dom + [("date", "<", self.date_from)]).mapped("balance"))
        rows = [self._row(1, line_type="subtotal", name="الرصيد الافتتاحي", amt3=opening,
                          amt1=opening if opening > 0 else 0, amt2=-opening if opening < 0 else 0)]
        running, seq = opening, 1
        for ml in ML.search(dom + [("date", ">=", self.date_from), ("date", "<=", self.date_to)],
                            order="date, move_name, id"):
            running += ml.balance
            seq += 1
            rows.append(self._row(seq, date=ml.date, ref=ml.move_name, name=ml.name or ml.ref or "",
                                  partner_name=ml.partner_id.name or "", amt1=ml.debit, amt2=ml.credit,
                                  amt3=running, res_model="account.move", res_id=ml.move_id.id))
        tot = self._total(rows, seq + 1, "الإجمالي والرصيد الختامي")
        tot["amt3"] = running
        return rows + [tot]

    def _build_aging(self):
        kind = "asset_receivable" if self.account_kind == "receivable" else "liability_payable"
        sign = 1 if kind == "asset_receivable" else -1
        lines = self.env["account.move.line"].search([
            ("company_id", "=", self.company_id.id), ("parent_state", "=", "posted"),
            ("account_id.account_type", "=", kind), ("reconciled", "=", False), ("date", "<=", self.date_to)])
        by = defaultdict(lambda: [0.0] * 4)
        for ml in lines:
            amount = sign * ml.amount_residual
            if self.currency_id.is_zero(amount):
                continue
            days = (self.date_to - (ml.date_maturity or ml.date)).days
            idx = 0 if days <= 30 else 1 if days <= 60 else 2 if days <= 90 else 3
            by[ml.partner_id.commercial_partner_id][idx] += amount
        rows, seq = [], 0
        for partner, b in sorted(by.items(), key=lambda kv: -sum(kv[1])):
            seq += 1
            rows.append(self._row(seq, name=partner.name or "بدون جهة", amt1=b[0], amt2=b[1], amt3=b[2], amt4=b[3],
                                  amt5=sum(b), res_model="res.partner" if partner else False, res_id=partner.id or 0))
        return rows + [self._total(rows, seq + 1)]

    # ------------------------------------------------------------ stock
    def _stock_moves_domain(self, locs, upto=True):
        dom = [("state", "=", "done"), ("company_id", "=", self.company_id.id),
               "|", ("location_id", "in", locs.ids), ("location_dest_id", "in", locs.ids)]
        if upto:
            dom.append(("date", "<", fields.Datetime.to_string(datetime.combine(self.date_to + timedelta(days=1), time.min))))
        return dom

    def _build_stock_balance(self):
        locs = self._locations()
        dom = self._stock_moves_domain(locs)
        if self.categ_id:
            dom.append(("product_id.categ_id", "child_of", self.categ_id.id))
        qty = defaultdict(float)
        Move = self.env["stock.move"]
        for loc_field, sign in (("location_dest_id", 1), ("location_id", -1)):
            other = "location_id" if loc_field == "location_dest_id" else "location_dest_id"
            for product, q in Move._read_group(dom + [(loc_field, "in", locs.ids), (other, "not in", locs.ids)],
                                               ["product_id"], ["quantity_product_uom:sum"]):
                qty[product] += sign * q
        rows, seq = [], 0
        for product in sorted(qty, key=lambda p: (p.categ_id.complete_name or "", p.default_code or "", p.name)):
            q = qty[product]
            if self.hide_zero and abs(q) < 1e-6:
                continue
            seq += 1
            cost = product.with_company(self.company_id).standard_price
            rows.append(self._row(seq, code=product.default_code or "", name=product.name,
                                  group_name=product.categ_id.name or "", uom=product.uom_id.name, qty=q,
                                  price=cost, amt1=q * cost, res_model="product.product", res_id=product.id))
        return rows + [self._total(rows, seq + 1)]

    def _build_product_card(self):
        if not self.product_id:
            raise UserError("اختر الصنف.")
        locs = self._locations()
        Move = self.env["stock.move"]
        base = self._stock_moves_domain(locs, upto=False) + [("product_id", "=", self.product_id.id)]
        start = fields.Datetime.to_string(datetime.combine(self.date_from, time.min))
        end = fields.Datetime.to_string(datetime.combine(self.date_to + timedelta(days=1), time.min))

        def signed(m):
            inside_to, inside_from = m.location_dest_id in locs, m.location_id in locs
            if inside_to and not inside_from:
                return m.quantity_product_uom
            if inside_from and not inside_to:
                return -m.quantity_product_uom
            return 0.0

        opening = sum(signed(m) for m in Move.search(base + [("date", "<", start)]))
        rows = [self._row(1, line_type="subtotal", name="الرصيد الافتتاحي", qty=opening)]
        running, seq = opening, 1
        for m in Move.search(base + [("date", ">=", start), ("date", "<", end)], order="date, id"):
            q = signed(m)
            if not q:
                continue
            running += q
            seq += 1
            rows.append(self._row(seq, date=fields.Datetime.context_timestamp(self, m.date).date(),
                                  ref=m.reference or m.origin or "",
                                  name=f"{m.location_id.display_name} ← {m.location_dest_id.display_name}",
                                  qty_in=q if q > 0 else 0, qty_out=-q if q < 0 else 0, qty=running,
                                  res_model="stock.move", res_id=m.id))
        tot = self._total(rows, seq + 1, "الإجمالي والرصيد الختامي")
        tot["qty"] = running
        return rows + [tot]

    # ------------------------------------------------------------ sales
    def _build_sales_product(self):
        dom = [("order_id." + d[0], d[1], d[2]) for d in self._pos_orders_domain()]
        if self.categ_id:
            dom.append(("product_id.categ_id", "child_of", self.categ_id.id))
        groups = self.env["pos.order.line"]._read_group(
            dom, ["product_id"], ["qty:sum", "price_subtotal:sum", "price_subtotal_incl:sum", "total_cost:sum"])
        rows, seq = [], 0
        for product, q, sub, incl, cost in sorted(groups, key=lambda g: -g[3]):
            seq += 1
            profit = sub - cost
            rows.append(self._row(seq, code=product.default_code or "", name=product.name,
                                  group_name=product.categ_id.name or "", qty=q, amt1=sub, amt2=incl, amt3=cost,
                                  amt4=profit, percent=round(100 * profit / sub, 1) if sub else 0.0,
                                  res_model="product.product", res_id=product.id))
        tot = self._total(rows, seq + 1)
        tot["percent"] = round(100 * tot["amt4"] / tot["amt1"], 1) if tot.get("amt1") else 0.0
        return rows + [tot]

    def _build_sales_daily(self):
        orders = self.env["pos.order"].search(self._pos_orders_domain(), order="date_order")
        by = defaultdict(lambda: [0, 0.0, 0.0, 0.0])
        for o in orders:
            day = fields.Datetime.context_timestamp(self, o.date_order).date()
            b = by[day]
            b[0] += 1
            b[1] += o.amount_total - o.amount_tax
            b[2] += o.amount_tax
            b[3] += o.amount_total
        rows, seq = [], 0
        for day in sorted(by):
            n, sub, tax, total = by[day]
            seq += 1
            rows.append(self._row(seq, date=day, count=n, amt1=sub, amt2=tax, amt3=total, amt4=total / n if n else 0))
        tot = self._total(rows, seq + 1)
        tot["amt4"] = tot["amt3"] / tot["count"] if tot.get("count") else 0.0
        return rows + [tot]

    def _build_sales_cashier(self):
        orders = self.env["pos.order"].search(self._pos_orders_domain())
        by = defaultdict(lambda: [0, 0.0])
        for o in orders:
            who = o.employee_id.name if "employee_id" in o._fields and o.employee_id else o.user_id.name
            by[(who or "", o.config_id.name or "")][0] += 1
            by[(who or "", o.config_id.name or "")][1] += o.amount_total
        rows, seq = [], 0
        for (who, config), (n, total) in sorted(by.items(), key=lambda kv: -kv[1][1]):
            seq += 1
            rows.append(self._row(seq, name=who, group_name=config, count=n, amt3=total, amt4=total / n if n else 0))
        tot = self._total(rows, seq + 1)
        tot["amt4"] = tot["amt3"] / tot["count"] if tot.get("count") else 0.0
        return rows + [tot]

    def _build_sales_payment(self):
        dom = [("pos_order_id." + d[0], d[1], d[2]) for d in self._pos_orders_domain()]
        groups = self.env["pos.payment"]._read_group(dom, ["payment_method_id"], ["__count", "amount:sum"])
        rows, seq = [], 0
        for method, n, amount in sorted(groups, key=lambda g: -g[2]):
            seq += 1
            rows.append(self._row(seq, name=method.name, count=n, amt1=amount))
        return rows + [self._total(rows, seq + 1)]

    # ------------------------------------------------------------ purchases
    def _po_domain(self, prefix=""):
        start, end = self._dt_range()
        dom = [(prefix + "company_id", "=", self.company_id.id), (prefix + "state", "in", ("purchase", "done")),
               (prefix + "date_order", ">=", start), (prefix + "date_order", "<", end)]
        if self.partner_id and prefix:
            dom.append((prefix + "partner_id", "child_of", self.partner_id.commercial_partner_id.id))
        return dom

    def _build_purchase_product(self):
        dom = self._po_domain("order_id.") + [("display_type", "=", False)]
        if self.categ_id:
            dom.append(("product_id.categ_id", "child_of", self.categ_id.id))
        groups = self.env["purchase.order.line"]._read_group(
            dom, ["product_id"], ["product_qty:sum", "qty_received:sum", "price_subtotal:sum"])
        rows, seq = [], 0
        for product, q, received, sub in sorted(groups, key=lambda g: -g[3]):
            seq += 1
            rows.append(self._row(seq, code=product.default_code or "", name=product.name, qty=q, qty_in=received,
                                  price=sub / q if q else 0, amt1=sub, res_model="product.product", res_id=product.id))
        return rows + [self._total(rows, seq + 1)]

    def _build_purchase_supplier(self):
        groups = self.env["purchase.order"]._read_group(
            self._po_domain(), ["partner_id"], ["__count", "amount_untaxed:sum", "amount_total:sum"])
        rows, seq = [], 0
        for partner, n, untaxed, total in sorted(groups, key=lambda g: -g[3]):
            seq += 1
            rows.append(self._row(seq, name=partner.name, count=n, amt1=untaxed, amt2=total,
                                  res_model="res.partner", res_id=partner.id))
        return rows + [self._total(rows, seq + 1)]

    # ------------------------------------------------------------ HR
    def _employees(self):
        dom = [("company_id", "=", self.company_id.id)]
        if self.department_id:
            dom.append(("department_id", "child_of", self.department_id.id))
        return self.env["hr.employee"].search(dom, order="name")

    def _build_payroll(self):
        dom = [("company_id", "=", self.company_id.id), ("state", "in", ("confirmed", "posted")),
               ("date_from", ">=", self.date_from), ("date_to", "<=", self.date_to)]
        if self.department_id:
            dom.append(("employee_id.department_id", "child_of", self.department_id.id))
        rows, seq = [], 0
        for slip in self.env["gs.payslip"].search(dom, order="date_from, employee_id"):
            seq += 1
            emp = slip.employee_id
            rows.append(self._row(seq, code=getattr(emp, "gs_code", "") or "", name=emp.name,
                                  group_name=emp.department_id.name or "", amt1=slip.basic,
                                  amt2=slip.allowances + slip.overtime_amount + slip.bonus, amt3=slip.gross,
                                  amt4=slip.total_deductions, amt5=slip.net, res_model="gs.payslip", res_id=slip.id))
        return rows + [self._total(rows, seq + 1)]

    def _build_hr_summary(self):
        start, end = self._dt_range()
        rows, seq = [], 0
        Leave = self.env["hr.leave"]
        Perm = self.env.get("gs.hr.permission")
        Vio = self.env.get("gs.hr.violation")
        for emp in self._employees():
            leaves = Leave.search([("employee_id", "=", emp.id), ("state", "=", "validate"),
                                   ("date_from", "<", end), ("date_to", ">=", start)])
            hours = sum(Perm.search([("employee_id", "=", emp.id), ("state", "=", "approved"),
                                     ("date", ">=", self.date_from), ("date", "<=", self.date_to)]).mapped("hours")) \
                if Perm is not None else 0.0
            vio = Vio.search([("employee_id", "=", emp.id), ("state", "in", ("approved", "applied")),
                              ("date", ">=", self.date_from), ("date", "<=", self.date_to)]) if Vio is not None else []
            custody = sum(emp.gs_custody_ids.filtered(lambda c: c.state == "held").mapped("value")) \
                if "gs_custody_ids" in emp._fields else 0.0
            days = sum(leaves.mapped("number_of_days"))
            if not (days or hours or vio or custody):
                continue
            seq += 1
            rows.append(self._row(seq, code=getattr(emp, "gs_code", "") or "", name=emp.name,
                                  group_name=emp.department_id.name or "", qty=days, qty_in=hours, count=len(vio),
                                  amt1=sum(vio.mapped("amount")) if vio else 0.0, amt2=custody,
                                  res_model="hr.employee", res_id=emp.id))
        return rows + [self._total(rows, seq + 1)]

    # ------------------------------------------------------------ actions
    def action_compute(self):
        self.ensure_one()
        self.env["gs.license"]._check("عرض التقارير")
        if "date_from" in REPORTS[self.report_type]["filters"] and self.date_from > self.date_to:
            raise UserError("تاريخ البداية بعد تاريخ النهاية.")
        self.line_ids.unlink()
        rows = getattr(self, f"_build_{self.report_type}")()
        self.env["gs.report.line"].create(rows)
        view = self.env.ref(f"gs_reports.view_line_list_{self.report_type}")
        return {
            "type": "ir.actions.act_window",
            "name": self.title,
            "res_model": "gs.report.line",
            "view_mode": "list",
            "views": [(view.id, "list")],
            "domain": [("report_id", "=", self.id)],
            "context": {"create": False, "delete": False, "edit": False, "gs_report_id": self.id},
            "target": "current",
        }

    def action_print(self):
        self.ensure_one()
        if not self.line_ids:
            self.action_compute()
        return self.env.ref("gs_reports.action_report_gs").report_action(self)


class GsReportLine(models.TransientModel):
    _name = "gs.report.line"
    _description = "GOLDEN ERP report line"
    _order = "sequence, id"

    report_id = fields.Many2one("gs.report", required=True, ondelete="cascade", index=True)
    sequence = fields.Integer()
    line_type = fields.Selection([("row", "سطر"), ("subtotal", "رصيد"), ("total", "إجمالي")], default="row")
    currency_id = fields.Many2one(related="report_id.currency_id")
    date = fields.Date("التاريخ")
    code = fields.Char("الرقم")
    ref = fields.Char("المستند")
    name = fields.Char("البيان")
    group_name = fields.Char("المجموعة")
    partner_name = fields.Char("الجهة")
    uom = fields.Char("الوحدة")
    count = fields.Integer("العدد")
    qty_in = fields.Float("وارد", digits="Product Unit")
    qty_out = fields.Float("صادر", digits="Product Unit")
    qty = fields.Float("الكمية", digits="Product Unit")
    price = fields.Float("السعر", digits="Product Price")
    percent = fields.Float("النسبة %", digits=(16, 1))
    amt1 = fields.Monetary("المبلغ 1")
    amt2 = fields.Monetary("المبلغ 2")
    amt3 = fields.Monetary("المبلغ 3")
    amt4 = fields.Monetary("المبلغ 4")
    amt5 = fields.Monetary("المبلغ 5")
    res_model = fields.Char()
    res_id = fields.Integer()

    def action_open(self):
        """The document behind the row."""
        self.ensure_one()
        if not (self.res_model and self.res_id):
            return False
        return {"type": "ir.actions.act_window", "res_model": self.res_model, "res_id": self.res_id,
                "view_mode": "form", "views": [(False, "form")], "target": "current"}

    def action_gs_print(self):
        report = self.env["gs.report"].browse(self.env.context.get("gs_report_id") or self[:1].report_id.id)
        return report.action_print()
