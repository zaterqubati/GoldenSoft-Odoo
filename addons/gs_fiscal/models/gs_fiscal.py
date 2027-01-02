from dateutil.relativedelta import relativedelta

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]


class GsFiscalYear(models.Model):
    _name = "gs.fiscal.year"
    _description = "السنة المالية"
    _inherit = ["mail.thread"]
    _order = "date_from desc, id desc"

    name = fields.Char("السنة المالية", required=True, tracking=True)
    company_id = fields.Many2one("res.company", "الشركة / الفرع", required=True, default=lambda s: s.env.company, index=True)
    date_from = fields.Date("من", required=True, tracking=True)
    date_to = fields.Date("إلى", required=True, tracking=True)
    state = fields.Selection([("draft", "جديدة"), ("open", "مفتوحة"), ("closed", "مغلقة")], "الحالة",
                             default="draft", required=True, tracking=True)
    period_ids = fields.One2many("gs.fiscal.period", "year_id", "الفترات")
    period_count = fields.Integer("عدد الفترات", compute="_compute_counts")
    closed_count = fields.Integer("الفترات المغلقة", compute="_compute_counts")
    note = fields.Text("ملاحظات")

    _name_company_unique = models.Constraint("unique(name, company_id)", "اسم السنة المالية مستخدم في هذه الشركة.")

    @api.depends("period_ids.state")
    def _compute_counts(self):
        for year in self:
            year.period_count = len(year.period_ids)
            year.closed_count = len(year.period_ids.filtered(lambda p: p.state == "closed"))

    @api.constrains("date_from", "date_to", "company_id")
    def _check_dates(self):
        for year in self:
            if year.date_to <= year.date_from:
                raise ValidationError(_("تاريخ نهاية السنة المالية يجب أن يكون بعد تاريخ بدايتها."))
            if self.search_count([("id", "!=", year.id), ("company_id", "=", year.company_id.id),
                                  ("date_from", "<=", year.date_to), ("date_to", ">=", year.date_from)]):
                raise ValidationError(_("السنة المالية «%s» تتداخل مع سنة أخرى في الشركة نفسها.", year.name))

    def action_generate_periods(self):
        """Twelve monthly periods (or as many months as the year has). Existing periods stay."""
        for year in self:
            if year.period_ids:
                continue
            start, vals = year.date_from, []
            while start <= year.date_to:
                end = min(start + relativedelta(months=1, days=-1), year.date_to)
                vals.append({"year_id": year.id, "name": f"{AR_MONTHS[start.month - 1]} {start.year}",
                             "date_from": start, "date_to": end})
                start = end + relativedelta(days=1)
            self.env["gs.fiscal.period"].create(vals)
        return True

    def action_open(self):
        self._gs_check_manager()
        for year in self:
            if not year.period_ids:
                year.action_generate_periods()
            year.state = "open"
        return True

    def action_close(self):
        self._gs_check_manager()
        for year in self:
            still = year.period_ids.filtered(lambda p: p.state != "closed")
            if still:
                raise UserError(_("لا يمكن إغلاق السنة المالية «%(y)s» قبل إغلاق فتراتها: %(p)s.",
                                  y=year.name, p="، ".join(still.mapped("name"))))
            year.state = "closed"
        return True

    def action_reopen(self):
        self._gs_check_manager()
        self.state = "open"
        return True

    def _gs_check_manager(self):
        if not self.env.user.has_group("account.group_account_manager"):
            raise UserError(_("فتح وإغلاق السنوات والفترات المالية لمدير الحسابات فقط."))

    def unlink(self):
        if self.filtered(lambda y: y.state != "draft"):
            raise UserError(_("لا تُحذف سنة مالية فُتحت. أغلقها بدلاً من حذفها."))
        return super().unlink()

    @api.model
    def _gs_period_for(self, company, date):
        """The period of a company for a date, looking at the branch first, then its parent companies."""
        if not date:
            return self.env["gs.fiscal.period"]
        node = company
        while node:
            period = self.env["gs.fiscal.period"].sudo().search(
                [("company_id", "=", node.id), ("date_from", "<=", date), ("date_to", ">=", date),
                 ("year_id.state", "!=", "draft")], limit=1)
            if period:
                return period
            node = node.parent_id
        return self.env["gs.fiscal.period"]


class GsFiscalPeriod(models.Model):
    _name = "gs.fiscal.period"
    _description = "الفترة المالية"
    _inherit = ["mail.thread"]
    _order = "date_from, id"

    name = fields.Char("الفترة", required=True)
    year_id = fields.Many2one("gs.fiscal.year", "السنة المالية", required=True, ondelete="cascade", index=True)
    company_id = fields.Many2one(related="year_id.company_id", store=True, index=True, string="الشركة / الفرع")
    date_from = fields.Date("من", required=True)
    date_to = fields.Date("إلى", required=True)
    state = fields.Selection([("open", "مفتوحة"), ("closed", "مغلقة")], "الحالة", default="open", required=True, tracking=True)
    closed_by_id = fields.Many2one("res.users", "أغلقها", readonly=True)
    closed_on = fields.Datetime("تاريخ الإغلاق", readonly=True)

    @api.constrains("date_from", "date_to", "year_id")
    def _check_dates(self):
        for period in self:
            year = period.year_id
            if period.date_to < period.date_from:
                raise ValidationError(_("نهاية الفترة «%s» قبل بدايتها.", period.name))
            if period.date_from < year.date_from or period.date_to > year.date_to:
                raise ValidationError(_("الفترة «%s» خارج حدود سنتها المالية.", period.name))
            if self.search_count([("id", "!=", period.id), ("year_id", "=", year.id),
                                  ("date_from", "<=", period.date_to), ("date_to", ">=", period.date_from)]):
                raise ValidationError(_("الفترة «%s» تتداخل مع فترة أخرى.", period.name))

    def _gs_blockers(self):
        """What keeps a period from closing: entries still in draft, and cashier shifts not closed."""
        self.ensure_one()
        companies = self.env["res.company"].sudo().search([("id", "child_of", self.company_id.id)])
        problems = []
        drafts = self.env["account.move"].sudo().search_count([
            ("company_id", "in", companies.ids), ("state", "=", "draft"),
            ("date", ">=", self.date_from), ("date", "<=", self.date_to)])
        if drafts:
            problems.append(_("%s قيد أو فاتورة ما زالت مسودة في هذه الفترة", drafts))
        if "pos.session" in self.env:
            open_shifts = self.env["pos.session"].sudo().search([
                ("config_id.company_id", "in", companies.ids), ("state", "!=", "closed"),
                ("start_at", "<=", fields.Datetime.to_datetime(self.date_to) + relativedelta(days=1))])
            if open_shifts:
                problems.append(_("ورديات كاشير غير مغلقة: %s", "، ".join(open_shifts.mapped("name"))))
        return problems

    def action_close(self):
        self.year_id._gs_check_manager()
        for period in self.sorted("date_from"):
            if period.year_id.state != "open":
                raise UserError(_("افتح السنة المالية «%s» أولاً.", period.year_id.name))
            problems = period._gs_blockers()
            if problems:
                raise UserError(_("لا يمكن إغلاق الفترة «%(p)s»:\n- %(w)s", p=period.name, w="\n- ".join(problems)))
            period.write({"state": "closed", "closed_by_id": self.env.uid, "closed_on": fields.Datetime.now()})
        return True

    def action_reopen(self):
        self.year_id._gs_check_manager()
        if self.year_id.filtered(lambda y: y.state == "closed"):
            raise UserError(_("السنة المالية مغلقة؛ أعد فتحها أولاً."))
        self.write({"state": "open", "closed_by_id": False, "closed_on": False})
        for period in self:
            period.message_post(body=_("أعيد فتح الفترة."))
        return True
