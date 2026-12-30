{
    "name": "GOLDEN ERP - Receipt design",
    "summary": "Design the thermal receipt from a screen with a live preview: 58/80 mm, text size, Arabic or English "
               "or both, and what is printed (table, note, unit, taxes, discount, service, waiter, cashier ...)",
    "version": "20.0.1.1.0",
    "category": "Sales/Point of Sale",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["pos_restaurant", "pos_hr", "pos_loyalty", "gs_license"],
    "data": [
        "security/ir.access.csv",
        "views/receipt_templates.xml",
        "views/receipt_design_views.xml",
        "data/designs.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": ["gs_receipt_design/static/src/app/**/*"],
        "web.assets_backend": ["gs_receipt_design/static/src/backend/**/*"],
    },
    "installable": True,
}
