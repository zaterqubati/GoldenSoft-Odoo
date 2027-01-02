{
    "name": "GOLDEN ERP - Sales and Stock",
    "summary": "Customer invoices and credit notes entered in accounting take the goods out of stock and put "
               "returns back, like the cashier does; customer debit notes",
    "version": "20.0.1.0.0",
    "category": "Accounting/Accounting",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["stock", "account_debit_note", "gs_accounting"],
    "data": [
        "views/account_move_views.xml",
        "views/res_company_views.xml",
    ],
    "installable": True,
}
