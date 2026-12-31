{
    "name": "GOLDEN ERP - Developer panel",
    "summary": "For the system administrator: change any screen without programming (hide, show, rename fields and "
               "columns, add new fields), design receipts, invoices and reports, and the full developer mode; every "
               "change can be undone",
    "version": "20.0.1.0.0",
    "category": "Administration",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["base_setup", "web", "gs_home", "gs_receipt_design"],
    "data": [
        "security/ir.access.csv",
        "views/dev_screen_views.xml",
        "views/dev_panel_views.xml",
    ],
    "assets": {
        "web.assets_backend": ["gs_devpanel/static/src/**/*"],
    },
    "installable": True,
}
