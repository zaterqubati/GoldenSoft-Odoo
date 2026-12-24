{
    "name": "Golden Soft - Kitchen Display",
    "summary": "Kitchen screen (KDS): orders sent from the registers appear per station, new, preparing, ready",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["pos_restaurant", "gs_license"],
    "data": [
        "security/ir.access.csv",
        "views/kds_views.xml",
    ],
    "assets": {
        "web.assets_backend": ["gs_pos_kds/static/src/kds/**/*"],
        "point_of_sale._assets_pos": ["gs_pos_kds/static/src/pos/**/*"],
    },
    "installable": True,
}
