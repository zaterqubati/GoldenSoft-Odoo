from datetime import date, timedelta

from odoo import api, fields, models

DOC_TYPES = [
    ("id", "البطاقة الشخصية"), ("passport", "جواز السفر"), ("residence", "الإقامة"), ("contract", "عقد العمل"),
    ("health", "الشهادة الصحية"), ("license", "رخصة القيادة"), ("certificate", "شهادة"), ("other", "أخرى"),
]
SOON_DAYS = 30


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    gs_code = fields.Char("رقم الموظف", copy=False, index=True, groups="hr.group_hr_user")
    gs_name_first = fields.Char("الاسم الأول", groups="hr.group_hr_user")
    gs_name_second = fields.Char("الاسم الثاني", groups="hr.group_hr_user")
    gs_name_third = fields.Char("الاسم الثالث", groups="hr.group_hr_user")
    gs_name_family = fields.Char("اللقب", groups="hr.group_hr_user")
    gs_hire_date = fields.Date("تاريخ التعيين", groups="hr.group_hr_user")
    gs_confirm_date = fields.Date("تاريخ التثبيت", groups="hr.group_hr_user")
    gs_probation_end = fields.Date("نهاية الفترة التجريبية", groups="hr.group_hr_user")
    gs_grade = fields.Char("الدرجة الوظيفية", groups="hr.group_hr_user")
    gs_status = fields.Selection([("active", "على رأس العمل"), ("suspended", "موقوف عن العمل"), ("left", "منتهي الخدمة")],
                                 "حالة الموظف", default="active", required=True, groups="hr.group_hr_user")
    gs_guarantor = fields.Char("الضامن", groups="hr.group_hr_user")
    gs_guarantor_phone = fields.Char("هاتف الضامن", groups="hr.group_hr_user")
    gs_fingerprint_id = fields.Char("رقم البصمة", groups="hr.group_hr_user")
    gs_qualification_ids = fields.One2many("gs.hr.qualification", "employee_id", "المؤهلات والخبرات", groups="hr.group_hr_user")
    gs_document_ids = fields.One2many("gs.hr.document", "employee_id", "الوثائق", groups="hr.group_hr_user")
    gs_custody_ids = fields.One2many("gs.hr.custody", "employee_id", "العهد", groups="hr.group_hr_user")
    gs_violation_ids = fields.One2many("gs.hr.violation", "employee_id", "المخالفات", groups="hr.group_hr_user")
    gs_custody_open = fields.Integer("عهد لدى الموظف", compute="_compute_gs_counts", groups="hr.group_hr_user")
    gs_documents_alert = fields.Integer("وثائق منتهية أو قريبة الانتهاء", compute="_compute_gs_counts", groups="hr.group_hr_user")

    _gs_code_unique = models.Constraint("unique(gs_code, company_id)", "رقم الموظف مستخدم لموظف آخر.")

    @api.depends("gs_custody_ids.state", "gs_document_ids.date_expiry")
    def _compute_gs_counts(self):
        for emp in self:
            emp.gs_custody_open = len(emp.gs_custody_ids.filtered(lambda c: c.state == "held"))
            emp.gs_documents_alert = len(emp.gs_document_ids.filtered(lambda d: d.alert in ("soon", "expired")))

    @api.onchange("gs_name_first", "gs_name_second", "gs_name_third", "gs_name_family")
    def _onchange_gs_name_parts(self):
        parts = [p.strip() for p in (self.gs_name_first, self.gs_name_second, self.gs_name_third, self.gs_name_family) if p and p.strip()]
        if len(parts) >= 2:
            self.name = " ".join(parts)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("gs_code"):
                vals["gs_code"] = self.env["ir.sequence"].sudo().next_by_code("gs.hr.employee")
        return super().create(vals_list)

    def _gs_daily_wage(self):
        self.ensure_one()
        days = self.company_id.gs_month_days or 30
        return (self.sudo()._gs_basic() or 0.0) / days

    @api.model
    def _gs_documents_reminder(self):
        """Daily: an activity for HR on each document that ends within 30 days (once per document)."""
        soon = fields.Date.today() + timedelta(days=SOON_DAYS)
        docs = self.env["gs.hr.document"].search([("date_expiry", "!=", False), ("date_expiry", "<=", soon),
                                                  ("reminded", "=", False), ("employee_id.active", "=", True)])
        for doc in docs:
            doc.employee_id.activity_schedule(
                "mail.mail_activity_data_todo", date_deadline=doc.date_expiry,
                summary=f"تجديد {dict(DOC_TYPES).get(doc.doc_type)}: {doc.employee_id.name}",
                user_id=(doc.employee_id.parent_id.user_id or self.env.user).id)
            doc.reminded = True


class GsHrQualification(models.Model):
    _name = "gs.hr.qualification"
    _description = "مؤهل أو خبرة"
    _order = "date_from desc, id desc"

    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, ondelete="cascade", index=True)
    kind = fields.Selection([("degree", "مؤهل دراسي"), ("experience", "خبرة سابقة"), ("course", "دورة تدريبية")],
                            "النوع", required=True, default="degree")
    name = fields.Char("المؤهل / المسمى", required=True)
    institution = fields.Char("الجهة")
    specialty = fields.Char("التخصص")
    grade = fields.Char("التقدير")
    date_from = fields.Date("من")
    date_to = fields.Date("إلى")


class GsHrDocument(models.Model):
    _name = "gs.hr.document"
    _description = "وثيقة موظف"
    _order = "date_expiry, id"

    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, ondelete="cascade", index=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    doc_type = fields.Selection(DOC_TYPES, "نوع الوثيقة", required=True, default="id")
    number = fields.Char("الرقم")
    issuer = fields.Char("جهة الإصدار")
    date_issue = fields.Date("تاريخ الإصدار")
    date_expiry = fields.Date("تاريخ الانتهاء")
    file = fields.Binary("صورة الوثيقة", attachment=True)
    file_name = fields.Char()
    days_left = fields.Integer("الأيام المتبقية", compute="_compute_alert")
    alert = fields.Selection([("ok", "سارية"), ("soon", "تنتهي قريباً"), ("expired", "منتهية"), ("none", "بلا تاريخ")],
                             "الحالة", compute="_compute_alert", search="_search_alert")
    reminded = fields.Boolean(copy=False)

    @api.depends("date_expiry")
    def _compute_alert(self):
        today = date.today()
        for d in self:
            if not d.date_expiry:
                d.days_left, d.alert = 0, "none"
                continue
            d.days_left = (d.date_expiry - today).days
            d.alert = "expired" if d.days_left < 0 else "soon" if d.days_left <= SOON_DAYS else "ok"

    def _search_alert(self, operator, value):
        today = date.today()
        soon = today + timedelta(days=SOON_DAYS)
        values = [value] if isinstance(value, str) else list(value)
        domains = {"expired": [("date_expiry", "<", today)],
                   "soon": [("date_expiry", ">=", today), ("date_expiry", "<=", soon)],
                   "ok": [("date_expiry", ">", soon)], "none": [("date_expiry", "=", False)]}
        ids = set()
        for v in values:
            ids |= set(self.search(domains.get(v, [("id", "=", 0)])).ids)
        return [("id", "in" if operator in ("=", "in") else "not in", list(ids))]

    @api.onchange("date_expiry")
    def _onchange_date_expiry(self):
        self.reminded = False
