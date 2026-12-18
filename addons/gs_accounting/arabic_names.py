# Copyright Golden Soft. Arabic names for Odoo's generic chart of accounts and journals.
ACCOUNTS = {
    "Current Assets": "الأصول المتداولة",
    "Inventory Valuation": "المخزون",
    "Cost of Production": "تكلفة الإنتاج",
    "Work in Progress": "إنتاج تحت التشغيل",
    "Accounts Receivable": "العملاء (ذمم مدينة)",
    "Accrued Income": "إيرادات مستحقة",
    "Owner's Current Account": "جاري المالك",
    "Tax Paid": "ضريبة مدفوعة",
    "Tax Receivable": "ضريبة مستردة",
    "Prepaid Expenses": "مصروفات مدفوعة مقدماً",
    "Fixed Assets": "الأصول الثابتة",
    "Non-current assets": "الأصول غير المتداولة",
    "Current Liabilities": "الالتزامات المتداولة",
    "Accounts Payable": "الموردون (ذمم دائنة)",
    "Accrued Expenses": "مصروفات مستحقة",
    "Deferred Revenue": "إيرادات مؤجلة",
    "Salary Payable": "رواتب مستحقة",
    "Employee Payroll Taxes": "استقطاعات الموظفين",
    "Employer Payroll Taxes": "التزامات صاحب العمل على الرواتب",
    "Tax Received": "ضريبة محصلة",
    "Tax Payable": "ضريبة مستحقة",
    "Non-current Liabilities": "الالتزامات طويلة الأجل",
    "Capital": "رأس المال",
    "Dividends": "توزيعات الأرباح",
    "Product Sales": "إيرادات المبيعات",
    "Foreign Exchange Gain": "أرباح فروقات العملة",
    "Cash Difference Gain": "زيادة في الصندوق",
    "Cash Discount Gain": "خصم مكتسب",
    "Other Income": "إيرادات أخرى",
    "Cost of Goods Sold": "تكلفة المبيعات",
    "Expenses": "مصروفات عامة",
    "Inventory Variation": "تغير المخزون",
    "Purchase of Equipments": "مشتريات معدات",
    "Rent": "الإيجار",
    "Bank Fees": "عمولات بنكية",
    "Salary Expenses": "الرواتب والأجور",
    "Foreign Exchange Loss": "خسائر فروقات العملة",
    "Cash Difference Loss": "عجز في الصندوق",
    "Cash Discount Loss": "خصم مسموح به",
    "RD Expenses": "مصروفات تطوير",
    "Sales Expenses": "مصروفات بيعية",
    "Accounts Receivable (PoS)": "ذمم نقاط البيع",
    "Credit Card": "بطاقات ائتمان",
    "Profit or Loss Appropriation": "الأرباح والخسائر غير الموزعة",
    "Accumulated Retained Earnings": "الأرباح المحتجزة",
    "Bank Suspense Account": "حساب البنك الوسيط",
    "Outstanding Receipts": "مقبوضات تحت التحصيل",
    "Outstanding Payments": "مدفوعات تحت التسوية",
    "Liquidity Transfer": "تحويلات نقدية داخلية",
    "Bank": "البنك",
    "Cash": "الصندوق",
}

JOURNALS = {
    "Customer Invoices": "فواتير العملاء",
    "Vendor Bills": "فواتير الموردين",
    "Miscellaneous Operations": "قيود متنوعة",
    "Exchange Difference": "فروقات العملة",
    "Cash Basis Taxes": "ضرائب الأساس النقدي",
    "Bank": "البنك",
    "Cash": "الصندوق",
    "Point of Sale": "مبيعات نقاط البيع",
    "Cash Restaurant": "صندوق المطعم",
    "Cash Bakery": "صندوق المخبز",
}


def _rename(records, mapping, langs):
    for rec in records:
        english = rec.with_context(lang="en_US").name
        arabic = mapping.get(english)
        if arabic:
            for lang in langs:
                rec.with_context(lang=lang).name = arabic


def apply_arabic_names(env):
    """Arabic names for the accounts and journals of the current company (all languages, so
    every user sees the same names). Safe to run more than once."""
    company = env.company
    langs = ["en_US"] + [l for l in env["res.lang"].get_installed() and
                         [code for code, _n in env["res.lang"].get_installed()] if l != "en_US"]
    accounts = env["account.account"].with_context(active_test=False).search(
        env["account.account"]._check_company_domain(company))
    _rename(accounts, ACCOUNTS, langs)
    journals = env["account.journal"].with_context(active_test=False).search(
        env["account.journal"]._check_company_domain(company))
    _rename(journals, JOURNALS, langs)
    # the cash journal's own account is named after the journal
    for journal in journals.filtered(lambda j: j.type == "cash" and j.default_account_id):
        acc = journal.default_account_id
        if acc.with_context(lang="en_US").name in JOURNALS or acc.with_context(lang="en_US").name == journal.with_context(lang="en_US").name:
            for lang in langs:
                acc.with_context(lang=lang).name = journal.with_context(lang=lang).name
