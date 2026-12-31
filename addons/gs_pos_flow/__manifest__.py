{
    "name": "GOLDEN ERP - Register sale types",
    "summary": "Each register and each cashier has a default sale type (dine in, takeaway, delivery); after a payment "
               "the register goes back to it: the tables for dine in, a new takeaway or delivery order otherwise",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "GOLDEN ERP",
    "license": "OPL-1",
    "depends": ["pos_restaurant", "pos_hr", "gs_license"],
    "data": [
        "views/views.xml",
    ],
    "assets": {
        "point_of_sale._assets_pos": ["gs_pos_flow/static/src/app/**/*"],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
}
