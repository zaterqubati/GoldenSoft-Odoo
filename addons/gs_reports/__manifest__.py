{
    "name": "GOLDEN ERP - Reports",
    "summary": "The reports of every system as in the desktop systems: account ledger, debt aging, stock "
               "balances, item card, sales by item / day / cashier / payment, purchases by item and supplier, "
               "payroll sheet, HR summary; filters, list, print",
    "version": "20.0.1.0.0",
    "category": "Reporting",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["gs_accounting", "stock_account", "point_of_sale", "purchase", "gs_payroll", "gs_hr", "gs_home",
                "gs_license"],
    "data": [
        "security/ir.access.csv",
        "views/gs_report_views.xml",
        "report/gs_report_pdf.xml",
    ],
    "installable": True,
}
