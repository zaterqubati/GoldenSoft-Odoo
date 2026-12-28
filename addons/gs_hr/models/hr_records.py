from odoo import api, fields, models
from odoo.exceptions import UserError

from odoo.addons.gs_access.models.gs_guard import gs_check_operation

STATES = [("draft", "مسودة"), ("submitted", "بانتظار الاعتماد"), ("approved", "معتمد"), ("refused", "مرفوض")]


class GsHrPermission(models.Model):
    _name = "gs.hr.permission"
    _description = "إذن مغادرة أو تأخير"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"

    name = fields.Char("الرقم", readonly=True, copy=False, default="جديد")
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True, tracking=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    department_id = fields.Many2one(related="employee_id.department_id", store=True, string="القسم")
    date = fields.Date("التاريخ", required=True, default=fields.Date.context_today)
    kind = fields.Selection([("late", "تأخير عن بداية الدوام"), ("early", "مغادرة قبل نهاية الدوام"),
                             ("during", "خروج أثناء الدوام")], "نوع الإذن", required=True, default="during")
    hour_from = fields.Float("من الساعة", required=True, default=9.0)
    hour_to = fields.Float("إلى الساعة", required=True, default=10.0)
    hours = fields.Float("عدد الساعات", compute="_compute_hours", store=True)
    reason = fields.Text("السبب")
    state = fields.Selection(STATES, "الحالة", default="draft", required=True, tracking=True)
    approved_by = fields.Many2one("res.users", "اعتمده", readonly=True, copy=False)

    @api.depends("hour_from", "hour_to")
    def _compute_hours(self):
        for p in self:
            p.hours = max(p.hour_to - p.hour_from, 0.0)

    @api.constrains("hour_from", "hour_to")
    def _check_hours(self):
        for p in self:
            if p.hour_to <= p.hour_from or p.hour_from < 0 or p.hour_to > 24:
                raise UserError("وقت نهاية الإذن يجب أن يكون بعد بدايته.")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "جديد") == "جديد":
                vals["name"] = self.env["ir.sequence"].next_by_code("gs.hr.permission") or "جديد"
        return super().create(vals_list)

    def action_submit(self):
        self.filtered(lambda p: p.state == "draft").write({"state": "submitted"})

    def action_approve(self):
        gs_check_operation(self, "approve", "action_approve")
        self.filtered(lambda p: p.state in ("draft", "submitted")).write({"state": "approved", "approved_by": self.env.uid})

    def action_refuse(self):
        gs_check_operation(self, "approve", "action_refuse")
        self.filtered(lambda p: p.state in ("draft", "submitted")).write({"state": "refused"})

    def action_draft(self):
        self.write({"state": "draft", "approved_by": False})


class GsHrCustody(models.Model):
    _name = "gs.hr.custody"
    _description = "عهدة موظف"
    _inherit = ["mail.thread"]
    _order = "date_delivered desc, id desc"

    name = fields.Char("العهدة", required=True, tracking=True)
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True, tracking=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    product_id = fields.Many2one("product.product", "الصنف")
    serial = fields.Char("الرقم التسلسلي")
    quantity = fields.Float("الكمية", default=1.0)
    value = fields.Monetary("القيمة")
    date_delivered = fields.Date("تاريخ التسليم", required=True, default=fields.Date.context_today)
    date_returned = fields.Date("تاريخ الاستلام", readonly=True, copy=False)
    state = fields.Selection([("held", "لدى الموظف"), ("returned", "مستلمة"), ("lost", "مفقودة أو تالفة")],
                             "الحالة", default="held", required=True, tracking=True)
    violation_id = fields.Many2one("gs.hr.violation", "الجزاء", readonly=True, copy=False)
    note = fields.Text("ملاحظات")

    def action_return(self):
        self.filtered(lambda c: c.state == "held").write({"state": "returned", "date_returned": fields.Date.today()})

    def action_lost(self):
        """Lost or damaged: a penalty of its value, to be approved, then deducted in the payroll."""
        vtype = self.env.ref("gs_hr.violation_type_custody", raise_if_not_found=False)
        for c in self.filtered(lambda c: c.state == "held"):
            vio = self.env["gs.hr.violation"].create({
                "employee_id": c.employee_id.id, "type_id": vtype.id if vtype else False,
                "penalty_kind": "amount", "penalty_value": c.value, "description": f"فقد أو تلف العهدة: {c.name}"})
            c.write({"state": "lost", "date_returned": fields.Date.today(), "violation_id": vio.id})


class GsHrViolationType(models.Model):
    _name = "gs.hr.violation.type"
    _description = "نوع مخالفة"
    _order = "sequence, id"

    name = fields.Char("المخالفة", required=True)
    sequence = fields.Integer(default=10)
    penalty_kind = fields.Selection([("warning", "إنذار"), ("amount", "خصم مبلغ"), ("days", "خصم أيام")],
                                    "الجزاء", required=True, default="warning")
    penalty_value = fields.Float("مقدار الجزاء", help="المبلغ أو عدد الأيام")
    active = fields.Boolean(default=True)


class GsHrViolation(models.Model):
    _name = "gs.hr.violation"
    _description = "مخالفة وجزاء"
    _inherit = ["mail.thread"]
    _order = "date desc, id desc"

    name = fields.Char("الرقم", readonly=True, copy=False, default="جديد")
    employee_id = fields.Many2one("hr.employee", "الموظف", required=True, index=True, tracking=True)
    company_id = fields.Many2one(related="employee_id.company_id", store=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    date = fields.Date("التاريخ", required=True, default=fields.Date.context_today)
    type_id = fields.Many2one("gs.hr.violation.type", "المخالفة")
    description = fields.Text("الوصف")
    penalty_kind = fields.Selection([("warning", "إنذار"), ("amount", "خصم مبلغ"), ("days", "خصم أيام")],
                                    "الجزاء", required=True, default="warning")
    penalty_value = fields.Float("مقدار الجزاء")
    amount = fields.Monetary("مبلغ الخصم", compute="_compute_amount", store=True)
    state = fields.Selection(STATES + [("applied", "خُصم في الراتب")], "الحالة", default="draft", required=True, tracking=True)
    payslip_id = fields.Many2one("gs.payslip", "قسيمة الراتب", readonly=True, copy=False)
    approved_by = fields.Many2one("res.users", "اعتمده", readonly=True, copy=False)

    @api.onchange("type_id")
    def _onchange_type_id(self):
        if self.type_id:
            self.penalty_kind = self.type_id.penalty_kind
            self.penalty_value = self.type_id.penalty_value

    @api.depends("penalty_kind", "penalty_value", "employee_id")
    def _compute_amount(self):
        for v in self:
            if v.penalty_kind == "amount":
                v.amount = v.penalty_value
            elif v.penalty_kind == "days" and v.employee_id:
                v.amount = round(v.penalty_value * v.employee_id._gs_daily_wage(), 2)
            else:
                v.amount = 0.0

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("name", "جديد") == "جديد":
                vals["name"] = self.env["ir.sequence"].next_by_code("gs.hr.violation") or "جديد"
            if vals.get("type_id") and "penalty_kind" not in vals:
                t = self.env["gs.hr.violation.type"].browse(vals["type_id"])
                vals.update(penalty_kind=t.penalty_kind, penalty_value=t.penalty_value)
        return super().create(vals_list)

    def action_submit(self):
        self.filtered(lambda v: v.state == "draft").write({"state": "submitted"})

    def action_approve(self):
        gs_check_operation(self, "approve", "action_approve")
        self.filtered(lambda v: v.state in ("draft", "submitted")).write({"state": "approved", "approved_by": self.env.uid})

    def action_refuse(self):
        gs_check_operation(self, "approve", "action_refuse")
        self.filtered(lambda v: v.state in ("draft", "submitted")).write({"state": "refused"})

    def action_draft(self):
        if self.filtered(lambda v: v.state == "applied"):
            raise UserError("خُصم هذا الجزاء في قسيمة راتب، فلا يُعاد إلى مسودة.")
        self.write({"state": "draft", "approved_by": False})

    def unlink(self):
        if self.filtered(lambda v: v.state in ("approved", "applied")):
            raise UserError("لا يُحذف جزاء بعد اعتماده.")
        return super().unlink()
