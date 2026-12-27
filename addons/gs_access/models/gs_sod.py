"""Segregation of duties: the person who prepares a sensitive document does not approve it alone.

Policies are per company and per kind of document; the system administrator turns them on or off
and sets the amount from which they apply. Every approval is kept (who, when) in gs.approval.
"""
from odoo import api, fields, models
from odoo.exceptions import UserError

DOCUMENTS = [
    ("payment_out", "سندات الصرف"),
    ("manual_entry", "القيود اليدوية"),
    ("inventory", "تسويات الجرد"),
    ("payroll_run", "كشوف الرواتب الشهرية"),
    ("salary_advance", "السلف"),
]
RULES = [("different_user", "معتمد غير المُعِدّ"), ("two_approvers", "معتمدان غير المُعِدّ")]
DEFAULTS = {
    "payment_out": ("different_user", 0),
    "manual_entry": ("different_user", 500000),
    "inventory": ("different_user", 0),
    "payroll_run": ("two_approvers", 0),
    "salary_advance": ("different_user", 0),
}


class GsSodPolicy(models.Model):
    _name = "gs.sod.policy"
    _description = "Segregation of duties policy"
    _inherit = ["gs.uuid.mixin"]
    _order = "company_id, document"

    company_id = fields.Many2one("res.company", "الشركة", required=True, ondelete="cascade", index=True)
    currency_id = fields.Many2one(related="company_id.currency_id")
    document = fields.Selection(DOCUMENTS, "المستند", required=True)
    rule = fields.Selection(RULES, "القاعدة", required=True, default="different_user")
    amount_threshold = fields.Monetary("من مبلغ", currency_field="currency_id",
                                       help="0 = كل المستندات. يُقارن بالمبلغ بعملة الشركة.")
    active = fields.Boolean("مفعّلة", default=True)

    _company_document_unique = models.Constraint("unique(company_id, document)", "توجد سياسة لهذا المستند في هذه الشركة.")
    _gs_uuid_unique = models.Constraint("unique(gs_uuid)", "المعرّف الثابت مكرر.")

    @api.model
    def _gs_create_defaults(self, companies):
        existing = {(p.company_id.id, p.document) for p in self.sudo().with_context(active_test=False).search(
            [("company_id", "in", companies.ids)])}
        self.sudo().create([{"company_id": c.id, "document": doc, "rule": rule, "amount_threshold": amount}
                            for c in companies for doc, (rule, amount) in DEFAULTS.items()
                            if (c.id, doc) not in existing])


class GsApproval(models.Model):
    """Every approval given on a sensitive document. Written by the server only, never edited."""
    _name = "gs.approval"
    _description = "Approval"
    _inherit = ["gs.uuid.mixin"]
    _order = "approved_at desc, id desc"

    res_model = fields.Char("الجدول", required=True, index=True, readonly=True)
    res_id = fields.Integer("السجل", required=True, index=True, readonly=True)
    document = fields.Selection(DOCUMENTS, "المستند", readonly=True)
    record_name = fields.Char("المستند", readonly=True)
    company_id = fields.Many2one("res.company", "الشركة", readonly=True)
    step = fields.Integer("الاعتماد رقم", readonly=True)
    requested_by_id = fields.Many2one("res.users", "أعدّه", readonly=True)
    approved_by_id = fields.Many2one("res.users", "اعتمده", readonly=True)
    approved_at = fields.Datetime("وقت الاعتماد", readonly=True)
    amount = fields.Float("المبلغ بعملة الشركة", readonly=True)

    def write(self, vals):
        if not self.env.context.get("gs_approval_internal"):
            raise UserError("سجل الاعتمادات لا يُعدَّل.")
        return super().write(vals)

    def unlink(self):
        if not self.env.context.get("gs_approval_internal"):
            raise UserError("سجل الاعتمادات لا يُحذف.")
        return super().unlink()


def gs_sod_check(records, document, creator, amount, label):
    """Apply the company's policy for `document` to each record, as the person approving now.

    creator(record) -> res.users who prepared it; amount(record) -> amount in company currency.
    Returns the records that may go ahead now; with "two approvers" a first approval is recorded
    and that record waits for the second one.
    """
    env = records.env
    user = env.user
    Policy = env["gs.sod.policy"].sudo()
    Approval = env["gs.approval"].sudo()
    go = records.browse()
    for rec in records:
        policy = Policy.search([("company_id", "=", rec.company_id.id), ("document", "=", document)], limit=1)
        value = abs(amount(rec) or 0.0)
        if not policy or value < (policy.amount_threshold or 0.0):
            go |= rec
            continue
        preparer = creator(rec)
        if user == preparer:
            raise UserError(f"فصل الصلاحيات: لا يمكنك اعتماد {label} أعددته بنفسك ({rec.display_name}).\n"
                            "يجب أن يعتمده مستخدم آخر لديه صلاحية الاعتماد.")
        previous = Approval.search([("res_model", "=", rec._name), ("res_id", "=", rec.id)])
        if user in previous.approved_by_id:
            raise UserError(f"فصل الصلاحيات: سبق أن اعتمدت {label} ({rec.display_name}). "
                            "يحتاج اعتماداً من شخص آخر.")
        Approval.create({"res_model": rec._name, "res_id": rec.id, "document": document,
                         "record_name": rec.display_name, "company_id": rec.company_id.id,
                         "step": len(previous) + 1, "requested_by_id": preparer.id,
                         "approved_by_id": user.id, "approved_at": fields.Datetime.now(), "amount": value})
        env["gs.audit.log"].gs_log({
            "model": rec._name, "res_id": rec.id, "record_name": rec.display_name, "action": "approval",
            "company_id": rec.company_id.id, "is_sensitive": True,
            "detail": f"{label}: اعتماد رقم {len(previous) + 1}، أعدّه {preparer.name}، المبلغ {value:,.2f}"})
        needed = 2 if policy.rule == "two_approvers" else 1
        if len(previous) + 1 >= needed:
            go |= rec
    return go


def gs_waiting_notification(label):
    return {"type": "ir.actions.client", "tag": "display_notification",
            "params": {"title": "تم الاعتماد الأول", "type": "info", "sticky": False,
                       "message": f"{label} بانتظار اعتماد ثانٍ من شخص آخر."}}


class GsApprovalMixin(models.AbstractModel):
    _name = "gs.approval.mixin"
    _description = "Shows who approved a document"

    gs_approval_ids = fields.Many2many("gs.approval", compute="_compute_gs_approvals", compute_sudo=True, string="الاعتمادات")
    gs_approved_by_id = fields.Many2one("res.users", compute="_compute_gs_approvals", compute_sudo=True, string="اعتمده")
    gs_approved_at = fields.Datetime(compute="_compute_gs_approvals", compute_sudo=True, string="وقت الاعتماد")

    def _compute_gs_approvals(self):
        Approval = self.env["gs.approval"].sudo()
        for rec in self:
            approvals = Approval.search([("res_model", "=", rec._name), ("res_id", "=", rec.id)]) if rec.id else Approval
            rec.gs_approval_ids = approvals
            last = approvals[:1]
            rec.gs_approved_by_id = last.approved_by_id
            rec.gs_approved_at = last.approved_at
