{
    "name": "Golden Soft - Register permissions",
    "summary": "Register rules checked on the server: allowed registers and floors per employee, discount ceiling "
               "per role and employee, price changes, cancelling or removing what the kitchen already received, "
               "supervisor approval verified by the server, a log of every exception; cost and margin hidden "
               "from cashiers (installs by itself with gs_access)",
    "version": "20.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Golden Soft",
    "license": "OPL-1",
    "depends": ["gs_access", "pos_hr", "pos_restaurant", "gs_pos_recipes"],
    "data": [
        "security/gs_access_pos_groups.xml",
        "security/ir.access.csv",
        "views/gs_access_pos_views.xml",
    ],
    "assets": {"point_of_sale._assets_pos": ["gs_access_pos/static/src/app/**/*"]},
    "auto_install": True,
    "installable": True,
}
