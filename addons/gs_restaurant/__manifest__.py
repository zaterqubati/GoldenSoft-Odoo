{
    "name": "GOLDEN ERP - Restaurant",
    "summary": "Ready restaurant point of sale: halls and tables, Arabic menu, YER with SAR/USD cash, staff levels",
    "version": "20.0.1.9.0",
    "category": "Sales/Point of Sale",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "application": True,
    "depends": ["pos_restaurant", "pos_hr", "gs_pos_multicurrency", "gs_accounting", "gs_pos_printer", "gs_receipt_design", "gs_pos_recipes", "gs_pos_kds", "gs_payroll", "gs_pos_delivery_api", "gs_pos_reservation",
                "gs_access", "gs_access_pos", "gs_access_payroll", "gs_waiter", "gs_no_upgrade", "gs_arabic", "gs_pos_quick_code", "gs_promotions", "gs_home", "gs_purchase", "gs_hr", "gs_reports", "gs_pos_flow", "gs_devpanel", "gs_pos_look", "spreadsheet_dashboard", "hr", "gs_sales", "gs_fiscal"],
    "data": ["data/menu_access.xml", "views/gs_system_settings.xml", "data/gs_permission_catalog.xml"],
    "post_init_hook": "post_init_hook",
    "installable": True,
}
