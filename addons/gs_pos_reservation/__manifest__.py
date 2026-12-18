{
    "name": "Golden Soft - Table Reservations",
    "summary": "Table reservations with calendar, no double booking, and reserved tables shown on the register's floor plan",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["pos_restaurant", "gs_license"],
    "data": ["security/ir.access.csv", "views/reservation_views.xml"],
    "assets": {"point_of_sale._assets_pos": ["gs_pos_reservation/static/src/app/**/*"]},
    "installable": True,
}
