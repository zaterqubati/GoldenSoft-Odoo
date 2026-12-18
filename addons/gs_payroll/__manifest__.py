{
    "name": "Golden Soft - Payroll (Yemen)",
    "summary": "Monthly payroll: allowances, overtime, absences, advances, Yemeni salary tax and social insurance, accounting entries, payslips",
    "version": "20.0.1.0.0",
    "category": "Human Resources/Payroll",
    "author": "Golden Soft",
    "license": "OPL-1",
    "application": True,
    "depends": ["hr", "hr_attendance", "account", "gs_license"],
    "data": [
        "security/ir.access.csv",
        "views/payroll_views.xml",
        "views/menus.xml",
        "report/payslip_report.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
