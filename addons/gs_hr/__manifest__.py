{
    "name": "GOLDEN ERP - Human Resources",
    "summary": "The employee file as in the desktop HR systems (number, four-part name, hiring, grade, status, "
               "guarantor, qualifications, documents with expiry), Yemeni time-off types, permissions to leave "
               "or come late, custody, violations and penalties that go into the monthly payroll; end of service "
               "and final settlement per the Yemeni Labour Code, training courses, performance appraisal",
    "version": "20.0.1.1.0",
    "category": "Human Resources",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["hr", "hr_holidays", "gs_payroll", "gs_access", "gs_home"],
    "data": [
        "security/ir.access.csv",
        "data/gs_hr_data.xml",
        "data/gs_hr_permissions.xml",
        "data/gs_hr_phase2_data.xml",
        "data/gs_hr_phase2_permissions.xml",
        "views/gs_hr_views.xml",
        "views/gs_hr_phase2_views.xml",
        "report/settlement_report.xml",
        "views/hr_employee_views.xml",
        "views/menus.xml",
        "data/gs_hr_rights.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
