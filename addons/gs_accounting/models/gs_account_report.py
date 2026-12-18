# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import api, fields, models
from odoo.exceptions import UserError

INCOME = ("income", "income_other")
DIRECT_COST = ("expense_direct_cost",)
EXPENSE = ("expense", "expense_other", "expense_depreciation")
PL_TYPES = INCOME + DIRECT_COST + EXPENSE
ASSET = ("asset_receivable", "asset_cash", "asset_current", "asset_non_current",
         "asset_prepayments", "asset_fixed")
LIABILITY = ("liability_payable", "liability_credit_card", "liability_current", "liability_non_current")
EQUITY = ("equity", "equity_unaffected", "equity_retained")

REPORT_TITLES = {
    "trial": "ميزان المراجعة",
    "pl": "قائمة الأرباح والخسائر",
    "bs": "الميزانية العمومية",
    "partner": "كشف حساب",
    "cash": "أرصدة الصناديق والبنوك",
}
RECEIVABLE = ("asset_receivable",)
PAYABLE = ("liability_payable",)


class GsAccountReport(models.TransientModel):
    _name = "gs.account.report"
    _description = "Golden Soft accounting report"

    report_type = fields.Selection(
        [("trial", "ميزان المراجعة"), ("pl", "الأرباح والخسائر"), ("bs", "الميزانية العمومية"),
         ("partner", "كشف حساب"), ("cash", "أرصدة الصناديق والبنوك")],
        string="التقرير", required=True, default="trial")
    company_id = fields.Many2one("res.company", string="الشركة", required=True,
                                 default=lambda self: self.env.company)
    currency_id = fields.Many2one(related="company_id.currency_id", string="العملة")
    date_from = fields.Date(string="من تاريخ", required=True,
                            default=lambda self: fields.Date.context_today(self).replace(day=1))
    date_to = fields.Date(string="إلى تاريخ", required=True, default=fields.Date.context_today)
    posted_only = fields.Boolean(string="القيود المرحّلة فقط", default=True)
    hide_zero = fields.Boolean(string="إخفاء الحسابات الصفرية", default=True)
    line_ids = fields.One2many("gs.account.report.line", "report_id", string="الأسطر")
    partner_id = fields.Many2one("res.partner", string="العميل / المورد")
    account_kind = fields.Selection([("receivable", "عملاء (مدينون)"), ("payable", "موردون (دائنون)"),
                                     ("both", "الاثنان")], string="الحسابات", default="both")
    statement_currency_id = fields.Many2one("res.currency", string="عملة الكشف",
                                            default=lambda self: self.env.company.currency_id)
    convert_all = fields.Boolean(string="تحويل كل العملات إلى العملة الأساسية", default=True,
                                 help="في كشف العملة الأساسية: اجمع الحركات بكل العملات بعد تحويلها. "
                                      "عند إلغائه تظهر حركات العملة الأساسية فقط.")
    display_currency_id = fields.Many2one("res.currency", compute="_compute_display_currency")

    @api.depends("report_type", "statement_currency_id", "company_id")
    def _compute_display_currency(self):
        for rep in self:
            rep.display_currency_id = (rep.statement_currency_id if rep.report_type == "partner"
                                       and rep.statement_currency_id else rep.company_id.currency_id)
    title = fields.Char(compute="_compute_title", string="العنوان")

    @api.depends("report_type", "date_from", "date_to")
    def _compute_title(self):
        for rep in self:
            if rep.report_type in ("bs", "cash"):
                rep.title = f"{REPORT_TITLES[rep.report_type]} في {rep.date_to}"
            elif rep.report_type == "partner":
                rep.title = (f"{REPORT_TITLES['partner']} {rep.partner_id.name or ''} "
                             f"({rep.statement_currency_id.name or ''}) من {rep.date_from} إلى {rep.date_to}")
            else:
                rep.title = f"{REPORT_TITLES.get(rep.report_type, '')} من {rep.date_from} إلى {rep.date_to}"

    # ------------------------------------------------------------------ data
    def _base_domain(self):
        domain = [("company_id", "=", self.company_id.id), ("display_type", "not in", ("line_section", "line_note"))]
        domain.append(("parent_state", "=", "posted") if self.posted_only
                      else ("parent_state", "in", ("draft", "posted")))
        return domain

    def _sums(self, extra_domain):
        """{account: (debit, credit, balance)} for the move lines matching the domain."""
        groups = self.env["account.move.line"]._read_group(
            self._base_domain() + extra_domain, ["account_id"], ["debit:sum", "credit:sum", "balance:sum"])
        return {acc: (debit, credit, balance) for acc, debit, credit, balance in groups if acc}

    def _fiscal_year_start(self):
        return self.company_id.compute_fiscalyear_dates(self.date_from)["date_from"]

    # ------------------------------------------------------------- builders
    def _line(self, seq, **vals):
        vals.setdefault("line_type", "account")
        return {"report_id": self.id, "sequence": seq, **vals}

    def _account_vals(self, acc):
        return {"account_id": acc.id, "code": acc.code, "name": acc.name}

    def _build_trial(self):
        cur = self.currency_id
        period = self._sums([("date", ">=", self.date_from), ("date", "<=", self.date_to)])
        before = self._sums([("date", "<", self.date_from)])
        fy_start = self._fiscal_year_start()
        before_fy = self._sums([("date", ">=", fy_start), ("date", "<", self.date_from)])
        accounts = set(period) | set(before) | set(before_fy)
        rows, seq = [], 0
        totals = [0.0] * 4
        for acc in sorted(accounts, key=lambda a: a.code or ""):
            # balance sheet accounts carry their history, P&L accounts restart each fiscal year
            opening = (before.get(acc, (0, 0, 0))[2] if acc.include_initial_balance
                       else before_fy.get(acc, (0, 0, 0))[2])
            debit, credit, _bal = period.get(acc, (0.0, 0.0, 0.0))
            closing = opening + debit - credit
            if self.hide_zero and all(cur.is_zero(x) for x in (opening, debit, credit, closing)):
                continue
            seq += 1
            rows.append(self._line(seq, **self._account_vals(acc), opening=opening,
                                   debit=debit, credit=credit, closing=closing))
            for i, v in enumerate((opening, debit, credit, closing)):
                totals[i] += v
        rows.append(self._line(seq + 1, line_type="total", name="الإجمالي", opening=totals[0],
                               debit=totals[1], credit=totals[2], closing=totals[3]))
        return rows

    def _section(self, rows, seq, title, sums, types, sign):
        """Adds a header, one line per account of the given types and a section total."""
        seq += 1
        rows.append(self._line(seq, line_type="section", name=title))
        total = 0.0
        for acc in sorted((a for a in sums if a.account_type in types), key=lambda a: a.code or ""):
            amount = sign * sums[acc][2]
            if self.hide_zero and self.currency_id.is_zero(amount):
                continue
            seq += 1
            rows.append(self._line(seq, **self._account_vals(acc), amount=amount))
            total += amount
        seq += 1
        rows.append(self._line(seq, line_type="subtotal", name=f"إجمالي {title}", amount=total))
        return seq, total

    def _build_pl(self):
        sums = self._sums([("date", ">=", self.date_from), ("date", "<=", self.date_to)])
        rows = []
        seq, income = self._section(rows, 0, "الإيرادات", sums, INCOME, -1)
        seq, cost = self._section(rows, seq, "تكلفة المبيعات", sums, DIRECT_COST, 1)
        rows.append(self._line(seq + 1, line_type="total", name="مجمل الربح", amount=income - cost))
        seq, expenses = self._section(rows, seq + 1, "المصروفات", sums, EXPENSE, 1)
        rows.append(self._line(seq + 1, line_type="total", name="صافي الربح (الخسارة)",
                               amount=income - cost - expenses))
        return rows

    def _build_bs(self):
        sums = self._sums([("date", "<=", self.date_to)])
        rows = []
        seq, assets = self._section(rows, 0, "الأصول", sums, ASSET, 1)
        rows.append(self._line(seq + 1, line_type="total", name="مجموع الأصول", amount=assets))
        seq, liabilities = self._section(rows, seq + 1, "الالتزامات", sums, LIABILITY, -1)
        seq, equity = self._section(rows, seq, "حقوق الملكية", sums, EQUITY, -1)
        # profit not yet closed into equity: every P&L account up to the date
        earnings = -sum(v[2] for a, v in sums.items() if a.account_type in PL_TYPES)
        rows.append(self._line(seq + 1, line_type="account", name="أرباح (خسائر) غير موزعة", amount=earnings))
        rows.append(self._line(seq + 2, line_type="total", name="مجموع الالتزامات وحقوق الملكية",
                               amount=liabilities + equity + earnings))
        return rows

    def _build_partner(self):
        if not self.partner_id:
            raise UserError("اختر العميل أو المورد.")
        company_cur = self.company_id.currency_id
        cur = self.statement_currency_id or company_cur
        types = {"receivable": RECEIVABLE, "payable": PAYABLE}.get(self.account_kind, RECEIVABLE + PAYABLE)
        partner = self.partner_id.commercial_partner_id
        domain = self._base_domain() + [("partner_id", "child_of", partner.id),
                                        ("account_id.account_type", "in", types)]
        foreign = cur != company_cur
        if foreign or not self.convert_all:
            domain.append(("currency_id", "=", cur.id))

        def amount(line):
            return line.amount_currency if foreign else line.balance

        MoveLine = self.env["account.move.line"]
        before = MoveLine.search(domain + [("date", "<", self.date_from)])
        opening = sum(amount(l) for l in before)
        rows = [self._line(1, line_type="subtotal", name="الرصيد الافتتاحي", closing=opening,
                           debit=opening if opening > 0 else 0.0, credit=-opening if opening < 0 else 0.0)]
        running, tot_d, tot_c, seq = opening, 0.0, 0.0, 1
        for ml in MoveLine.search(domain + [("date", ">=", self.date_from), ("date", "<=", self.date_to)],
                                  order="date asc, move_name asc, id asc"):
            value = amount(ml)
            debit, credit = (value, 0.0) if value > 0 else (0.0, -value)
            running += value
            tot_d += debit
            tot_c += credit
            seq += 1
            label = ml.name or ml.ref or ml.move_id.ref or ""
            rows.append(self._line(seq, account_id=ml.account_id.id, date=ml.date, code=ml.move_name,
                                   name=label, debit=debit, credit=credit, closing=running,
                                   move_line_id=ml.id))
        rows.append(self._line(seq + 1, line_type="total", name="الإجمالي والرصيد الختامي",
                               debit=tot_d, credit=tot_c, closing=running))
        return rows

    def _build_cash(self):
        company_cur = self.company_id.currency_id
        groups = self.env["account.move.line"]._read_group(
            self._base_domain() + [("date", "<=", self.date_to), ("account_id.account_type", "=", "asset_cash")],
            ["account_id", "currency_id"], ["amount_currency:sum", "balance:sum"])
        rows, seq, total = [], 0, 0.0
        by_account = {}
        for acc, cur, amount_cur, balance in groups:
            by_account.setdefault(acc, []).append((cur or company_cur, amount_cur, balance))
        per_currency = {}
        for acc in sorted(by_account, key=lambda a: a.code or ""):
            entries = [e for e in by_account[acc] if not (self.hide_zero and e[0].is_zero(e[1]) and company_cur.is_zero(e[2]))]
            if not entries:
                continue
            seq += 1
            rows.append(self._line(seq, line_type="section", **self._account_vals(acc)))
            for cur, amount_cur, balance in sorted(entries, key=lambda e: e[0] != company_cur):
                seq += 1
                rows.append(self._line(seq, account_id=acc.id, name=cur.name, line_currency_id=cur.id,
                                       amount_currency=amount_cur, amount=balance))
                total += balance
                per_currency[cur] = per_currency.get(cur, 0.0) + amount_cur
        seq += 1
        rows.append(self._line(seq, line_type="section", name="المجموع حسب العملة"))
        for cur, amount_cur in sorted(per_currency.items(), key=lambda kv: kv[0] != company_cur):
            seq += 1
            rows.append(self._line(seq, line_type="subtotal", name=cur.name, line_currency_id=cur.id,
                                   amount_currency=amount_cur))
        rows.append(self._line(seq + 1, line_type="total", name="الإجمالي بالعملة الأساسية", amount=total))
        return rows

    # -------------------------------------------------------------- actions
    def action_compute(self):
        self.ensure_one()
        self.env["gs.license"]._check("عرض التقارير")
        if self.date_from > self.date_to:
            raise UserError("تاريخ البداية بعد تاريخ النهاية.")
        self.line_ids.unlink()
        builder = {"trial": self._build_trial, "pl": self._build_pl, "bs": self._build_bs,
                   "partner": self._build_partner, "cash": self._build_cash}[self.report_type]
        self.env["gs.account.report.line"].create(builder())
        view = self.env.ref(f"gs_accounting.view_gs_report_line_list_{self.report_type}")
        return {
            "type": "ir.actions.act_window",
            "name": self.title,
            "res_model": "gs.account.report.line",
            "view_mode": "list",
            "views": [(view.id, "list")],
            "domain": [("report_id", "=", self.id)],
            "context": {"create": False, "delete": False},
            "target": "current",
        }

    def action_print(self):
        self.ensure_one()
        if not self.line_ids:
            self.action_compute()
        return self.env.ref("gs_accounting.action_report_gs_account").report_action(self)


class GsAccountReportLine(models.TransientModel):
    _name = "gs.account.report.line"
    _description = "Golden Soft accounting report line"
    _order = "sequence, id"

    report_id = fields.Many2one("gs.account.report", required=True, ondelete="cascade")
    sequence = fields.Integer()
    line_type = fields.Selection([("account", "حساب"), ("section", "قسم"), ("subtotal", "إجمالي فرعي"),
                                  ("total", "إجمالي")], default="account")
    account_id = fields.Many2one("account.account", string="الحساب")
    code = fields.Char(string="الرمز")
    name = fields.Char(string="البيان")
    currency_id = fields.Many2one(related="report_id.display_currency_id")
    date = fields.Date(string="التاريخ")
    move_line_id = fields.Many2one("account.move.line", string="الحركة")
    line_currency_id = fields.Many2one("res.currency", string="العملة")
    amount_currency = fields.Monetary(string="المبلغ بالعملة", currency_field="line_currency_id")
    opening = fields.Monetary(string="الرصيد الافتتاحي")
    debit = fields.Monetary(string="مدين")
    credit = fields.Monetary(string="دائن")
    closing = fields.Monetary(string="الرصيد الختامي")
    amount = fields.Monetary(string="المبلغ")

    def action_open_ledger(self):
        """Journal items of the account behind this line, for the report's dates."""
        self.ensure_one()
        if self.move_line_id:
            return {"type": "ir.actions.act_window", "res_model": "account.move",
                    "res_id": self.move_line_id.move_id.id, "view_mode": "form", "views": [(False, "form")]}
        if not self.account_id:
            return False
        rep = self.report_id
        domain = rep._base_domain() + [("account_id", "=", self.account_id.id), ("date", "<=", rep.date_to)]
        if rep.report_type not in ("bs", "cash"):
            domain.append(("date", ">=", rep.date_from))
        if rep.report_type == "cash" and self.line_currency_id:
            domain.append(("currency_id", "=", self.line_currency_id.id))
        return {
            "type": "ir.actions.act_window",
            "name": f"دفتر الأستاذ - {self.account_id.display_name}",
            "res_model": "account.move.line",
            "view_mode": "list,form",
            "domain": domain,
            "context": {"create": False, "search_default_group_by_account": 0},
        }
