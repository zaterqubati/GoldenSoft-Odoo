# Copyright GOLDEN ERP. Proprietary module, see LICENSE-GOLDENSOFT.md.
"""HR phase 2: end of service and final settlement (Yemeni Labour Code 5/1995), training, appraisal.

End of service, as the Labour Code sets it (the company may give more, never less):
- end-of-service pay: at least one month's wage for each year of service, on the last wage, for a
  worker not covered by social insurance (Art. 120); an insured worker gets it from the insurance,
  unless the company grants it as well. Part of a year counts in proportion.
- notice: as long as the wage period, 30 days for a monthly wage (Art. 38); the party that ends
  the contract without notice pays its wage instead.
- arbitrary dismissal: notice pay and dues plus compensation of at most six months' wages (Art. 39).
- annual leave not taken is paid; days worked in the last month not yet paid are paid.
Deducted: advances still owed, custody not returned, approved penalties not yet deducted.
"""
from datetime import timedelta

from dateutil.relativedelta import relativedelta

from odoo import api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.gs_access.models.gs_guard import gs_check_operation

REASONS = [
    ("resignation", "استقالة"),
    ("contract_end", "انتهاء مدة العقد"),
    ("termination", "إنهاء الخدمة من المنشأة"),
    ("dismissal", "فصل بدون إنذار (المادة 35)"),
    ("arbitrary", "فصل تعسفي (المادة 39)"),
    ("retirement", "بلوغ سن التقاعد"),
    ("death", "وفاة"),
]


def _words(env, currency, amount):
    try:
        from odoo.addons.gs_accounting.models.account_move import amount_in_words
    except ImportError:
        return ""
    try:
        return amount_in_words(currency, amount, env.lang or "ar_001")
    except Exception:  # noqa: BLE001 - words are a nicety, never a blocker
        return ""


class GsHrSettlement(models.Model):
    _name = "gs.hr.settlement"
    _description = "نهاية الخدمة والمخالصة"
    _inherit = ["mail.thread"]
    _order = "last_day desc, id desc"

    name = fields.Char("الرقم", readonly=True, copy=False, default="جديد")
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True, tracking=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    department_id = fields.Many2one(related="employee_id.department_id", store=True, string="القسم")
    job_title = fields.Char(related="employee_id.job_title", string="الوظيفة")
    hire_date = fields.Date("تاريخ التعيين", compute="_compute_hire_date", store=True, readonly=False)
    last_day = fields.Date("آخر يوم عمل", required=True, default=fields.Date.context_today, tracking=True)
    reason = fields.Selection(REASONS, "سبب انتهاء الخدمة", required=True, default="resignation", tracking=True)
    notice_given = fields.Boolean("أُعطي الإنذار في وقته", default=True)
    notice_days = fields.Integer("مدة الإنذار (يوم)", default=30)
    note = fields.Text("ملاحظات")

    # wage
    wage_base = fields.Selection([("full", "الأجر الكامل (الأساسي والبدلات)"), ("basic", "الراتب الأساسي")],
                                 "الأجر المعتمد", required=True, default="full")
    monthly_wage = fields.Monetary("الأجر الشهري", compute="_compute_wage", store=True, readonly=False)
    daily_wage = fields.Monetary("أجر اليوم", compute="_compute_wage", store=True, readonly=False)

    # service
    service_days = fields.Integer("مدة الخدمة (يوم)", compute="_compute_service", store=True)
    service_years = fields.Float("مدة الخدمة (سنة)", compute="_compute_service", store=True, digits=(16, 2))
    service_text = fields.Char("مدة الخدمة", compute="_compute_service", store=True)
    insured = fields.Boolean("مشترك في التأمينات", compute="_compute_insured", store=True, readonly=False)
    grant_gratuity = fields.Boolean("تمنح المنشأة المكافأة مع التأمينات",
                                    help="المشترك في التأمينات يأخذ مكافأته من التأمينات (المادة 120)، "
                                         "إلا إذا منحته المنشأة مكافأة أيضاً.")
    gratuity_rate = fields.Float("أجر أشهر عن كل سنة", default=1.0, digits=(16, 2),
                                 help="القانون: شهر واحد على الأقل عن كل سنة خدمة.")

    # entitlements
    gratuity = fields.Monetary("مكافأة نهاية الخدمة", compute="_compute_amounts", store=True, readonly=False)
    leave_days = fields.Float("رصيد الإجازة السنوية (يوم)", compute="_compute_leave_days", store=True, readonly=False)
    leave_pay = fields.Monetary("بدل الإجازة غير المستخدمة", compute="_compute_amounts", store=True, readonly=False)
    salary_days = fields.Float("أيام عمل لم يُصرف أجرها", compute="_compute_salary_days", store=True, readonly=False)
    salary_pay = fields.Monetary("أجر الأيام الأخيرة", compute="_compute_amounts", store=True, readonly=False)
    notice_pay = fields.Monetary("بدل الإنذار", compute="_compute_amounts", store=True, readonly=False)
    compensation = fields.Monetary("تعويض الفصل التعسفي", tracking=True,
                                   help="تحدده الجهة المختصة، وحده الأعلى أجر ستة أشهر (المادة 39).")
    other_due = fields.Monetary("مستحقات أخرى")

    # deductions
    advance_due = fields.Monetary("السلف المتبقية", compute="_compute_deductions", store=True, readonly=False)
    custody_due = fields.Monetary("قيمة العهد غير المسلّمة", compute="_compute_deductions", store=True, readonly=False)
    penalty_due = fields.Monetary("جزاءات معتمدة لم تُخصم", compute="_compute_deductions", store=True, readonly=False)
    notice_deduction = fields.Monetary("خصم مدة الإنذار", compute="_compute_amounts", store=True, readonly=False)
    other_deduction = fields.Monetary("خصومات أخرى")

    total_due = fields.Monetary("إجمالي المستحقات", compute="_compute_totals", store=True)
    total_deduction = fields.Monetary("إجمالي الخصومات", compute="_compute_totals", store=True)
    net = fields.Monetary("الصافي المستحق", compute="_compute_totals", store=True)
    net_words = fields.Char("الصافي كتابةً", compute="_compute_totals")

    state = fields.Selection([("draft", "مسودة"), ("approved", "معتمدة"), ("posted", "مرحّلة"),
                              ("paid", "مصروفة"), ("cancel", "ملغاة")], "الحالة", default="draft",
                             required=True, tracking=True)
    approved_by = fields.Many2one("res.users", "اعتمدها", readonly=True, copy=False)
    move_id = fields.Many2one("account.move", "قيد الاستحقاق", readonly=True, copy=False)
    payment_journal_id = fields.Many2one("account.journal", "الصرف من", domain=[("type", "in", ("cash", "bank"))])
    payment_move_id = fields.Many2one("account.move", "قيد الصرف", readonly=True, copy=False)

    # ------------------------------------------------------------ computes
    @api.depends("employee_id")
    def _compute_hire_date(self):
        for s in self:
            emp = s.employee_id
            date = emp.gs_hire_date if emp else False
            if not date and emp and "version_id" in emp._fields and emp.sudo().version_id:
                date = emp.sudo().version_id.contract_date_start or emp.sudo().version_id.date_version
            s.hire_date = date or (emp.create_date.date() if emp and emp.create_date else False)

    @api.depends("employee_id", "wage_base")
    def _compute_wage(self):
        for s in self:
            emp = s.employee_id.sudo()
            if not emp:
                s.monthly_wage = s.daily_wage = 0.0
                continue
            wage = emp._gs_basic() + (emp._gs_allowances() if s.wage_base == "full" else 0.0)
            s.monthly_wage = wage
            s.daily_wage = round(wage / (s.company_id.gs_month_days or 30), 2)

    @api.depends("employee_id")
    def _compute_insured(self):
        for s in self:
            s.insured = bool(s.employee_id.sudo().gs_si_enrolled) if s.employee_id else False

    @api.depends("hire_date", "last_day")
    def _compute_service(self):
        for s in self:
            if not s.hire_date or not s.last_day or s.last_day < s.hire_date:
                s.service_days, s.service_years, s.service_text = 0, 0.0, ""
                continue
            end = s.last_day + timedelta(days=1)
            s.service_days = (end - s.hire_date).days
            rd = relativedelta(end, s.hire_date)
            s.service_years = round(rd.years + rd.months / 12 + rd.days / 365, 4)
            s.service_text = f"{rd.years} سنة و{rd.months} شهر و{rd.days} يوم"

    @api.depends("employee_id", "last_day")
    def _compute_leave_days(self):
        annual = self.env.ref("gs_hr.leave_gs_annual", raise_if_not_found=False)
        for s in self:
            if not (s.employee_id and annual):
                s.leave_days = 0.0
                continue
            alloc = self.env["hr.leave.allocation"].sudo().search([
                ("employee_id", "=", s.employee_id.id), ("work_entry_type_id", "=", annual.id), ("state", "=", "validate")])
            taken = self.env["hr.leave"].sudo().search([
                ("employee_id", "=", s.employee_id.id), ("work_entry_type_id", "=", annual.id), ("state", "=", "validate")])
            s.leave_days = max(sum(alloc.mapped("number_of_days")) - sum(taken.mapped("number_of_days")), 0.0)

    @api.depends("employee_id", "last_day")
    def _compute_salary_days(self):
        for s in self:
            if not (s.employee_id and s.last_day):
                s.salary_days = 0.0
                continue
            start = s.last_day.replace(day=1)
            slips = self.env["gs.payslip"].sudo().search([
                ("employee_id", "=", s.employee_id.id), ("state", "in", ("confirmed", "posted")),
                ("date_to", ">=", start)], order="date_to desc", limit=1)
            if slips:
                start = max(start, slips.date_to + timedelta(days=1))
            days = (s.last_day - start).days + 1 if s.last_day >= start else 0
            s.salary_days = float(min(days, s.company_id.gs_month_days or 30))

    @api.depends("monthly_wage", "daily_wage", "service_years", "insured", "grant_gratuity", "gratuity_rate",
                 "leave_days", "salary_days", "reason", "notice_given", "notice_days")
    def _compute_amounts(self):
        for s in self:
            due = not s.insured or s.grant_gratuity
            s.gratuity = round(s.monthly_wage * s.gratuity_rate * s.service_years, 2) if due else 0.0
            s.leave_pay = round(s.leave_days * s.daily_wage, 2)
            s.salary_pay = round(s.salary_days * s.daily_wage, 2)
            employer_ends = s.reason in ("termination", "arbitrary")
            s.notice_pay = round(s.notice_days * s.daily_wage, 2) if employer_ends and not s.notice_given else 0.0
            s.notice_deduction = (round(s.notice_days * s.daily_wage, 2)
                                  if s.reason == "resignation" and not s.notice_given else 0.0)

    @api.depends("employee_id")
    def _compute_deductions(self):
        for s in self:
            emp = s.employee_id.sudo()
            if not emp:
                s.advance_due = s.custody_due = s.penalty_due = 0.0
                continue
            advances = self.env["gs.salary.advance"].sudo().search([("employee_id", "=", emp.id), ("state", "=", "paid")])
            s.advance_due = sum(advances.mapped("remaining"))
            s.custody_due = sum(emp.gs_custody_ids.filtered(lambda c: c.state == "held").mapped("value"))
            s.penalty_due = sum(emp.gs_violation_ids.filtered(lambda v: v.state == "approved").mapped("amount"))

    @api.depends("gratuity", "leave_pay", "salary_pay", "notice_pay", "compensation", "other_due",
                 "advance_due", "custody_due", "penalty_due", "notice_deduction", "other_deduction")
    def _compute_totals(self):
        for s in self:
            s.total_due = s.gratuity + s.leave_pay + s.salary_pay + s.notice_pay + s.compensation + s.other_due
            s.total_deduction = s.advance_due + s.custody_due + s.penalty_due + s.notice_deduction + s.other_deduction
            s.net = s.total_due - s.total_deduction
            s.net_words = _words(self.env, s.currency_id, s.net) if s.currency_id else ""

    @api.constrains("compensation", "monthly_wage", "reason")
    def _check_compensation(self):
        for s in self:
            if s.compensation and s.reason != "arbitrary":
                raise ValidationError("تعويض الفصل التعسفي يكون فقط عندما يكون سبب انتهاء الخدمة فصلاً تعسفياً.")
            if s.compensation > 6 * s.monthly_wage + 0.01:
                raise ValidationError("تعويض الفصل التعسفي لا يزيد على أجر ستة أشهر (المادة 39).")

    @api.constrains("last_day", "hire_date")
    def _check_dates(self):
        for s in self:
            if s.hire_date and s.last_day and s.last_day < s.hire_date:
                raise ValidationError("آخر يوم عمل قبل تاريخ التعيين.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "جديد") == "جديد":
                vals["name"] = self.env["ir.sequence"].next_by_code("gs.hr.settlement") or "جديد"
        return super().create(vals_list)

    def action_recompute(self):
        """Read the employee's figures again (after a correction in his file)."""
        for s in self.filtered(lambda x: x.state == "draft"):
            s._compute_hire_date()
            s._compute_wage()
            s._compute_insured()
            s._compute_leave_days()
            s._compute_salary_days()
            s._compute_deductions()
            s._compute_amounts()

    # ------------------------------------------------------------ workflow
    def action_approve(self):
        gs_check_operation(self, "approve", "action_approve")
        for s in self.filtered(lambda x: x.state == "draft"):
            if s.net < 0:
                raise UserError("الخصومات أكبر من المستحقات: راجع المبالغ قبل الاعتماد.")
            s.write({"state": "approved", "approved_by": self.env.uid})
            s.employee_id.sudo().write({"gs_status": "left"})

    def action_post(self):
        gs_check_operation(self, "approve", "action_post")
        for s in self:
            if s.state != "approved":
                raise UserError("اعتمد المخالصة أولاً.")
            company = s.company_id
            company.gs_payroll_setup_accounts()
            partner = s.employee_id.sudo().work_contact_id
            lines = [(0, 0, {"account_id": company.gs_salary_expense_account_id.id, "debit": s.total_due, "credit": 0,
                             "name": f"مستحقات نهاية الخدمة - {s.employee_id.name}"})]
            if s.advance_due:
                lines.append((0, 0, {"account_id": company.gs_advance_account_id.id, "partner_id": partner.id,
                                     "debit": 0, "credit": s.advance_due, "name": "تسوية السلف"}))
            other = s.custody_due + s.penalty_due + s.notice_deduction + s.other_deduction
            if other:
                lines.append((0, 0, {"account_id": company.gs_penalty_account_id.id, "debit": 0, "credit": other,
                                     "name": "العهد والجزاءات وخصم الإنذار"}))
            if s.net:
                lines.append((0, 0, {"account_id": company.gs_salary_payable_account_id.id, "partner_id": partner.id,
                                     "debit": 0, "credit": s.net, "name": f"صافي المخالصة {s.name}"}))
            move = self.env["account.move"].create({"move_type": "entry", "journal_id": company.gs_payroll_journal_id.id,
                                                    "date": s.last_day, "ref": s.name, "line_ids": lines})
            move.action_post()
            s.write({"move_id": move.id, "state": "posted"})
            emp = s.employee_id.sudo()
            emp.gs_violation_ids.filtered(lambda v: v.state == "approved").write({"state": "applied"})
            advances = self.env["gs.salary.advance"].sudo().search([("employee_id", "=", emp.id), ("state", "=", "paid")])
            advances.write({"state": "done"})

    def action_pay(self):
        for s in self:
            if s.state != "posted":
                raise UserError("رحّل المخالصة أولاً.")
            if not s.net:
                s.state = "paid"
                continue
            journal = s.payment_journal_id
            if not journal or not journal.default_account_id:
                raise UserError("اختر الصندوق أو البنك الذي يُصرف منه الصافي.")
            company = s.company_id
            partner = s.employee_id.sudo().work_contact_id
            move = self.env["account.move"].create({
                "move_type": "entry", "journal_id": journal.id, "date": fields.Date.context_today(self),
                "ref": f"صرف {s.name}",
                "line_ids": [
                    (0, 0, {"account_id": company.gs_salary_payable_account_id.id, "partner_id": partner.id,
                            "debit": s.net, "credit": 0, "name": s.name}),
                    (0, 0, {"account_id": journal.default_account_id.id, "debit": 0, "credit": s.net, "name": s.name}),
                ]})
            move.action_post()
            s.write({"payment_move_id": move.id, "state": "paid"})

    def action_cancel(self):
        for s in self:
            if s.state in ("posted", "paid"):
                raise UserError("المخالصة مرحّلة: ألغِ قيدها من الحسابات أولاً.")
            s.state = "cancel"

    def action_draft(self):
        self.filtered(lambda s: s.state in ("approved", "cancel")).write({"state": "draft", "approved_by": False})

    def unlink(self):
        if self.filtered(lambda s: s.state in ("approved", "posted", "paid")):
            raise UserError("لا تُحذف مخالصة بعد اعتمادها.")
        return super().unlink()

    def action_print(self):
        return self.env.ref("gs_hr.action_report_settlement").report_action(self)


# ---------------------------------------------------------------- training
class GsHrTraining(models.Model):
    _name = "gs.hr.training"
    _description = "دورة تدريبية"
    _inherit = ["mail.thread"]
    _order = "date_from desc, id desc"

    name = fields.Char("اسم الدورة", required=True, tracking=True)
    company_id = fields.Many2one("res.company", required=True, default=lambda s: s.env.company)
    currency_id = fields.Many2one(related="company_id.currency_id")
    kind = fields.Selection([("internal", "داخلية"), ("external", "خارجية")], "نوع الدورة", default="internal", required=True)
    trainer = fields.Char("المدرب أو الجهة")
    place = fields.Char("المكان")
    date_from = fields.Date("من", required=True, default=fields.Date.context_today)
    date_to = fields.Date("إلى", required=True, default=fields.Date.context_today)
    hours = fields.Float("عدد الساعات")
    cost = fields.Monetary("التكلفة")
    topics = fields.Text("محاور الدورة")
    line_ids = fields.One2many("gs.hr.training.line", "training_id", "المتدربون")
    trainee_count = fields.Integer("عدد المتدربين", compute="_compute_counts", store=True)
    passed_count = fields.Integer("الناجحون", compute="_compute_counts", store=True)
    state = fields.Selection([("planned", "مخططة"), ("running", "قيد التنفيذ"), ("done", "منتهية"), ("cancel", "ملغاة")],
                             "الحالة", default="planned", required=True, tracking=True)

    @api.depends("line_ids", "line_ids.result")
    def _compute_counts(self):
        for t in self:
            t.trainee_count = len(t.line_ids)
            t.passed_count = len(t.line_ids.filtered(lambda line: line.result == "pass"))

    @api.constrains("date_from", "date_to")
    def _check_dates(self):
        for t in self:
            if t.date_to < t.date_from:
                raise ValidationError("تاريخ نهاية الدورة قبل بدايتها.")

    def action_start(self):
        self.write({"state": "running"})

    def action_done(self):
        for t in self:
            if t.line_ids.filtered(lambda line: not line.result):
                raise UserError("أدخل نتيجة كل متدرب قبل إنهاء الدورة.")
            t.state = "done"

    def action_cancel(self):
        self.write({"state": "cancel"})

    def action_plan(self):
        self.write({"state": "planned"})


class GsHrTrainingLine(models.Model):
    _name = "gs.hr.training.line"
    _description = "متدرب في دورة"
    _order = "training_id desc, id"

    training_id = fields.Many2one("gs.hr.training", "الدورة", required=True, ondelete="cascade", index=True)
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True)
    date_from = fields.Date(related="training_id.date_from", store=True)
    attendance = fields.Float("نسبة الحضور %", default=100)
    score = fields.Float("الدرجة")
    result = fields.Selection([("pass", "ناجح"), ("fail", "راسب"), ("absent", "لم يحضر")], "النتيجة")
    certificate = fields.Binary("الشهادة", attachment=True)
    certificate_name = fields.Char()
    note = fields.Char("ملاحظة")

    _employee_once = models.Constraint("UNIQUE(training_id, employee_id)", "الموظف مسجل في هذه الدورة من قبل.")


# ---------------------------------------------------------------- appraisal
GRADES = [(90, "ممتاز"), (80, "جيد جداً"), (70, "جيد"), (60, "مقبول"), (0, "ضعيف")]


class GsHrAppraisalCriterion(models.Model):
    _name = "gs.hr.appraisal.criterion"
    _description = "بند تقييم الأداء"
    _order = "sequence, id"

    name = fields.Char("البند", required=True, translate=True)
    sequence = fields.Integer(default=10)
    weight = fields.Float("الوزن %", default=10)
    active = fields.Boolean(default=True)


class GsHrAppraisal(models.Model):
    _name = "gs.hr.appraisal"
    _description = "تقييم أداء موظف"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"

    name = fields.Char("الرقم", readonly=True, copy=False, default="جديد")
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True, tracking=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    department_id = fields.Many2one(related="employee_id.department_id", store=True, string="القسم")
    date = fields.Date("تاريخ التقييم", required=True, default=fields.Date.context_today)
    period_from = fields.Date("الفترة من", required=True,
                              default=lambda s: fields.Date.context_today(s) - relativedelta(months=6))
    period_to = fields.Date("إلى", required=True, default=fields.Date.context_today)
    evaluator_id = fields.Many2one("res.users", "المقيّم", default=lambda s: s.env.user, required=True)
    line_ids = fields.One2many("gs.hr.appraisal.line", "appraisal_id", "البنود")
    total = fields.Float("النتيجة %", compute="_compute_total", store=True, digits=(16, 1))
    grade = fields.Char("التقدير", compute="_compute_total", store=True)
    strengths = fields.Text("نقاط القوة")
    improvements = fields.Text("ما يحتاج إلى تحسين")
    recommendation = fields.Selection([("none", "لا شيء"), ("bonus", "مكافأة"), ("promotion", "ترقية"),
                                       ("training", "تدريب"), ("warning", "إنذار")], "التوصية", default="none")
    state = fields.Selection([("draft", "مسودة"), ("done", "معتمد")], "الحالة", default="draft", required=True, tracking=True)

    @api.depends("line_ids.score", "line_ids.weight")
    def _compute_total(self):
        for a in self:
            weight = sum(a.line_ids.mapped("weight"))
            a.total = round(sum(line.score * line.weight for line in a.line_ids) / weight, 1) if weight else 0.0
            a.grade = next(g for limit, g in GRADES if a.total >= limit) if a.line_ids else ""

    @api.model
    def default_get(self, fields_list):
        res = super().default_get(fields_list)
        if "line_ids" in fields_list and not res.get("line_ids"):
            res["line_ids"] = [(0, 0, {"criterion_id": c.id, "weight": c.weight, "score": 0})
                               for c in self.env["gs.hr.appraisal.criterion"].search([])]
        return res

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "جديد") == "جديد":
                vals["name"] = self.env["ir.sequence"].next_by_code("gs.hr.appraisal") or "جديد"
        return super().create(vals_list)

    @api.constrains("period_from", "period_to")
    def _check_period(self):
        for a in self:
            if a.period_to < a.period_from:
                raise ValidationError("نهاية فترة التقييم قبل بدايتها.")

    def action_approve(self):
        gs_check_operation(self, "approve", "action_approve")
        for a in self:
            if not a.line_ids:
                raise UserError("أضف بنود التقييم.")
            a.state = "done"

    def action_draft(self):
        gs_check_operation(self, "approve", "action_draft")
        self.write({"state": "draft"})


class GsHrAppraisalLine(models.Model):
    _name = "gs.hr.appraisal.line"
    _description = "بند في تقييم"
    _order = "sequence, id"

    appraisal_id = fields.Many2one("gs.hr.appraisal", required=True, ondelete="cascade", index=True)
    criterion_id = fields.Many2one("gs.hr.appraisal.criterion", "البند", required=True)
    sequence = fields.Integer(related="criterion_id.sequence", store=True)
    weight = fields.Float("الوزن %")
    score = fields.Float("الدرجة من 100")
    note = fields.Char("ملاحظة")

    @api.onchange("criterion_id")
    def _onchange_criterion(self):
        if self.criterion_id:
            self.weight = self.criterion_id.weight

    @api.constrains("score")
    def _check_score(self):
        for line in self:
            if not 0 <= line.score <= 100:
                raise ValidationError("الدرجة بين 0 و100.")


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    gs_training_line_ids = fields.One2many("gs.hr.training.line", "employee_id", "الدورات", groups="hr.group_hr_user")
    gs_appraisal_ids = fields.One2many("gs.hr.appraisal", "employee_id", "التقييمات", groups="hr.group_hr_user")
    gs_settlement_ids = fields.One2many("gs.hr.settlement", "employee_id", "المخالصات", groups="hr.group_hr_user")
