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
}


class GsAccountReport(models.TransientModel):
    _name = "gs.account.report"
    _description = "Golden Soft accounting report"

    report_type = fields.Selection(
        [("trial", "ميزان المراجعة"), ("pl", "الأرباح والخسائر"), ("bs", "الميزانية العمومية")],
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
    title = fields.Char(compute="_compute_title", string="العنوان")

    @api.depends("report_type", "date_from", "date_to")
    def _compute_title(self):
        for rep in self:
            if rep.report_type == "bs":
                rep.title = f"{REPORT_TITLES['bs']} في {rep.date_to}"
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

    # -------------------------------------------------------------- actions
    def action_compute(self):
        self.ensure_one()
        self.env["gs.license"]._check("عرض التقارير")
        if self.date_from > self.date_to:
            raise UserError("تاريخ البداية بعد تاريخ النهاية.")
        self.line_ids.unlink()
        builder = {"trial": self._build_trial, "pl": self._build_pl, "bs": self._build_bs}[self.report_type]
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
    currency_id = fields.Many2one(related="report_id.currency_id")
    opening = fields.Monetary(string="الرصيد الافتتاحي")
    debit = fields.Monetary(string="مدين")
    credit = fields.Monetary(string="دائن")
    closing = fields.Monetary(string="الرصيد الختامي")
    amount = fields.Monetary(string="المبلغ")

    def action_open_ledger(self):
        """Journal items of the account behind this line, for the report's dates."""
        self.ensure_one()
        if not self.account_id:
            return False
        rep = self.report_id
        domain = rep._base_domain() + [("account_id", "=", self.account_id.id), ("date", "<=", rep.date_to)]
        if rep.report_type != "bs":
            domain.append(("date", ">=", rep.date_from))
        return {
            "type": "ir.actions.act_window",
            "name": f"دفتر الأستاذ - {self.account_id.display_name}",
            "res_model": "account.move.line",
            "view_mode": "list,form",
            "domain": domain,
            "context": {"create": False, "search_default_group_by_account": 0},
        }
