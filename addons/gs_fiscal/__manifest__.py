{
    "name": "GOLDEN ERP - Fiscal Years and Periods",
    "summary": "Fiscal years and monthly periods per company and branch: open, close and reopen a period; "
               "no entry is posted, reset or cancelled in a closed period",
    "version": "20.0.1.0.0",
    "category": "Accounting/Accounting",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["account", "gs_accounting"],
    "data": [
        "security/ir.access.csv",
        "views/gs_fiscal_views.xml",
        "views/account_move_views.xml",
    ],
    "installable": True,
}
