# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
from datetime import datetime, time

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import UserError

MONTHS_AR = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس",
             "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


def _month_start(d):
    return d.replace(day=1)


class GsPayslipRun(models.Model):
    _name = "gs.payslip.run"
    _description = "Payroll run"
    _order = "date_from desc, id desc"

    name = fields.Char("كشف الرواتب", required=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda s: s.env.company)
    currency_id = fields.Many2one(related="company_id.currency_id")
    date_from = fields.Date("من", required=True, default=lambda s: _month_start(fields.Date.context_today(s)))
    date_to = fields.Date("إلى", required=True,
                          default=lambda s: _month_start(fields.Date.context_today(s)) + relativedelta(months=1, days=-1))
    slip_ids = fields.One2many("gs.payslip", "run_id", string="القسائم")
    state = fields.Selection([("draft", "مسودة"), ("confirmed", "معتمد"), ("posted", "مرحّل"), ("paid", "مصروف")],
                             default="draft", string="الحالة")
    total_gross = fields.Monetary("إجمالي الاستحقاق", compute="_compute_totals")
    total_net = fields.Monetary("صافي الرواتب", compute="_compute_totals")
    total_tax = fields.Monetary("الضريبة", compute="_compute_totals")
    total_si = fields.Monetary("التأمينات (الموظف + المنشأة)", compute="_compute_totals")
    payment_journal_id = fields.Many2one("account.journal", "الصرف من", domain=[("type", "in", ("cash", "bank"))])
    payment_move_id = fields.Many2one("account.move", "قيد الصرف", readonly=True, copy=False)

    @api.onchange("date_from")
    def _onchange_date_from(self):
        if self.date_from:
            start = _month_start(self.date_from)
            self.date_to = start + relativedelta(months=1, days=-1)
            self.name = f"رواتب {MONTHS_AR[start.month - 1]} {start.year}"

    @api.depends("slip_ids.gross", "slip_ids.net", "slip_ids.tax", "slip_ids.si_employee", "slip_ids.si_employer")
    def _compute_totals(self):
        for run in self:
            run.total_gross = sum(run.slip_ids.mapped("gross"))
            run.total_net = sum(run.slip_ids.mapped("net"))
            run.total_tax = sum(run.slip_ids.mapped("tax"))
            run.total_si = sum(run.slip_ids.mapped("si_employee")) + sum(run.slip_ids.mapped("si_employer"))

    def action_generate(self):
        """One payslip per active employee with a wage, not already in this run."""
        self.env["gs.license"]._check("إعداد الرواتب")
        for run in self:
            existing = run.slip_ids.employee_id
            employees = self.env["hr.employee"].search([("company_id", "=", run.company_id.id)]) - existing
            for emp in employees.filtered(lambda e: e._gs_basic() > 0):
                slip = self.env["gs.payslip"].create({"run_id": run.id, "employee_id": emp.id,
                                                      "date_from": run.date_from, "date_to": run.date_to})
                slip.action_fetch_attendance()
        return True

    def action_confirm(self):
        self.slip_ids.filtered(lambda s: s.state == "draft").action_confirm()
        self.state = "confirmed"

    def action_post(self):
        self.slip_ids.filtered(lambda s: s.state == "confirmed").action_post()
        self.state = "posted"

    def action_pay(self):
        """Pays the net salaries: Dr salaries payable / Cr cash or bank."""
        for run in self:
            if run.state != "posted":
                raise UserError("رحّل كشف الرواتب أولاً.")
            journal = run.payment_journal_id
            if not journal or not journal.default_account_id:
                raise UserError("اختر الصندوق أو البنك الذي تُصرف منه الرواتب.")
            company = run.company_id
            lines = [(0, 0, {"account_id": company.gs_salary_payable_account_id.id, "name": s.employee_id.name,
                             "partner_id": s.employee_id.work_contact_id.id, "debit": s.net, "credit": 0})
                     for s in run.slip_ids if s.net > 0]
            lines.append((0, 0, {"account_id": journal.default_account_id.id, "name": run.name,
                                 "debit": 0, "credit": run.total_net}))
            move = self.env["account.move"].create({"move_type": "entry", "journal_id": company.gs_payroll_journal_id.id,
                                                    "date": run.date_to, "ref": f"صرف {run.name}", "line_ids": lines})
            move.action_post()
            run.write({"payment_move_id": move.id, "state": "paid"})

    def action_print(self):
        return self.env.ref("gs_payroll.action_report_payslip").report_action(self.slip_ids)


class GsPayslipAdvance(models.Model):
    _name = "gs.payslip.advance"
    _description = "Advance installment on a payslip"

    payslip_id = fields.Many2one("gs.payslip", required=True, ondelete="cascade")
    advance_id = fields.Many2one("gs.salary.advance", "السلفة", required=True)
    currency_id = fields.Many2one(related="payslip_id.currency_id")
    amount = fields.Monetary("القسط")


class GsPayslip(models.Model):
    _name = "gs.payslip"
    _description = "Payslip"
    _order = "date_from desc, employee_id"

    name = fields.Char(compute="_compute_name", store=True)
    run_id = fields.Many2one("gs.payslip.run", "كشف الرواتب", ondelete="cascade", index=True)
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda s: s.env.company)
    currency_id = fields.Many2one(related="company_id.currency_id")
    date_from = fields.Date("من", required=True)
    date_to = fields.Date("إلى", required=True)
    state = fields.Selection([("draft", "مسودة"), ("confirmed", "معتمدة"), ("posted", "مرحّلة")],
                             default="draft", string="الحالة")

    basic = fields.Monetary("الراتب الأساسي")
    allowances = fields.Monetary("البدلات")
    worked_days = fields.Float("أيام الحضور")
    absence_days = fields.Float("أيام الغياب بدون أجر")
    overtime_hours = fields.Float("ساعات إضافية")
    bonus = fields.Monetary("مكافأة")
    penalty = fields.Monetary("جزاءات")
    advance_line_ids = fields.One2many("gs.payslip.advance", "payslip_id", string="أقساط السلف")
    note = fields.Text("ملاحظات")

    absence_deduction = fields.Monetary("خصم الغياب", compute="_compute_amounts", store=True)
    overtime_amount = fields.Monetary("قيمة الإضافي", compute="_compute_amounts", store=True)
    gross = fields.Monetary("إجمالي الاستحقاق", compute="_compute_amounts", store=True)
    si_base = fields.Monetary("وعاء التأمينات", compute="_compute_amounts", store=True)
    si_employee = fields.Monetary("تأمينات (الموظف)", compute="_compute_amounts", store=True)
    si_employer = fields.Monetary("تأمينات (المنشأة)", compute="_compute_amounts", store=True)
    taxable = fields.Monetary("الوعاء الضريبي", compute="_compute_amounts", store=True)
    tax = fields.Monetary("ضريبة المرتبات", compute="_compute_amounts", store=True)
    advance_deduction = fields.Monetary("خصم السلف", compute="_compute_amounts", store=True)
    total_deductions = fields.Monetary("إجمالي الاستقطاعات", compute="_compute_amounts", store=True)
    net = fields.Monetary("صافي الراتب", compute="_compute_amounts", store=True)
    move_id = fields.Many2one("account.move", "القيد", readonly=True, copy=False)

    _employee_period_unique = models.Constraint("unique(employee_id, date_from, run_id)",
                                                "قسيمة واحدة للموظف في الفترة.")

    @api.depends("employee_id", "date_from")
    def _compute_name(self):
        for s in self:
            month = f"{MONTHS_AR[s.date_from.month - 1]} {s.date_from.year}" if s.date_from else ""
            s.name = f"قسيمة راتب {s.employee_id.name or ''} - {month}"

    @api.depends("basic", "allowances", "absence_days", "overtime_hours", "bonus", "penalty",
                 "advance_line_ids.amount", "employee_id.gs_si_enrolled", "employee_id.gs_tax_exempt",
                 "company_id.gs_si_employee_rate", "company_id.gs_tax_exempt")
    def _compute_amounts(self):
        for s in self:
            c = s.company_id
            days = c.gs_month_days or 30
            daily = (s.basic + s.allowances) / days
            s.absence_deduction = round(daily * s.absence_days, 2)
            hourly = s.basic / days / (c.gs_day_hours or 8)
            s.overtime_amount = round(hourly * s.overtime_hours * (c.gs_overtime_factor or 1.0), 2)
            s.gross = s.basic + s.allowances + s.overtime_amount + s.bonus - s.absence_deduction
            # social insurance on basic + allowances (not overtime or bonuses), for the days paid
            s.si_base = max(s.basic + s.allowances - s.absence_deduction, 0.0)
            enrolled = s.employee_id.gs_si_enrolled
            s.si_employee = round(s.si_base * c.gs_si_employee_rate / 100.0, 2) if enrolled else 0.0
            s.si_employer = round(s.si_base * c.gs_si_employer_rate / 100.0, 2) if enrolled else 0.0
            s.taxable = max(s.gross - s.si_employee, 0.0)
            s.tax = 0.0 if s.employee_id.gs_tax_exempt else c.gs_salary_tax(s.taxable)
            s.advance_deduction = sum(s.advance_line_ids.mapped("amount"))
            s.total_deductions = s.si_employee + s.tax + s.advance_deduction + s.penalty
            s.net = s.gross - s.total_deductions

    @api.model_create_multi
    def create(self, vals_list):
        slips = super().create(vals_list)
        for slip in slips:
            slip._gs_fill_from_employee()
        return slips

    def _gs_fill_from_employee(self):
        for s in self:
            emp = s.employee_id
            vals = {}
            if not s.basic:
                vals["basic"] = emp._gs_basic()
            if not s.allowances:
                vals["allowances"] = emp._gs_allowances()
            if vals:
                s.write(vals)
            if not s.advance_line_ids:
                lines = [(0, 0, {"advance_id": a.id, "amount": a._gs_due()})
                         for a in emp.gs_advance_ids if a._gs_due() > 0]
                if lines:
                    s.advance_line_ids = lines

    def action_fetch_attendance(self):
        """Days present and overtime hours from the Attendance app for the period."""
        Attendance = self.env["hr.attendance"]
        for s in self:
            start = datetime.combine(s.date_from, time.min)
            end = datetime.combine(s.date_to, time.max)
            atts = Attendance.search([("employee_id", "=", s.employee_id.id),
                                      ("check_in", ">=", start), ("check_in", "<=", end)])
            if not atts:
                continue
            days = len({a.check_in.date() for a in atts})
            overtime = 0.0
            for fname in ("validated_overtime_hours", "overtime_hours"):
                if fname in Attendance._fields:
                    overtime = sum(max(v, 0.0) for v in atts.mapped(fname))
                    break
            s.write({"worked_days": days, "overtime_hours": round(overtime, 2)})

    def action_confirm(self):
        self.env["gs.license"]._check("اعتماد الرواتب")
        self.write({"state": "confirmed"})

    def action_draft(self):
        if self.filtered(lambda s: s.state == "posted"):
            raise UserError("لا يمكن إرجاع قسيمة مرحّلة إلى مسودة. ألغِ قيدها أولاً.")
        self.write({"state": "draft"})

    def _gs_move_lines(self):
        self.ensure_one()
        c = self.company_id
        partner = self.employee_id.work_contact_id.id
        label = self.name
        raw = [
            (c.gs_salary_expense_account_id, self.gross, 0.0),
            (c.gs_si_expense_account_id, self.si_employer, 0.0),
            (c.gs_salary_payable_account_id, 0.0, self.net),
            (c.gs_tax_payable_account_id, 0.0, self.tax),
            (c.gs_si_payable_account_id, 0.0, self.si_employee + self.si_employer),
            (c.gs_advance_account_id, 0.0, self.advance_deduction),
            (c.gs_penalty_account_id, 0.0, self.penalty),
        ]
        return [(0, 0, {"account_id": acc.id, "name": label, "partner_id": partner, "debit": d, "credit": cr})
                for acc, d, cr in raw if d or cr]

    def action_post(self):
        """Accounting entry: expenses against net pay, tax, social insurance, advances, penalties."""
        for s in self:
            if s.state != "confirmed":
                raise UserError("اعتمد القسيمة أولاً.")
            s.company_id.gs_payroll_setup_accounts()
            move = self.env["account.move"].create({
                "move_type": "entry", "journal_id": s.company_id.gs_payroll_journal_id.id,
                "date": s.date_to, "ref": s.name, "line_ids": s._gs_move_lines()})
            move.action_post()
            s.write({"move_id": move.id, "state": "posted"})
            for line in s.advance_line_ids:
                if line.advance_id.remaining <= 0.001:
                    line.advance_id.state = "done"
