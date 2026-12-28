{
    "name": "GOLDEN ERP - Accounting",
    "summary": "Arabic accounting screen: chart of accounts, entries, general ledger, trial balance, profit and loss, balance sheet",
    "version": "20.0.1.1.0",
    "category": "Accounting/Accounting",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "application": True,
    "depends": ["account", "gs_license"],
    "data": [
        "security/ir.access.csv",
        "views/gs_account_report_views.xml",
        "views/menus.xml",
        "views/account_move_totals.xml",
        "report/gs_account_report_pdf.xml",
    ],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
