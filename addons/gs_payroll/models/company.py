# Copyright Golden Soft. Proprietary module, see LICENSE-GOLDENSOFT.md.
from odoo import fields, models

# rates and rules HR sets; the accounts and journal stay with accounting
GS_PAYROLL_HR_FIELDS = {"gs_tax_exempt", "gs_tax_band1", "gs_tax_rate1", "gs_tax_band2", "gs_tax_rate2",
                        "gs_tax_band3", "gs_tax_rate3", "gs_tax_rate4", "gs_day_hours", "gs_month_days",
                        "gs_overtime_factor", "gs_si_employee_rate", "gs_si_employer_rate"}


class ResCompany(models.Model):
    _inherit = "res.company"

    # Yemeni defaults: Income Tax Law 17/2010 art. 62, 65, 67 (monthly = 1/12 of the yearly
    # brackets, residents capped at 15%) and private-sector social insurance (GCSS) 6% / 9%.
    gs_tax_exempt = fields.Float("حد الإعفاء الشهري", default=10000)
    gs_tax_band1 = fields.Float("نهاية الشريحة الأولى", default=20000)
    gs_tax_rate1 = fields.Float("نسبة الشريحة الأولى %", default=10)
    gs_tax_rate2 = fields.Float("نسبة ما زاد عليها %", default=15)
    gs_si_employee_rate = fields.Float("تأمينات حصة الموظف %", default=6)
    gs_si_employer_rate = fields.Float("تأمينات حصة المنشأة %", default=9)
    gs_month_days = fields.Integer("أيام الشهر لحساب اليومية", default=30)
    gs_day_hours = fields.Float("ساعات العمل اليومية", default=8)
    gs_overtime_factor = fields.Float("معامل الساعة الإضافية", default=1.5)

    gs_payroll_journal_id = fields.Many2one("account.journal", "يومية الرواتب")
    gs_salary_expense_account_id = fields.Many2one("account.account", "حساب مصروف الرواتب")
    gs_si_expense_account_id = fields.Many2one("account.account", "حساب مصروف التأمينات (حصة المنشأة)")
    gs_salary_payable_account_id = fields.Many2one("account.account", "حساب الرواتب المستحقة")
    gs_tax_payable_account_id = fields.Many2one("account.account", "حساب ضريبة المرتبات المستحقة")
    gs_si_payable_account_id = fields.Many2one("account.account", "حساب التأمينات المستحقة")
    gs_advance_account_id = fields.Many2one("account.account", "حساب سلف الموظفين")
    gs_penalty_account_id = fields.Many2one("account.account", "حساب الجزاءات (إيراد)")

    def gs_payroll_setup_accounts(self):
        """Finds or creates the accounts and the journal payroll needs (safe to run again)."""
        Account = self.env["account.account"]
        for company in self:
            def find_or_create(field, code, name, acc_type, by_type=True):
                if company[field]:
                    return
                dom = [*Account._check_company_domain(company)]
                acc = Account.search(dom + [("code", "=like", code + "%"), ("account_type", "=", acc_type)], limit=1)
                if not acc and by_type and acc_type in ("expense",):
                    acc = Account.search(dom + [("name", "ilike", "salar"), ("account_type", "=", acc_type)], limit=1)
                if not acc:
                    acc = Account.with_company(company).create({"code": code, "name": name, "account_type": acc_type})
                company[field] = acc
            find_or_create("gs_salary_expense_account_id", "6300", "الرواتب والأجور", "expense")
            find_or_create("gs_si_expense_account_id", "6310", "حصة المنشأة في التأمينات الاجتماعية", "expense", False)
            find_or_create("gs_salary_payable_account_id", "2300", "رواتب مستحقة", "liability_current")
            find_or_create("gs_tax_payable_account_id", "2310", "ضريبة المرتبات المستحقة", "liability_current", False)
            find_or_create("gs_si_payable_account_id", "2320", "التأمينات الاجتماعية المستحقة", "liability_current", False)
            find_or_create("gs_advance_account_id", "1230", "سلف الموظفين", "asset_current", False)
            find_or_create("gs_penalty_account_id", "4510", "جزاءات الموظفين", "income_other", False)
            if not company.gs_payroll_journal_id:
                Journal = self.env["account.journal"]
                journal = Journal.search([*Journal._check_company_domain(company), ("code", "=", "SAL")], limit=1)
                company.gs_payroll_journal_id = journal or Journal.create({
                    "name": "الرواتب", "code": "SAL", "type": "general", "company_id": company.id})

    def gs_salary_tax(self, taxable):
        """Monthly salary tax on the taxable amount (after the employee's social insurance)."""
        self.ensure_one()
        if taxable <= self.gs_tax_exempt:
            return 0.0
        band1 = min(taxable, self.gs_tax_band1) - self.gs_tax_exempt
        above = max(taxable - self.gs_tax_band1, 0.0)
        return round(band1 * self.gs_tax_rate1 / 100.0 + above * self.gs_tax_rate2 / 100.0, 2)

    def write(self, vals):
        """The HR manager saves the payroll rates from «إعدادات الرواتب» without the right to edit
        the company itself: only those fields, and only for his companies."""
        if (vals and set(vals) <= GS_PAYROLL_HR_FIELDS and not self.env.su
                and not self.env.user.has_group("base.group_erp_manager")
                and self.env.user.has_group("hr.group_hr_manager")
                and set(self.ids) <= set(self.env.user.company_ids.ids)):
            return super(ResCompany, self.sudo()).write(vals)
        return super().write(vals)
