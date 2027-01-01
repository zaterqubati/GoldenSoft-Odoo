{
    "name": "GOLDEN ERP - Network Kitchen Printers",
    "summary": "Printers screen: kitchen and receipt printers on the network or installed in Windows, status check, test ticket, Arabic included",
    "version": "20.0.1.4.0",
    "category": "Sales/Point of Sale",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["point_of_sale", "gs_license"],
    "data": ["views/pos_printer_views.xml"],
    "assets": {
        "point_of_sale._assets_pos": ["gs_pos_printer/static/src/app/**/*"],
    },
    "installable": True,
}
