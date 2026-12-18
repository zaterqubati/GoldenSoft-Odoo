{
    "name": "Golden Soft - Network Kitchen Printers",
    "summary": "Print kitchen and receipt tickets on any ESC/POS network printer (port 9100), Arabic included",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["point_of_sale", "gs_license"],
    "data": ["views/pos_printer_views.xml"],
    "assets": {
        "point_of_sale._assets_pos": ["gs_pos_printer/static/src/app/**/*"],
    },
    "installable": True,
}
